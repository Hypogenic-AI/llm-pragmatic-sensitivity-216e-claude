# Literature Review: Evaluating LLMs' Pragmatic Sensitivity — The Case of (In)Felicity

## 1. Introduction

This review surveys the literature relevant to evaluating whether large language models (LLMs) recognize felicity conditions in conversational contexts and how they respond to infelicitous utterances. The core research hypothesis is:

> *Large language models' ability to function as competent pragmatic speakers can be evaluated by examining whether they recognize felicity conditions in conversational contexts and how they respond to infelicitous utterances.*

The review covers: (1) theoretical foundations in linguistic pragmatics, (2) benchmarks and evaluation methodologies for LLM pragmatic competence, (3) specific pragmatic phenomena studied in NLP, and (4) key empirical findings on LLM strengths and weaknesses.

---

## 2. Theoretical Foundations

### 2.1 Speech Acts and Felicity Conditions

Felicity conditions, as formulated by Austin (1962) and Searle (1969), specify the conditions under which a speech act is appropriately ("felicitously") performed. An utterance is *infelicitous* when these conditions are violated — for example, promising something one has no intention of doing, or presupposing facts that are false. Evaluating whether LLMs detect infelicity requires testing whether they can distinguish between contexts where an utterance's pragmatic preconditions are satisfied versus violated.

### 2.2 Gricean Pragmatics and Conversational Implicature

Grice's (1975) cooperative principle and conversational maxims (Quality, Quantity, Relation, Manner) provide the framework for deriving conversational implicatures — meanings that go beyond what is literally said. Scalar implicature (e.g., "some" implying "not all") is the most-studied subtype in computational work. Violations of Gricean maxims can be viewed as a form of pragmatic infelicity, making implicature detection directly relevant.

### 2.3 Rational Speech Act (RSA) Framework

Goodman & Frank (2016) formalize pragmatic reasoning as recursive Bayesian inference between speakers and listeners. The RSA framework models a pragmatic speaker as one who chooses utterances to maximize the probability that a rational listener recovers the intended meaning. This framework has been used to derive computational predictions about scalar implicature and other pragmatic phenomena, providing a formal baseline against which LLM behavior can be compared (Goodman & Frank, 2016, `papers/goodman2016_rsa_probabilistic.pdf`).

---

## 3. Benchmarks for Pragmatic Evaluation of LLMs

### 3.1 PUB: Pragmatics Understanding Benchmark (Sravanthi et al., 2024)

**The most directly relevant benchmark.** PUB (ACL 2024) is a comprehensive benchmark covering 14 tasks across four core pragmatic phenomena:

- **Implicature** (Tasks 1–6): Particularized conversational implicature (Circa-based), scalar implicature recovery, implicature recovery with GRICE contexts, indirect speech acts (SwordsmanImp), and relevance implicature
- **Presupposition** (Tasks 7–9): Presupposition generation, presupposition as NLI (NOPE-based), presupposition trigger identification
- **Reference** (Tasks 10–11): Metonymic reference resolution, bridging reference resolution
- **Deixis** (Tasks 12–14): Spatial, temporal, and personal deixis resolution

**Key findings:**
- LLMs show a ~15% gap vs. humans on presupposition tasks, ~25% gap on figurative language understanding
- Instruction-tuned models outperform base models, especially at smaller scales
- LLMs exhibit significant *task sensitivity* (performance variance across tasks within a phenomenon), unlike humans who are more consistent
- GPT-3.5 performs best among tested models; open models like LLaMA-2-13B-chat show competitive performance on some tasks
- Evaluation uses Phi coefficient correlation and Proportion of Plurality Agreement (PPA) alongside accuracy

**Dataset:** 26,743 examples across 14 tasks, available at HuggingFace (`cfilt/PUB`).

**Code:** Available at `github.com/cfilt/PUB` with evaluation scripts for OpenAI and open-source models.

*(Sravanthi et al., 2024; `papers/sravanthi2024_pub_pragmatics_benchmark.pdf`)*

### 3.2 MultiPragEval (2024)

A multilingual extension of pragmatic evaluation covering multiple languages. Contains a test suite with pragmatic evaluation items, extending the PUB paradigm cross-linguistically. Available at `github.com/GT-SALT/MultiPragEval`.

### 3.3 IMPPRES: IMPlicature and PRESSupposition NLI (Jeretic et al., 2020)

IMPPRES provides >25,000 semi-automatically generated sentence pairs for evaluating implicature and presupposition understanding via Natural Language Inference (NLI). It covers:

- **Implicature** (7 trigger types): gradable adjectives, gradable verbs, modals, quantifiers, connectives, numerals
- **Presupposition** (9 trigger types): all/both/only quantifiers, change-of-state verbs, cleft constructions, possessed definites, questions

The NLI framing (premise → hypothesis as entailment/neutral/contradiction) is useful for testing whether models understand pragmatic inferences distinctly from semantic entailment.

*(Jeretic et al., 2020; `papers/jeretic2020_imppressive.pdf`)*

### 3.4 NOPE: Naturally-Occurring Presuppositions in English (Parrish et al., 2021)

Unlike IMPPRES's synthetic data, NOPE provides naturally-occurring presupposition triggers drawn from real text. It frames presupposition evaluation as NLI, testing whether models can identify when a presupposition projects versus when it is blocked or cancelled. Contains 2,732 examples (2,386 train, 346 test) with rich metadata on trigger types.

*(Parrish et al., 2021; `papers/parrish2021_nope_presuppositions.pdf`)*

### 3.5 GRICE Dataset (Zheng et al., 2021)

A grammar-based dataset for implicature recovery and conversational reasoning. Designed to evaluate whether models can recover implied meanings from conversational contexts using Gricean maxims. The dataset is referenced in PUB's Task 5 (implicature recovery). **Note:** The original data repository appears to be defunct; the data may need to be requested from the authors.

*(Zheng et al., 2021; `papers/zheng2021_grice_dataset.pdf`)*

---

## 4. Specific Pragmatic Phenomena

### 4.1 Conversational Implicature

**Goldilocks of Pragmatic Sensitivity (Ruis et al., 2022):** Tests whether LLMs can compute scalar and relevance implicatures at different levels of difficulty. The "Goldilocks" metaphor refers to finding the right level of pragmatic inference — not too literal, not too creative. Results show that larger models perform better but still fall short of human pragmatic reasoning, especially on non-scalar implicatures.

*(Ruis et al., 2022; `papers/ruis2022_goldilocks_implicature.pdf`)*

**Chinese Conversational Implicature (Yue et al., 2024):** Extends implicature evaluation to Chinese, finding that pragmatic sensitivity varies across languages and cultural contexts.

*(Yue et al., 2024; `papers/yue2024_chinese_implicature.pdf`)*

**LUDWIG (Language Understanding With Implied meaninG):** A conversational implicature dataset providing test and dev splits for evaluating implied meaning recovery. Available at `github.com/GT-SALT/ludwig`.

### 4.2 Scalar Inference and Implicature

**Schuster et al. (2019):** Investigates how well neural models capture scalar inferences (e.g., "some" → "not all"). Finds that models often fail to distinguish pragmatic enrichments from semantic content.

*(Schuster et al., 2019; `papers/schuster2019_scalar_inference.pdf`)*

**SIcBERT:** Applies DeBERTa for scalar implicature classification, with custom evaluation datasets. Available at `github.com/lmvasque/SIcBERT`.

**Number Words (Tsvilodub et al., 2025):** Examines how LLMs interpret number words pragmatically (exact vs. "at least" readings), testing a specific type of scalar inference.

*(Tsvilodub et al., 2025; `papers/tsvilodub2025_number_words.pdf`)*

### 4.3 Presupposition

**CREPE: Chinese and English False Presuppositions (Yu et al., 2022):** Evaluates how models handle questions with false presuppositions — a direct test of felicity condition violation detection. When a question presupposes a falsehood, a pragmatically competent agent should recognize and flag the presupposition failure rather than answering naively.

*(Yu et al., 2022; `papers/yu2022_crepe_false_presuppositions.pdf`)*

**BERT and Factuality Pragmatics (Jiang et al., 2021):** Tests whether BERT-class models capture pragmatic aspects of factuality, including presupposition projection and cancellation.

*(Jiang et al., 2021; `papers/jiang2021_bert_factuality_pragmatics.pdf`)*

### 4.4 Indirect Speech Acts and Non-Literal Language

**Circa: Indirect Answers (Louis et al., 2020):** A dataset of 34,268 indirect answer pairs for polar questions. Tests whether models can interpret indirect responses (e.g., Q: "Are you employed?" A: "I'm a veterinary technician" → Yes). This directly tests recognition of indirect speech acts, a core component of pragmatic competence.

*(Louis et al., 2020; `papers/louis2020_indirect_answers.pdf`)*

**FLUTE: Figurative Language Understanding (ColumbiaNLP):** 7,534 examples testing understanding of sarcasm, simile, creative paraphrase, and other figurative language types via NLI. Includes natural language explanations, enabling evaluation of not just accuracy but reasoning quality.

**Figurative Language Testing (Liu et al., 2022):** Broader evaluation of LLM understanding of figurative language including metaphor, irony, and idioms.

*(Liu et al., 2022; `papers/liu2022_figurative_language.pdf`)*

### 4.5 Social Pragmatics and Theory of Mind

**Faux Pas Detection (Shapira et al., 2023):** Tests whether LLMs can detect social faux pas — utterances that are pragmatically inappropriate in social contexts. This is closely related to felicity condition evaluation, as faux pas represent a violation of social/pragmatic appropriateness conditions.

*(Shapira et al., 2023; `papers/shapira2023_faux_pas.pdf`)*

**Fine-Grained Pragmatic Evaluation (Hu et al., 2022):** Provides a more detailed decomposition of pragmatic skills, testing individual sub-competencies rather than aggregate pragmatic ability.

*(Hu et al., 2022; `papers/hu2022_fine_grained_pragmatic.pdf`)*

### 4.6 Pragmatic Competence in Discourse

**Pandia et al. (2021):** Evaluates pragmatic competence at the discourse level, testing whether models understand how pragmatic meaning unfolds across multiple turns of conversation rather than in isolated sentences.

*(Pandia et al., 2021; `papers/pandia2021_pragmatic_competence_discourse.pdf`)*

---

## 5. Cross-Cutting Findings

### 5.1 The Scale-Pragmatics Relationship

Across studies, there is a consistent finding that larger models tend to show better pragmatic competence, but the relationship is not linear. Instruction tuning and RLHF appear to improve pragmatic performance more than scale alone, suggesting that pragmatic competence benefits from exposure to conversational patterns during training (Sravanthi et al., 2024; Ruis et al., 2022).

### 5.2 Task Sensitivity

LLMs show high variance across different pragmatic tasks within the same phenomenon (e.g., performing well on some implicature tasks but poorly on others). This contrasts with humans, who show more consistent performance. This "task sensitivity" suggests that LLMs may be learning surface-level correlations rather than deep pragmatic reasoning (Sravanthi et al., 2024).

### 5.3 NLI as a Pragmatic Probe

Multiple studies frame pragmatic evaluation as NLI (IMPPRES, NOPE, FLUTE), testing whether models can distinguish entailment from pragmatic inference. This is methodologically useful but has limitations: NLI formulation may test recognition rather than production of pragmatically appropriate responses.

### 5.4 The Felicity Gap

No existing benchmark directly and comprehensively evaluates felicity condition recognition as its primary focus. PUB comes closest by covering speech acts and presupposition, and CREPE tests false presupposition detection. But a targeted evaluation of felicity conditions across different speech act types (assertives, directives, commissives, expressives, declaratives) remains an open research opportunity — precisely the gap the proposed research aims to fill.

---

## 6. Methodological Approaches

### 6.1 Evaluation Formats

- **Multiple Choice QA (MCQA):** Most common format (PUB, Ruis et al.). Easy to score but may not capture nuanced pragmatic reasoning.
- **NLI Classification:** Used by IMPPRES, NOPE, FLUTE. Tests understanding of entailment vs. pragmatic inference.
- **Free-form Generation:** Less common but more ecologically valid. Tests whether models produce pragmatically appropriate responses.
- **Probability-based:** Gricean Baby and RSA-based approaches measure model probabilities assigned to felicitous vs. infelicitous continuations.

### 6.2 Evaluation Metrics

- **Accuracy:** Standard metric, used universally
- **Phi Coefficient Correlation:** Used by PUB to measure agreement between model and human response distributions
- **Proportion of Plurality Agreement (PPA):** Used by PUB to measure how often model agrees with human majority
- **Pragmatic Appropriateness:** Qualitative assessment of whether responses respect pragmatic norms

### 6.3 Models Evaluated in Literature

- **Commercial:** GPT-3.5, GPT-4 (strongest pragmatic performance in most studies)
- **Open-source:** LLaMA-2 (7B, 13B, 70B), Flan-T5, T5, Mistral, Vicuna
- **Encoder-based:** BERT, DeBERTa, RoBERTa (for NLI-framed tasks)

---

## 7. Gaps and Opportunities for Proposed Research

1. **No direct felicity condition benchmark:** Existing work tests implicature, presupposition, and reference individually, but none systematically evaluates felicity condition recognition across speech act types.

2. **Limited infelicity response evaluation:** Current benchmarks test *detection* of pragmatic phenomena but rarely evaluate how models *respond* to infelicitous utterances — whether they repair, reject, or blindly accommodate.

3. **Production vs. comprehension:** Most benchmarks test comprehension (can the model identify the correct interpretation?). The proposed research could extend to production (does the model generate felicitous utterances?).

4. **Contextual sensitivity:** Felicity conditions are inherently context-dependent. Evaluation must test the same utterance type across contexts where it is felicitous vs. infelicitous.

5. **Newer models:** Many benchmark results predate GPT-4, Claude, and recent open models. Updated evaluations on current-generation models are needed.

---

## 8. Key References

| Paper | Year | Focus | Relevance |
|-------|------|-------|-----------|
| Sravanthi et al. — PUB | 2024 | Comprehensive pragmatics benchmark (14 tasks) | Core benchmark |
| Jeretic et al. — IMPPRES | 2020 | Implicature & presupposition NLI | Core dataset |
| Parrish et al. — NOPE | 2021 | Naturally-occurring presuppositions | Presupposition evaluation |
| Ruis et al. — Goldilocks | 2022 | Scalar & relevance implicature | Implicature evaluation |
| Goodman & Frank — RSA | 2016 | Rational Speech Act framework | Theoretical foundation |
| Louis et al. — Circa | 2020 | Indirect answers to polar questions | Indirect speech acts |
| Yu et al. — CREPE | 2022 | False presupposition detection | Felicity violation detection |
| Zheng et al. — GRICE | 2021 | Grammar-based implicature recovery | Implicature evaluation |
| Shapira et al. — Faux Pas | 2023 | Social pragmatic violation detection | Social felicity |
| Schuster et al. | 2019 | Scalar inference in neural models | Scalar implicature |
| Hu et al. | 2022 | Fine-grained pragmatic decomposition | Evaluation methodology |
| Liu et al. | 2022 | Figurative language understanding | Non-literal language |
| Pandia et al. | 2021 | Discourse-level pragmatic competence | Discourse pragmatics |
| Jiang et al. | 2021 | BERT factuality pragmatics | Presupposition in transformers |
| Park et al. | 2024 | Korean pragmatic evaluation | Cross-lingual pragmatics |
| Yue et al. | 2024 | Chinese conversational implicature | Cross-lingual pragmatics |
| Tsvilodub et al. | 2025 | Number word pragmatics in LLMs | Scalar semantics |
| Qiu et al. | 2025 | Wavelength pragmatic evaluation | Pragmatic evaluation |
| Yu et al. | 2025 | Pragmatic mind of machines | LLM pragmatic reasoning |
| Su et al. | 2025 | Speech act annotation | Speech act classification |
| Jian et al. | 2024 | LLMs as pragmatic speakers | Pragmatic production |

---

## 9. Summary

The literature reveals that while there has been substantial progress in evaluating LLMs on individual pragmatic phenomena (implicature, presupposition, reference, deixis), no existing work systematically evaluates felicity condition recognition as a unified capability. The proposed research on pragmatic sensitivity to (in)felicity addresses this gap by:

1. Drawing on established benchmarks (PUB, IMPPRES, NOPE) as methodological foundations
2. Extending evaluation to felicity condition recognition across speech act types
3. Testing not just detection but response behavior when felicity conditions are violated
4. Leveraging both MCQA and generation-based evaluation formats

The PUB benchmark and its evaluation code provide the most immediately useful foundation for building a felicity-focused evaluation pipeline. The IMPPRES and NOPE datasets offer complementary NLI-framed evaluation data for presupposition-related felicity conditions. The RSA framework offers a formal theoretical grounding for expected pragmatic behavior.
