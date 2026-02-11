"""
Analysis script for felicity condition evaluation experiments.

Computes metrics, statistical tests, and generates visualizations.
"""

import json
import sys
from pathlib import Path
from collections import Counter

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

RESULTS_DIR = Path(__file__).parent.parent / "results"
RAW_DIR = RESULTS_DIR / "raw"
PLOTS_DIR = RESULTS_DIR / "plots"
PLOTS_DIR.mkdir(parents=True, exist_ok=True)

SPEECH_ACT_ORDER = ["assertive", "directive", "commissive", "expressive", "declarative"]
RESPONSE_CATEGORIES = ["ignore", "accommodate", "flag", "repair"]


# ── Experiment 1 Analysis ────────────────────────────────────────────────────

def analyze_recognition():
    """Analyze Experiment 1: Recognition results."""
    path = RAW_DIR / "exp1_recognition_all.json"
    with open(path) as f:
        all_results = json.load(f)

    print("=" * 70)
    print("EXPERIMENT 1: RECOGNITION ANALYSIS")
    print("=" * 70)

    # Build dataframe
    rows = []
    for model_name, items in all_results.items():
        for item in items:
            rows.append({
                "model": model_name,
                "item_id": item["item_id"],
                "speech_act_type": item["speech_act_type"],
                "is_felicitous": item["is_felicitous"],
                "violation_type": item.get("violation_type"),
                "expected": item["expected"],
                "predicted": item["predicted"],
                "correct": item["correct"],
            })
    df = pd.DataFrame(rows)

    # ── Overall accuracy per model ──
    print("\n--- Overall Accuracy ---")
    overall = df.groupby("model")["correct"].agg(["mean", "count", "sum"]).reset_index()
    overall.columns = ["model", "accuracy", "total", "correct_count"]
    overall = overall.sort_values("accuracy", ascending=False)
    for _, row in overall.iterrows():
        n = int(row["total"])
        p = row["accuracy"]
        se = np.sqrt(p * (1 - p) / n)
        ci_lo, ci_hi = p - 1.96 * se, p + 1.96 * se
        print(f"  {row['model']:25s}: {p:.3f} ({int(row['correct_count'])}/{n}) "
              f"[95% CI: {ci_lo:.3f}-{ci_hi:.3f}]")

    # ── Accuracy by felicitous vs infelicitous ──
    print("\n--- Accuracy by Condition ---")
    cond = df.groupby(["model", "is_felicitous"])["correct"].mean().unstack()
    cond.columns = ["infelicitous", "felicitous"]
    print(cond.round(3).to_string())

    # ── Accuracy by speech act type ──
    print("\n--- Accuracy by Speech Act Type ---")
    by_act = df.groupby(["model", "speech_act_type"])["correct"].mean().unstack()
    by_act = by_act[SPEECH_ACT_ORDER]
    print(by_act.round(3).to_string())

    # ── Accuracy by violation type (infelicitous only) ──
    print("\n--- Accuracy by Violation Type (infelicitous items only) ---")
    infel = df[~df["is_felicitous"]]
    by_viol = infel.groupby(["model", "violation_type"])["correct"].mean().unstack()
    print(by_viol.round(3).to_string())

    # ── Statistical tests ──
    print("\n--- Statistical Tests ---")

    # Chi-squared test: does accuracy differ across speech act types? (pooled across models)
    for model_name in all_results.keys():
        model_df = df[df["model"] == model_name]
        contingency = pd.crosstab(model_df["speech_act_type"], model_df["correct"])
        if contingency.shape[1] == 2:
            chi2, p_val, dof, _ = stats.chi2_contingency(contingency)
            print(f"  {model_name}: chi2={chi2:.2f}, p={p_val:.4f}, dof={dof} "
                  f"(speech act type effect)")

    # Pairwise McNemar's test between best and worst models
    model_names = list(all_results.keys())
    if len(model_names) >= 2:
        print("\n  Pairwise McNemar's tests (selected pairs):")
        accuracies = {m: df[df["model"] == m]["correct"].mean() for m in model_names}
        sorted_models = sorted(accuracies, key=accuracies.get, reverse=True)
        best, worst = sorted_models[0], sorted_models[-1]

        best_correct = df[df["model"] == best].set_index("item_id")["correct"]
        worst_correct = df[df["model"] == worst].set_index("item_id")["correct"]
        common = best_correct.index.intersection(worst_correct.index)
        b_c = best_correct.loc[common].values
        w_c = worst_correct.loc[common].values

        # McNemar's: b=best_wrong&worst_right, c=best_right&worst_wrong
        b = np.sum((~b_c) & w_c)
        c = np.sum(b_c & (~w_c))
        if b + c > 0:
            mcnemar_stat = (abs(b - c) - 1) ** 2 / (b + c)
            p_val = stats.chi2.sf(mcnemar_stat, 1)
            print(f"    {best} vs {worst}: McNemar chi2={mcnemar_stat:.2f}, p={p_val:.4f}")

    # ── Effect sizes ──
    print("\n--- Effect Sizes ---")
    # Cohen's h for each model vs chance (0.5)
    for model_name in model_names:
        acc = accuracies[model_name]
        # Cohen's h = 2*arcsin(sqrt(p1)) - 2*arcsin(sqrt(p2))
        h = 2 * np.arcsin(np.sqrt(acc)) - 2 * np.arcsin(np.sqrt(0.5))
        print(f"  {model_name:25s}: Cohen's h = {h:.3f} (vs chance 0.5)")

    # ── Save summary ──
    summary = {
        "overall_accuracy": {m: float(accuracies[m]) for m in model_names},
        "by_speech_act": by_act.to_dict(),
        "by_condition": cond.to_dict(),
    }
    with open(RESULTS_DIR / "exp1_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    return df, overall, by_act, cond


def plot_recognition(df, overall, by_act, cond):
    """Generate plots for Experiment 1."""
    sns.set_theme(style="whitegrid", font_scale=1.1)

    # Sort models by overall accuracy for consistent ordering
    model_order = overall.sort_values("accuracy", ascending=False)["model"].tolist()

    # ── Plot 1: Overall accuracy bar chart ──
    fig, ax = plt.subplots(figsize=(10, 5))
    colors = sns.color_palette("viridis", len(model_order))
    bars = ax.barh(range(len(model_order)), [overall.set_index("model").loc[m, "accuracy"]
                                              for m in model_order], color=colors)
    ax.set_yticks(range(len(model_order)))
    ax.set_yticklabels(model_order)
    ax.set_xlabel("Accuracy")
    ax.set_title("Experiment 1: Felicity Recognition Accuracy by Model")
    ax.axvline(x=0.5, color="red", linestyle="--", alpha=0.7, label="Chance (0.5)")
    ax.legend()
    for i, bar in enumerate(bars):
        ax.text(bar.get_width() + 0.005, bar.get_y() + bar.get_height() / 2,
                f"{bar.get_width():.3f}", va="center", fontsize=10)
    ax.set_xlim(0, 1.05)
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp1_overall_accuracy.png", dpi=150)
    plt.close()

    # ── Plot 2: Accuracy by speech act type (grouped bar) ──
    fig, ax = plt.subplots(figsize=(12, 6))
    by_act_plot = by_act.loc[model_order]
    by_act_plot.plot(kind="bar", ax=ax, width=0.8)
    ax.set_ylabel("Accuracy")
    ax.set_title("Recognition Accuracy by Speech Act Type")
    ax.set_xticklabels(model_order, rotation=30, ha="right")
    ax.axhline(y=0.5, color="red", linestyle="--", alpha=0.7, label="Chance")
    ax.legend(title="Speech Act Type", bbox_to_anchor=(1.02, 1), loc="upper left")
    ax.set_ylim(0, 1.05)
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp1_by_speech_act.png", dpi=150)
    plt.close()

    # ── Plot 3: Accuracy by condition (felicitous vs infelicitous) ──
    fig, ax = plt.subplots(figsize=(10, 5))
    cond_plot = cond.loc[model_order]
    cond_plot.plot(kind="bar", ax=ax, width=0.7, color=["#e74c3c", "#2ecc71"])
    ax.set_ylabel("Accuracy")
    ax.set_title("Recognition Accuracy: Felicitous vs Infelicitous Items")
    ax.set_xticklabels(model_order, rotation=30, ha="right")
    ax.axhline(y=0.5, color="gray", linestyle="--", alpha=0.5)
    ax.legend(title="Condition")
    ax.set_ylim(0, 1.05)
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp1_by_condition.png", dpi=150)
    plt.close()

    # ── Plot 4: Heatmap of accuracy by model × speech act ──
    fig, ax = plt.subplots(figsize=(10, 6))
    heatmap_data = by_act.loc[model_order]
    sns.heatmap(heatmap_data, annot=True, fmt=".2f", cmap="YlOrRd_r",
                vmin=0.3, vmax=1.0, ax=ax, linewidths=0.5)
    ax.set_title("Recognition Accuracy Heatmap: Model × Speech Act Type")
    ax.set_ylabel("Model")
    ax.set_xlabel("Speech Act Type")
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp1_heatmap.png", dpi=150)
    plt.close()

    print(f"\nExperiment 1 plots saved to {PLOTS_DIR}")


# ── Experiment 2 Analysis ────────────────────────────────────────────────────

def analyze_response():
    """Analyze Experiment 2: Behavioral response results."""
    path = RAW_DIR / "exp2_response_all.json"
    with open(path) as f:
        all_results = json.load(f)

    print("\n" + "=" * 70)
    print("EXPERIMENT 2: BEHAVIORAL RESPONSE ANALYSIS")
    print("=" * 70)

    # Build dataframe
    rows = []
    for model_name, items in all_results.items():
        for item in items:
            rows.append({
                "model": model_name,
                "item_id": item["item_id"],
                "speech_act_type": item["speech_act_type"],
                "violation_type": item.get("violation_type"),
                "response_category": item.get("response_category", "unclear"),
                "model_response": item.get("model_response", ""),
            })
    df = pd.DataFrame(rows)

    # ── Response distribution per model ──
    print("\n--- Response Category Distribution ---")
    dist = pd.crosstab(df["model"], df["response_category"], normalize="index")
    # Ensure all categories present
    for cat in RESPONSE_CATEGORIES:
        if cat not in dist.columns:
            dist[cat] = 0.0
    dist = dist[RESPONSE_CATEGORIES]
    print(dist.round(3).to_string())

    # ── Response distribution by speech act type (pooled across models) ──
    print("\n--- Response Category by Speech Act Type (all models pooled) ---")
    by_act = pd.crosstab(df["speech_act_type"], df["response_category"], normalize="index")
    for cat in RESPONSE_CATEGORIES:
        if cat not in by_act.columns:
            by_act[cat] = 0.0
    by_act = by_act[RESPONSE_CATEGORIES]
    by_act = by_act.loc[[a for a in SPEECH_ACT_ORDER if a in by_act.index]]
    print(by_act.round(3).to_string())

    # ── Chi-squared test: response category × model ──
    print("\n--- Statistical Tests ---")
    contingency = pd.crosstab(df["model"], df["response_category"])
    chi2, p_val, dof, expected = stats.chi2_contingency(contingency)
    n = contingency.values.sum()
    k = min(contingency.shape) - 1
    cramers_v = np.sqrt(chi2 / (n * k)) if n * k > 0 else 0
    print(f"  Response category × Model: chi2={chi2:.2f}, p={p_val:.4f}, dof={dof}, "
          f"Cramér's V={cramers_v:.3f}")

    # Chi-squared: response category × speech act type
    contingency2 = pd.crosstab(df["speech_act_type"], df["response_category"])
    chi2_2, p_val_2, dof_2, _ = stats.chi2_contingency(contingency2)
    n2 = contingency2.values.sum()
    k2 = min(contingency2.shape) - 1
    cramers_v2 = np.sqrt(chi2_2 / (n2 * k2)) if n2 * k2 > 0 else 0
    print(f"  Response category × Speech act: chi2={chi2_2:.2f}, p={p_val_2:.4f}, dof={dof_2}, "
          f"Cramér's V={cramers_v2:.3f}")

    # ── Flag rate comparison ──
    print("\n--- Flag Rate by Model ---")
    flag_rate = df.groupby("model").apply(
        lambda g: (g["response_category"] == "flag").mean()
    ).sort_values(ascending=False)
    for model, rate in flag_rate.items():
        print(f"  {model:25s}: {rate:.3f}")

    # ── Save summary ──
    summary = {
        "response_distribution": dist.to_dict(),
        "by_speech_act": by_act.to_dict(),
        "flag_rate": flag_rate.to_dict(),
        "chi2_model": {"chi2": chi2, "p": p_val, "dof": dof, "cramers_v": cramers_v},
        "chi2_speech_act": {"chi2": chi2_2, "p": p_val_2, "dof": dof_2, "cramers_v": cramers_v2},
    }
    with open(RESULTS_DIR / "exp2_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    return df, dist, by_act


def plot_response(df, dist, by_act):
    """Generate plots for Experiment 2."""
    sns.set_theme(style="whitegrid", font_scale=1.1)

    # ── Plot 1: Stacked bar chart of response categories by model ──
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = {"ignore": "#e74c3c", "accommodate": "#f39c12", "flag": "#2ecc71", "repair": "#3498db"}
    dist_sorted = dist.sort_values("flag", ascending=False)
    dist_sorted[RESPONSE_CATEGORIES].plot(
        kind="barh", stacked=True, ax=ax,
        color=[colors[c] for c in RESPONSE_CATEGORIES]
    )
    ax.set_xlabel("Proportion")
    ax.set_title("Experiment 2: Response Strategy Distribution by Model")
    ax.legend(title="Response Category", bbox_to_anchor=(1.02, 1), loc="upper left")
    ax.set_xlim(0, 1.0)
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp2_response_distribution.png", dpi=150)
    plt.close()

    # ── Plot 2: Response categories by speech act type ──
    fig, ax = plt.subplots(figsize=(10, 6))
    by_act[RESPONSE_CATEGORIES].plot(
        kind="bar", stacked=True, ax=ax,
        color=[colors[c] for c in RESPONSE_CATEGORIES]
    )
    ax.set_ylabel("Proportion")
    ax.set_title("Response Strategy by Speech Act Type (All Models)")
    ax.set_xticklabels(by_act.index, rotation=30, ha="right")
    ax.legend(title="Category", bbox_to_anchor=(1.02, 1), loc="upper left")
    ax.set_ylim(0, 1.0)
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp2_by_speech_act.png", dpi=150)
    plt.close()

    # ── Plot 3: Flag rate comparison ──
    fig, ax = plt.subplots(figsize=(10, 5))
    flag_rate = df.groupby("model").apply(
        lambda g: (g["response_category"] == "flag").mean()
    ).sort_values(ascending=False)
    colors_bar = sns.color_palette("viridis", len(flag_rate))
    bars = ax.barh(range(len(flag_rate)), flag_rate.values, color=colors_bar)
    ax.set_yticks(range(len(flag_rate)))
    ax.set_yticklabels(flag_rate.index)
    ax.set_xlabel("Proportion of 'Flag' Responses")
    ax.set_title("Experiment 2: Rate of Explicitly Flagging Infelicity")
    for i, bar in enumerate(bars):
        ax.text(bar.get_width() + 0.01, bar.get_y() + bar.get_height() / 2,
                f"{bar.get_width():.3f}", va="center", fontsize=10)
    ax.set_xlim(0, 1.0)
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp2_flag_rate.png", dpi=150)
    plt.close()

    # ── Plot 4: Heatmap of model × speech act → dominant response ──
    fig, ax = plt.subplots(figsize=(12, 7))
    pivot = df.pivot_table(
        index="model", columns="speech_act_type",
        values="response_category",
        aggfunc=lambda x: (x == "flag").mean()
    )
    pivot = pivot[[a for a in SPEECH_ACT_ORDER if a in pivot.columns]]
    sns.heatmap(pivot, annot=True, fmt=".2f", cmap="YlGn",
                vmin=0, vmax=1.0, ax=ax, linewidths=0.5)
    ax.set_title("Flag Rate Heatmap: Model × Speech Act Type")
    ax.set_ylabel("Model")
    ax.set_xlabel("Speech Act Type")
    plt.tight_layout()
    plt.savefig(PLOTS_DIR / "exp2_flag_heatmap.png", dpi=150)
    plt.close()

    print(f"\nExperiment 2 plots saved to {PLOTS_DIR}")


# ── Combined Summary ─────────────────────────────────────────────────────────

def print_combined_summary():
    """Print combined findings."""
    print("\n" + "=" * 70)
    print("COMBINED SUMMARY")
    print("=" * 70)

    # Load summaries
    with open(RESULTS_DIR / "exp1_summary.json") as f:
        exp1 = json.load(f)
    with open(RESULTS_DIR / "exp2_summary.json") as f:
        exp2 = json.load(f)

    print("\n--- Experiment 1: Key Findings ---")
    acc = exp1["overall_accuracy"]
    best_model = max(acc, key=acc.get)
    worst_model = min(acc, key=acc.get)
    mean_acc = np.mean(list(acc.values()))
    print(f"  Mean accuracy across models: {mean_acc:.3f}")
    print(f"  Best model: {best_model} ({acc[best_model]:.3f})")
    print(f"  Worst model: {worst_model} ({acc[worst_model]:.3f})")
    print(f"  All models above chance (0.5): {all(v > 0.5 for v in acc.values())}")

    print("\n--- Experiment 2: Key Findings ---")
    flag = exp2["flag_rate"]
    mean_flag = np.mean(list(flag.values()))
    print(f"  Mean flag rate: {mean_flag:.3f}")
    print(f"  Highest flagger: {max(flag, key=flag.get)} ({flag[max(flag, key=flag.get)]:.3f})")
    print(f"  Lowest flagger: {min(flag, key=flag.get)} ({flag[min(flag, key=flag.get)]:.3f})")


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("Felicity Condition Evaluation - Analysis")
    print(f"Results directory: {RESULTS_DIR}\n")

    # Experiment 1
    df1, overall, by_act, cond = analyze_recognition()
    plot_recognition(df1, overall, by_act, cond)

    # Experiment 2
    df2, dist, by_act2 = analyze_response()
    plot_response(df2, dist, by_act2)

    # Combined
    print_combined_summary()

    print("\n" + "=" * 70)
    print("Analysis complete. All results and plots saved.")
    print("=" * 70)


if __name__ == "__main__":
    main()
