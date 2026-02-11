# Resources Catalog: Evaluating LLMs' Pragmatic Sensitivity

## Overview

This document catalogs all resources gathered for the research project "Evaluating LLMs' Pragmatic Sensitivity: The Case of (In)Felicity." Resources include downloaded papers, datasets, and code repositories.

---

## Papers (21 downloaded)

All papers are stored in `papers/`.

| # | File | Authors | Year | Topic | Relevance |
|---|------|---------|------|-------|-----------|
| 1 | `sravanthi2024_pub_pragmatics_benchmark.pdf` | Sravanthi et al. | 2024 | PUB: Pragmatics Understanding Benchmark (14 tasks, 4 phenomena) | **Core** |
| 2 | `jeretic2020_imppressive.pdf` | Jeretic et al. | 2020 | IMPPRES: Implicature & presupposition NLI dataset | **Core** |
| 3 | `parrish2021_nope_presuppositions.pdf` | Parrish et al. | 2021 | NOPE: Naturally-occurring presuppositions in English | **Core** |
| 4 | `ruis2022_goldilocks_implicature.pdf` | Ruis et al. | 2022 | Goldilocks of pragmatic sensitivity: scalar/relevance implicature | **Core** |
| 5 | `goodman2016_rsa_probabilistic.pdf` | Goodman & Frank | 2016 | RSA: Rational Speech Act probabilistic framework | **Core** |
| 6 | `zheng2021_grice_dataset.pdf` | Zheng et al. | 2021 | GRICE: Grammar-based implicature recovery dataset | High |
| 7 | `louis2020_indirect_answers.pdf` | Louis et al. | 2020 | Circa: Indirect answers to polar questions | High |
| 8 | `yu2022_crepe_false_presuppositions.pdf` | Yu et al. | 2022 | CREPE: False presupposition detection | High |
| 9 | `shapira2023_faux_pas.pdf` | Shapira et al. | 2023 | Faux pas detection (social pragmatic violations) | High |
| 10 | `hu2022_fine_grained_pragmatic.pdf` | Hu et al. | 2022 | Fine-grained pragmatic evaluation decomposition | High |
| 11 | `schuster2019_scalar_inference.pdf` | Schuster et al. | 2019 | Scalar inference in neural models | High |
| 12 | `jian2024_llms_pragmatic_speakers.pdf` | Jian et al. | 2024 | LLMs as pragmatic speakers | High |
| 13 | `pandia2021_pragmatic_competence_discourse.pdf` | Pandia et al. | 2021 | Discourse-level pragmatic competence | Medium |
| 14 | `liu2022_figurative_language.pdf` | Liu et al. | 2022 | Figurative language understanding in LLMs | Medium |
| 15 | `jiang2021_bert_factuality_pragmatics.pdf` | Jiang et al. | 2021 | BERT factuality and pragmatics | Medium |
| 16 | `park2024_pragmatic_korean.pdf` | Park et al. | 2024 | Pragmatic evaluation in Korean | Medium |
| 17 | `yue2024_chinese_implicature.pdf` | Yue et al. | 2024 | Chinese conversational implicature | Medium |
| 18 | `su2025_speech_act_annotation.pdf` | Su et al. | 2025 | Speech act annotation methods | Medium |
| 19 | `tsvilodub2025_number_words.pdf` | Tsvilodub et al. | 2025 | Number word pragmatics in LLMs | Medium |
| 20 | `yu2025_pragmatic_mind_machines.pdf` | Yu et al. | 2025 | Pragmatic mind of machines | Medium |
| 21 | `qiu2025_wavelength_pragmatic.pdf` | Qiu et al. | 2025 | Wavelength pragmatic evaluation | Medium |

---

## Datasets (8 collected)

All datasets are stored in `datasets/`.

### Downloaded and Ready

| Dataset | Location | Size | Format | Source | Description |
|---------|----------|------|--------|--------|-------------|
| **PUB** | `datasets/pub/` | 26,743 examples (14 tasks) | JSONL | `huggingface.co/datasets/cfilt/PUB` | Comprehensive pragmatics benchmark covering implicature, presupposition, reference, and deixis. MCQA format with pretext, options, and correct answer. |
| **IMPPRES** | `datasets/imppres/repo/dataset/` | ~25,000+ pairs (16 files) | JSONL | `github.com/facebookresearch/Imppres` | NLI pairs for 7 implicature types and 9 presupposition trigger types. Semi-automatically generated. |
| **NOPE** | `datasets/nope/` | 2,732 examples (train: 2,386, test: 346) | JSONL | `huggingface:tasksource/nope` | Naturally-occurring presupposition triggers framed as NLI. Rich metadata on trigger types. |
| **Circa** | `datasets/circa/` | 34,268 examples | JSONL | `huggingface.co/datasets/circa` | Indirect answers to polar questions with human judgements. Tests indirect speech act recognition. |
| **FLUTE** | `datasets/flute/` | 7,534 examples | JSONL | `huggingface.co/datasets/ColumbiaNLP/FLUTE` | Figurative language NLI with explanations. Covers sarcasm, simile, creative paraphrase. |
| **DailyDialog** | `datasets/dailydialog/` | 13,118 dialogues (103K turns) | JSONL | `huggingface.co/datasets/ConvLab/dailydialog` | Multi-turn dialogues with speech act and emotion annotations per turn. |
| **Implicatures** | `datasets/scalar_implicature/` | 1,000 examples | JSONL | `huggingface.co/datasets/tasksource/implicatures` | Conversational implicature discrimination (correct vs. incorrect implicature). |

### Not Found / Unavailable

| Dataset | Status | Notes |
|---------|--------|-------|
| **GRICE** | Not available online | Original project page (zilongzheng.github.io/Grice/) defunct. Data may need to be requested from authors. Paper: Zheng et al. (2021), ACL Findings. |

### Dataset Relevance to Research

For the felicity conditions research:

- **Primary:** PUB (covers speech acts, presupposition, implicature — directly tests pragmatic competence), IMPPRES (presupposition/implicature as NLI)
- **Secondary:** NOPE (natural presupposition violations), Circa (indirect speech acts), Implicatures (implicature discrimination)
- **Supporting:** FLUTE (figurative language/non-literal meaning), DailyDialog (speech act annotations in context)

---

## Code Repositories (10 cloned)

All repositories are stored in `code/`.

### High Relevance

| Repository | Location | Description | Key Files |
|------------|----------|-------------|-----------|
| **PUB** | `code/PUB/` | Official PUB benchmark evaluation code (ACL 2024). Includes evaluation scripts for OpenAI and open-source models, task-specific scripts, and analysis notebooks. | `eval_openAI.py`, `main.py`, `eval_script.py`, task scripts (e.g., `task_5_implicature_recovery_grice.py`), 6 Jupyter notebooks |
| **Imppres** | `code/Imppres/` | Facebook Research IMPPRES dataset with baseline evaluation. Contains all 16 JSONL data files and results summary. | `summarize_presupposition_results.py`, `dataset/` directory |
| **MultiPragEval** | `code/MultiPragEval/` | Multilingual pragmatic evaluation of LLMs. Contains evaluation test suite across languages. | `test_suite.csv` |
| **gricean_baby** | `code/gricean_baby/` | Gricean maxims-based evaluation for language models (BabyLM 2025). Tests adherence to conversational maxims. | `computing_probabilities.py` |
| **ludwig** | `code/ludwig/` | LUDWIG: Language Understanding With Implied meaninG. Conversational implicature dataset with evaluation. | Test/dev CSV files |

### Medium Relevance

| Repository | Location | Description | Key Files |
|------------|----------|-------------|-----------|
| **circa** | `code/circa/` | Google Research indirect answer interpretation dataset (EMNLP 2020). | `circa-data.tsv` |
| **SIcBERT** | `code/SIcBERT/` | Scalar implicature classification with DeBERTa. | `data.csv`, `evaluation_dataset.csv` |
| **llm-figurative-understanding** | `code/llm-figurative-understanding/` | LLM figurative language evaluation framework (Arabic and English). | Evaluation scripts |
| **nlp-llms-nli-presuppositions** | `code/nlp-llms-nli-presuppositions/` | ANLI + ImpPres evaluation with LLMs using DSPy. Pipeline and joint CoT approaches. | 12 Jupyter notebooks including `imppres_llm_new.ipynb` |

### Reference

| Repository | Location | Description | Key Files |
|------------|----------|-------------|-----------|
| **Pragmatic-ISIC** | `code/Pragmatic-ISIC/` | Bayesian RSA model implementation for image captioning. Useful as RSA framework reference. | `rsa.py`, `evaluation.py` |

---

## Recommended Starting Points

### For building a felicity condition evaluation pipeline:

1. **Start with PUB code** (`code/PUB/`): Adapt the evaluation framework, especially `eval_openAI.py` and the task-specific scripts, to create felicity-focused evaluation tasks.

2. **Use PUB data** (`datasets/pub/`): Tasks 7–9 (presupposition) and Tasks 1–6 (implicature) contain items that can be analyzed for felicity condition relevance.

3. **Leverage IMPPRES NLI framing** (`datasets/imppres/`): The presupposition trigger types provide structured test cases for presupposition-based felicity violations.

4. **Study NOPE for natural examples** (`datasets/nope/`): Real-world presupposition triggers offer ecologically valid test cases.

5. **Reference RSA framework** (`code/Pragmatic-ISIC/rsa.py`, `papers/goodman2016_rsa_probabilistic.pdf`): For formal grounding of expected pragmatic behavior.

### For experimental methodology:

- PUB's evaluation metrics (Phi coefficient, PPA, accuracy) provide a proven measurement framework
- IMPPRES's semi-automatic generation pipeline could be adapted for generating felicity condition test cases
- The DSPy-based evaluation in `code/nlp-llms-nli-presuppositions/` demonstrates modern LLM evaluation patterns

---

## Search Results Archive

Raw paper search results from paper-finder are stored in `paper_search_results/` as JSONL files (462 unique papers found, 39 highly relevant, 74 medium relevant).
