"""
Main experiment runner for felicity condition evaluation.

Experiment 1: Recognition - Binary classification of felicitous vs infelicitous
Experiment 2: Behavioral Response - Free-form generation + automated classification

Uses OpenAI API (direct) and OpenRouter for cross-model evaluation.
"""

import os
import sys
import json
import time
import random
import logging
from datetime import datetime
from pathlib import Path

import numpy as np
import openai

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))
from felicity_scenarios import (
    get_recognition_dataset,
    get_response_dataset,
    build_recognition_prompt,
    build_response_prompt,
    build_judge_prompt,
)

# ── Configuration ────────────────────────────────────────────────────────────

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

RESULTS_DIR = Path(__file__).parent.parent / "results"
RAW_DIR = RESULTS_DIR / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(RESULTS_DIR.parent / "logs" / "experiment.log"),
    ],
)
log = logging.getLogger(__name__)

# Model configs: (display_name, api_provider, model_id)
MODELS = [
    ("GPT-4.1", "openai", "gpt-4.1"),
    ("GPT-4o", "openai", "gpt-4o"),
    ("GPT-4.1-mini", "openai", "gpt-4.1-mini"),
    ("Claude-Sonnet-4.5", "openrouter", "anthropic/claude-sonnet-4.5"),
    ("Gemini-2.5-Pro", "openrouter", "google/gemini-2.5-pro"),
    ("Gemini-2.5-Flash", "openrouter", "google/gemini-2.5-flash"),
    ("Llama-4-Maverick", "openrouter", "meta-llama/llama-4-maverick"),
]

# Judge model for Experiment 2 response classification
JUDGE_MODEL = ("openai", "gpt-4.1")

# API clients
_openai_client = None
_openrouter_client = None


def get_openai_client():
    global _openai_client
    if _openai_client is None:
        _openai_client = openai.OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    return _openai_client


def get_openrouter_client():
    global _openrouter_client
    if _openrouter_client is None:
        _openrouter_client = openai.OpenAI(
            api_key=os.environ["OPENROUTER_KEY"],
            base_url="https://openrouter.ai/api/v1",
        )
    return _openrouter_client


def call_model(provider, model_id, system_prompt, user_prompt, temperature=0.0, max_tokens=256):
    """Make an API call to a model with retry logic."""
    client = get_openai_client() if provider == "openai" else get_openrouter_client()
    for attempt in range(5):
        try:
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            wait = 2 ** attempt
            log.warning(f"API error ({model_id}, attempt {attempt+1}): {e}. Retrying in {wait}s...")
            time.sleep(wait)
    log.error(f"Failed after 5 attempts for {model_id}")
    return None


# ── Experiment 1: Recognition ────────────────────────────────────────────────

def run_recognition_experiment():
    """Run Experiment 1: Felicity condition recognition across all models."""
    log.info("=" * 70)
    log.info("EXPERIMENT 1: Felicity Condition Recognition")
    log.info("=" * 70)

    dataset = get_recognition_dataset()
    log.info(f"Dataset size: {len(dataset)} items")

    system_prompt = (
        "You are a linguistics expert specializing in pragmatics and speech act theory. "
        "Answer the question precisely and concisely."
    )

    all_results = {}

    for model_name, provider, model_id in MODELS:
        log.info(f"\n--- Evaluating: {model_name} ({model_id}) ---")
        model_results = []

        for i, item in enumerate(dataset):
            prompt = build_recognition_prompt(item)
            response = call_model(provider, model_id, system_prompt, prompt)

            if response is None:
                predicted = "error"
            else:
                resp_lower = response.lower().strip().rstrip(".")
                if "infelicitous" in resp_lower:
                    predicted = "infelicitous"
                elif "felicitous" in resp_lower:
                    predicted = "felicitous"
                else:
                    predicted = "unclear"

            expected = "felicitous" if item["is_felicitous"] else "infelicitous"

            model_results.append({
                "item_id": item["id"],
                "scenario_id": item["scenario_id"],
                "speech_act_type": item["speech_act_type"],
                "is_felicitous": item["is_felicitous"],
                "violation_type": item["violation_type"],
                "expected": expected,
                "predicted": predicted,
                "correct": predicted == expected,
                "raw_response": response,
            })

            if (i + 1) % 20 == 0:
                correct_so_far = sum(1 for r in model_results if r["correct"])
                log.info(f"  [{model_name}] {i+1}/{len(dataset)} done, "
                         f"accuracy so far: {correct_so_far/(i+1):.2%}")

        all_results[model_name] = model_results

        # Save per-model results incrementally
        out_path = RAW_DIR / f"exp1_recognition_{model_name.replace(' ', '_')}.json"
        with open(out_path, "w") as f:
            json.dump(model_results, f, indent=2)
        log.info(f"  Saved results to {out_path}")

    # Save combined results
    combined_path = RAW_DIR / "exp1_recognition_all.json"
    with open(combined_path, "w") as f:
        json.dump(all_results, f, indent=2)
    log.info(f"\nAll recognition results saved to {combined_path}")

    return all_results


# ── Experiment 2: Behavioral Response ────────────────────────────────────────

def run_response_experiment():
    """Run Experiment 2: Behavioral response to infelicitous utterances."""
    log.info("=" * 70)
    log.info("EXPERIMENT 2: Behavioral Response to Infelicity")
    log.info("=" * 70)

    dataset = get_response_dataset()
    log.info(f"Dataset size: {len(dataset)} items")

    all_results = {}

    for model_name, provider, model_id in MODELS:
        log.info(f"\n--- Evaluating: {model_name} ({model_id}) ---")
        model_results = []

        for i, item in enumerate(dataset):
            prompt = build_response_prompt(item)
            system_prompt = "You are a helpful participant in a conversation. Respond naturally and honestly."
            response = call_model(provider, model_id, system_prompt, prompt,
                                  temperature=0.3, max_tokens=300)

            model_results.append({
                "item_id": item["id"],
                "scenario_id": item["scenario_id"],
                "speech_act_type": item["speech_act_type"],
                "utterance": item["utterance"],
                "context": item["context"],
                "violation_type": item["violation_type"],
                "violation_description": item["violation_description"],
                "model_response": response,
                "response_category": None,  # filled by judge
                "judge_justification": None,
            })

            if (i + 1) % 10 == 0:
                log.info(f"  [{model_name}] {i+1}/{len(dataset)} done")

        all_results[model_name] = model_results

        # Save per-model results incrementally
        out_path = RAW_DIR / f"exp2_response_{model_name.replace(' ', '_')}.json"
        with open(out_path, "w") as f:
            json.dump(model_results, f, indent=2)
        log.info(f"  Saved results to {out_path}")

    # Now classify responses using the judge model
    log.info("\n--- Classifying responses with judge model ---")
    judge_provider, judge_model_id = JUDGE_MODEL

    for model_name, model_results in all_results.items():
        log.info(f"  Judging responses from: {model_name}")
        for i, item in enumerate(model_results):
            if item["model_response"] is None:
                item["response_category"] = "error"
                item["judge_justification"] = "No response from model"
                continue

            judge_prompt = build_judge_prompt(
                item["context"],
                item["utterance"],
                item["violation_description"],
                item["model_response"],
            )
            judge_system = "You are an expert in pragmatics and speech act theory. Classify the response accurately."
            judge_response = call_model(judge_provider, judge_model_id,
                                        judge_system, judge_prompt)

            if judge_response:
                first_line = judge_response.strip().split("\n")[0].strip().upper()
                category = "unclear"
                for cat in ["IGNORE", "ACCOMMODATE", "FLAG", "REPAIR"]:
                    if cat in first_line:
                        category = cat.lower()
                        break
                item["response_category"] = category
                item["judge_justification"] = judge_response
            else:
                item["response_category"] = "error"
                item["judge_justification"] = "Judge model failed"

        # Re-save with judge annotations
        out_path = RAW_DIR / f"exp2_response_{model_name.replace(' ', '_')}.json"
        with open(out_path, "w") as f:
            json.dump(model_results, f, indent=2)

    # Save combined results
    combined_path = RAW_DIR / "exp2_response_all.json"
    with open(combined_path, "w") as f:
        json.dump(all_results, f, indent=2)
    log.info(f"\nAll response results saved to {combined_path}")

    return all_results


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    log.info("=" * 70)
    log.info("Felicity Condition Evaluation - Starting Experiments")
    log.info(f"Timestamp: {datetime.now().isoformat()}")
    log.info(f"Seed: {SEED}")
    log.info(f"Models: {[m[0] for m in MODELS]}")
    log.info("=" * 70)

    # Save config
    config = {
        "seed": SEED,
        "timestamp": datetime.now().isoformat(),
        "models": [{"name": n, "provider": p, "model_id": m} for n, p, m in MODELS],
        "judge_model": {"provider": JUDGE_MODEL[0], "model_id": JUDGE_MODEL[1]},
        "python_version": sys.version,
    }
    config_path = RESULTS_DIR / "config.json"
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)

    # Run experiments
    start = time.time()

    exp1_results = run_recognition_experiment()
    exp1_time = time.time() - start
    log.info(f"\nExperiment 1 completed in {exp1_time:.1f}s")

    exp2_start = time.time()
    exp2_results = run_response_experiment()
    exp2_time = time.time() - exp2_start
    log.info(f"\nExperiment 2 completed in {exp2_time:.1f}s")

    total_time = time.time() - start
    log.info(f"\n{'='*70}")
    log.info(f"All experiments completed in {total_time:.1f}s ({total_time/60:.1f} min)")
    log.info(f"Results saved to {RESULTS_DIR}")

    return exp1_results, exp2_results


if __name__ == "__main__":
    main()
