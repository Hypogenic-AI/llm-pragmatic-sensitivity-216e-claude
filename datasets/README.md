# Datasets

This directory contains 8 datasets relevant to evaluating LLMs' pragmatic sensitivity.

## Downloaded Datasets

| Directory | Dataset | Examples | Format |
|-----------|---------|----------|--------|
| `pub/` | PUB (Pragmatics Understanding Benchmark) | 26,743 | JSONL |
| `imppres/` | IMPPRES (Implicature & Presupposition NLI) | ~25,000+ | JSONL |
| `nope/` | NOPE (Naturally-Occurring Presuppositions) | 2,732 | JSONL |
| `circa/` | Circa (Indirect Answers) | 34,268 | JSONL |
| `flute/` | FLUTE (Figurative Language Understanding) | 7,534 | JSONL |
| `dailydialog/` | DailyDialog (Speech Act Annotations) | 13,118 dialogues | JSONL |
| `scalar_implicature/` | Implicatures (Conversational) | 1,000 | JSONL |

## Unavailable
| Directory | Dataset | Notes |
|-----------|---------|-------|
| `grice/` | GRICE (Implicature Recovery) | Original data repository defunct; metadata only |

## Download Instructions

Most datasets were downloaded from HuggingFace using the `datasets` library. To re-download:

```python
from datasets import load_dataset

# PUB
ds = load_dataset('cfilt/PUB')

# NOPE
ds = load_dataset('tasksource/nope')

# Circa
ds = load_dataset('circa')

# FLUTE
ds = load_dataset('ColumbiaNLP/FLUTE')

# DailyDialog
ds = load_dataset('ConvLab/dailydialog')

# Implicatures
ds = load_dataset('tasksource/implicatures')
```

For IMPPRES, clone from GitHub:
```bash
git clone https://github.com/facebookresearch/Imppres.git
```

Each dataset directory contains a `metadata.json` file with full details.
