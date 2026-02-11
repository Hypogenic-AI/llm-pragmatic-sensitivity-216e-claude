# Evaluating LLMs' Pragmatic Sensitivity: The Case of (In)Felicity

A systematic evaluation of whether large language models can recognize felicity condition violations in speech acts and how they behaviorally respond to infelicitous utterances.

## Key Findings

- **Near-perfect recognition:** 4 of 7 models achieve 100% accuracy in distinguishing felicitous from infelicitous utterances; the mean across all models is 96.9%.
- **Recognition-behavior gap:** Despite high recognition accuracy, models ignore felicity violations 40% of the time when placed in conversational scenarios. Only 40% of responses explicitly flag the violation.
- **Dramatic model variation:** Claude Sonnet 4.5 and Llama-4-Maverick flag violations ~70% of the time, while GPT-4.1-mini ignores them ~67% of the time (chi-squared = 60.03, *p* < 0.0001).
- **Speech act type matters:** Declarative violations are most often ignored (62%), while assertive and expressive violations are most often flagged (50%).
- **The compliance paradox:** GPT-4.1 achieves perfect recognition but ignores 47% of violations in conversation — helpfulness training may override pragmatic awareness.

## Models Evaluated

GPT-4.1, GPT-4o, GPT-4.1-mini, Claude Sonnet 4.5, Gemini 2.5 Pro, Gemini 2.5 Flash, Llama 4 Maverick

## Reproduce

```bash
# Setup
uv venv && source .venv/bin/activate
uv add openai httpx numpy pandas matplotlib seaborn scipy

# Set API keys
export OPENAI_API_KEY="your-key"
export OPENROUTER_KEY="your-key"

# Run experiments (~25 min)
python src/run_experiments.py

# Analyze results and generate plots
python src/analyze_results.py
```

## Project Structure

```
├── REPORT.md                 # Full research report with results
├── README.md                 # This file
├── planning.md               # Research plan
├── src/
│   ├── felicity_scenarios.py # 50 scenario pairs across 5 speech act types
│   ├── run_experiments.py    # Experiment runner (API calls + judge)
│   └── analyze_results.py    # Statistical analysis + visualization
├── results/
│   ├── config.json           # Experiment configuration
│   ├── exp1_summary.json     # Recognition results summary
│   ├── exp2_summary.json     # Response results summary
│   ├── raw/                  # Raw API responses (all models)
│   └── plots/                # 8 visualization figures
├── literature_review.md      # Background literature review
├── resources.md              # Resource catalog
├── papers/                   # 21 downloaded research papers
├── datasets/                 # 7 pre-downloaded pragmatics datasets
└── code/                     # 10 baseline code repositories
```

## Full Report

See [REPORT.md](REPORT.md) for complete methodology, results, statistical analysis, and discussion.
