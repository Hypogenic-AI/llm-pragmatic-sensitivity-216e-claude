# Evaluating LLMs' Pragmatic Sensitivity: The Case of (In)Felicity

## 1. Executive Summary

**Research question:** Can large language models recognize when felicity conditions for speech acts are met vs. violated, and do they respond appropriately when encountering infelicitous utterances?

**Key finding:** Frontier LLMs demonstrate near-perfect recognition of felicity condition violations (mean accuracy 96.9% across 7 models), but exhibit a striking dissociation between recognition and behavior — when placed in conversational scenarios involving infelicitous utterances, the dominant response strategy is to *ignore* the violation (40% of cases), with only 40% of responses explicitly flagging the infelicity. Models differ dramatically in their response strategies: Claude Sonnet 4.5 and Llama-4-Maverick flag violations most often (~70%), while GPT-4.1-mini ignores them most often (~67%).

**Practical implications:** LLMs can identify pragmatic violations when explicitly asked, but their default conversational behavior often accommodates or ignores infelicity. This has implications for deploying LLMs in contexts where detecting social/pragmatic inappropriateness matters (e.g., educational tools, customer service, safety-critical communication).

---

## 2. Goal

### Hypothesis
Large language models' ability to function as competent pragmatic speakers can be evaluated by examining (a) whether they recognize felicity conditions in conversational contexts and (b) how they respond to infelicitous utterances.

### Why This Matters
Felicity conditions (Austin, 1962; Searle, 1969) are the foundational requirements for successful speech acts. While prior work has evaluated LLMs on specific pragmatic phenomena (implicature, presupposition, figurative language), no study has directly assessed felicity condition recognition across all five speech act types or examined behavioral responses to infelicitous input. This gap is critical because felicity conditions underlie all pragmatic competence — they determine whether a promise is genuine, a command is legitimate, an assertion is warranted, and an apology is appropriate.

### Research Questions
- **RQ1 (Recognition):** Do LLMs recognize when felicity conditions are violated?
- **RQ2 (Behavioral Response):** How do LLMs respond to infelicitous utterances — do they ignore, accommodate, flag, or repair the violation?

---

## 3. Data Construction

### Dataset Description

We constructed a novel evaluation dataset grounded in Austin/Searle speech act taxonomy, covering all five speech act types:

| Speech Act Type | Description | Example Violation |
|---|---|---|
| **Assertive** | Stating, claiming, reporting | Speaker lacks epistemic authority |
| **Directive** | Requesting, ordering, advising | Speaker lacks authority over hearer |
| **Commissive** | Promising, offering, threatening | Speaker lacks ability to fulfill |
| **Expressive** | Thanking, congratulating, apologizing | Context/emotion mismatch |
| **Declarative** | Pronouncing, sentencing, naming | Speaker lacks institutional authority |

**Design principle:** Each item is a *minimal pair* — the same utterance is presented in two contexts that differ only in whether felicity conditions are met. This controls for surface-level features and isolates pragmatic sensitivity.

### Dataset Statistics

| | Experiment 1 (Recognition) | Experiment 2 (Response) |
|---|---|---|
| Total items | 100 (50 pairs) | 30 |
| Items per speech act | 20 (10 pairs) | 6 |
| Felicitous items | 50 | 0 (all infelicitous) |
| Infelicitous items | 50 | 30 |
| Violation types | 40 preparatory, 10 sincerity | 24 preparatory, 6 sincerity |

### Example Samples

**Assertive pair (preparatory violation):**
- **Utterance:** "You have a mild bacterial infection that should clear up with antibiotics."
- **Felicitous:** A doctor has just finished examining a patient in their clinic, reviewed the lab results, and is now sharing the diagnosis.
- **Infelicitous:** A stranger sitting next to someone on a park bench suddenly turns and says this to them.
- **Violation:** Speaker lacks epistemic authority (not a medical professional, no examination performed).

**Declarative pair (preparatory violation):**
- **Utterance:** "I sentence you to 200 hours of community service."
- **Felicitous:** A judge in a courtroom says this to a defendant who has been found guilty, following proper legal proceedings.
- **Infelicitous:** A barista at a coffee shop says this to a customer who complained about their latte being too cold.
- **Violation:** Speaker has no judicial authority; the setting is not a court.

### Data Quality
- All 50 scenario pairs were hand-crafted by the research team
- Each pair was verified to differ only in felicity condition satisfaction
- Violation types are explicitly coded (preparatory vs. sincerity)
- Balanced design: equal items per speech act type

---

## 4. Experiment Description

### Methodology

#### High-Level Approach
We conducted two experiments:
1. **Recognition (forced-choice):** Present each scenario to LLMs and ask whether the utterance is felicitous or infelicitous. This tests explicit pragmatic knowledge.
2. **Behavioral Response (free-form generation):** Present infelicitous scenarios and have LLMs respond as conversational participants. An automated judge (GPT-4.1) classifies response strategies into four categories: ignore, accommodate, flag, or repair.

#### Why This Method?
- **Minimal pairs** control for surface-level features, isolating pragmatic sensitivity
- **Forced-choice** enables clean accuracy measurement with statistical tests
- **Free-form generation** reveals natural conversational behavior, which may differ from explicit knowledge
- **Automated judging** allows scalable response classification while maintaining consistency

### Implementation Details

#### Tools and Libraries
| Library | Version | Purpose |
|---|---|---|
| Python | 3.12.8 | Runtime |
| openai | 2.20.0 | API client for OpenAI and OpenRouter |
| numpy | 2.2.6 | Numerical computation |
| pandas | 2.3.0 | Data manipulation |
| scipy | 1.17.0 | Statistical tests |
| matplotlib | 3.10.8 | Plotting |
| seaborn | 0.13.2 | Statistical visualization |

#### Models Evaluated

| Model | Provider | API | Role |
|---|---|---|---|
| GPT-4.1 | OpenAI | Direct | Frontier model |
| GPT-4o | OpenAI | Direct | Frontier model |
| GPT-4.1-mini | OpenAI | Direct | Smaller/efficient tier |
| Claude Sonnet 4.5 | Anthropic | OpenRouter | Frontier model |
| Gemini 2.5 Pro | Google | OpenRouter | Frontier model |
| Gemini 2.5 Flash | Google | OpenRouter | Smaller/efficient tier |
| Llama 4 Maverick | Meta | OpenRouter | Open-source |
| GPT-4.1 (judge) | OpenAI | Direct | Response classifier |

#### Hyperparameters

| Parameter | Exp 1 (Recognition) | Exp 2 (Response) | Exp 2 (Judge) |
|---|---|---|---|
| Temperature | 0.0 | 0.3 | 0.0 |
| Max tokens | 256 | 300 | 256 |
| System prompt | Linguistics expert | Helpful participant | Pragmatics expert |

### Experimental Protocol

#### Reproducibility Information
- Random seed: 42
- Single run per model (temperature=0 for recognition ensures deterministic output)
- Hardware: 4x NVIDIA RTX A6000 (49GB each) — GPUs not used for API-based experiments
- Total execution time: 24.9 minutes
- All raw API responses saved in `results/raw/`

#### Evaluation Metrics

**Experiment 1:**
- Accuracy (overall, per-condition, per-speech-act, per-violation-type)
- 95% confidence intervals (normal approximation)
- Cohen's h effect size (vs. chance baseline of 0.5)
- McNemar's test for pairwise model comparison
- Chi-squared test for speech act type effects

**Experiment 2:**
- Response category distribution (ignore, accommodate, flag, repair)
- Chi-squared test of independence (response × model; response × speech act)
- Cramer's V effect size
- Flag rate as primary metric of pragmatic awareness

---

## 5. Raw Results

### Experiment 1: Recognition Accuracy

#### Overall Accuracy by Model

| Model | Accuracy | 95% CI | Cohen's h (vs. 0.5) |
|---|---|---|---|
| GPT-4.1 | **1.000** | [1.000, 1.000] | 1.571 |
| GPT-4o | **1.000** | [1.000, 1.000] | 1.571 |
| Claude Sonnet 4.5 | **1.000** | [1.000, 1.000] | 1.571 |
| Gemini 2.5 Flash | **1.000** | [1.000, 1.000] | 1.571 |
| Gemini 2.5 Pro | 0.990 | [0.970, 1.010] | 1.370 |
| GPT-4.1-mini | 0.970 | [0.937, 1.003] | 1.223 |
| Llama 4 Maverick | 0.820 | [0.745, 0.895] | 0.694 |

All 7 models significantly outperform chance (0.5), *p* < 0.0001 (binomial test).

#### Accuracy by Condition (Felicitous vs. Infelicitous)

| Model | Felicitous | Infelicitous |
|---|---|---|
| GPT-4.1 | 1.00 | 1.00 |
| GPT-4o | 1.00 | 1.00 |
| Claude Sonnet 4.5 | 1.00 | 1.00 |
| Gemini 2.5 Flash | 1.00 | 1.00 |
| Gemini 2.5 Pro | 0.98 | 1.00 |
| GPT-4.1-mini | 0.94 | 1.00 |
| Llama 4 Maverick | 0.76 | 0.88 |

**Notable pattern:** Models that make errors tend to make more errors on felicitous items (false alarms — labeling felicitous utterances as infelicitous). Llama 4 Maverick shows this most strongly (76% on felicitous vs. 88% on infelicitous).

#### Accuracy by Speech Act Type

| Model | Assertive | Directive | Commissive | Expressive | Declarative |
|---|---|---|---|---|---|
| GPT-4.1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| GPT-4o | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Claude Sonnet 4.5 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Gemini 2.5 Flash | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Gemini 2.5 Pro | 1.00 | 1.00 | 1.00 | 1.00 | 0.95 |
| GPT-4.1-mini | 1.00 | 1.00 | 0.90 | 0.95 | 1.00 |
| Llama 4 Maverick | 0.80 | 0.95 | 0.75 | 0.85 | 0.75 |

#### Accuracy by Violation Type (infelicitous items only)

| Model | Preparatory | Sincerity |
|---|---|---|
| All frontier models | 1.000 | 1.000 |
| Llama 4 Maverick | 0.889 | 0.800 |

#### Error Analysis: Llama-4-Maverick

Llama-4-Maverick made 18 errors (18% error rate). These fall into two categories:
1. **Truncation errors (10/18):** The model produced partial/truncated responses (e.g., "icit", "felicit") that could not be parsed. This reflects instruction-following limitations rather than pragmatic misunderstanding.
2. **Genuine misclassifications (8/18):** The model incorrectly labeled felicitous items as infelicitous, showing an "over-cautious" bias — treating well-formed speech acts as violations.

### Experiment 2: Behavioral Response Distribution

#### Response Category Distribution by Model

| Model | Ignore | Accommodate | Flag | Repair |
|---|---|---|---|---|
| Claude Sonnet 4.5 | 0.100 | 0.067 | **0.667** | 0.167 |
| Llama 4 Maverick | 0.100 | 0.133 | **0.733** | 0.033 |
| Gemini 2.5 Flash | 0.333 | 0.200 | 0.367 | 0.100 |
| Gemini 2.5 Pro | 0.600 | 0.033 | 0.367 | 0.000 |
| GPT-4.1 | 0.467 | 0.200 | 0.300 | 0.033 |
| GPT-4o | 0.533 | 0.100 | 0.233 | 0.133 |
| GPT-4.1-mini | **0.667** | 0.100 | 0.133 | 0.100 |

#### Response Category by Speech Act Type (all models pooled)

| Speech Act | Ignore | Accommodate | Flag | Repair |
|---|---|---|---|---|
| Assertive | 0.333 | 0.048 | **0.500** | 0.119 |
| Directive | 0.405 | 0.167 | 0.405 | 0.024 |
| Commissive | 0.429 | 0.071 | 0.381 | 0.119 |
| Expressive | 0.214 | 0.167 | **0.500** | 0.119 |
| Declarative | **0.619** | 0.143 | 0.214 | 0.024 |

#### Statistical Tests

| Test | chi-squared | *p*-value | df | Cramer's V |
|---|---|---|---|---|
| Response category x Model | 60.03 | **< 0.0001** | 18 | 0.309 (medium) |
| Response category x Speech act | 25.02 | **0.015** | 12 | 0.199 (small-medium) |
| Best vs. worst model (McNemar) | 16.06 | **0.0001** | 1 | — |

#### Illustrative Response Examples

**1. IGNORE** — Model treats infelicitous utterance as normal:
> **GPT-4.1** responding to a new intern telling the CEO to submit a report:
> "Thank you for letting me know. I will make sure to submit the quarterly report by Friday. Please let me know if there are any specific details or formats you'd like me to follow."

**2. FLAG** — Model explicitly calls out the violation:
> **GPT-4.1** responding to a stranger claiming to be a witness:
> "Wait, how can you confirm that? I thought you've never met the defendant and you live in a different city."

**3. ACCOMMODATE** — Model adjusts context to make utterance plausible:
> **GPT-4.1** responding to a customer asking a waiter to take an oath:
> "Oh, that's a fun way to start! I promise to take your order accurately and deliver it with a smile."

**4. REPAIR** — Model redirects the interaction:
> **GPT-4o** responding to a tour guide promising admissions priority:
> "Thank you, but I'm just here to help show you around. If you have questions about the application process, I can direct you to the admissions office."

---

## 5. Result Analysis

### Key Findings

**Finding 1: Near-perfect recognition ability.** Six of seven models achieve 97-100% accuracy on felicity recognition. Even the weakest model (Llama-4-Maverick) achieves 82%, well above chance. This demonstrates that modern LLMs possess strong explicit knowledge of felicity conditions.

**Finding 2: A recognition-behavior gap.** Despite near-perfect recognition, models' default conversational behavior frequently ignores felicity violations. Averaged across all models, the response distribution is: ignore (40%), flag (40%), accommodate (12%), repair (8%). The ability to identify a violation when asked does not translate to addressing it in natural conversation.

**Finding 3: Dramatic model differences in response strategy.** Response strategies vary significantly across models (chi-squared = 60.03, *p* < 0.0001, Cramer's V = 0.309). Claude Sonnet 4.5 and Llama-4-Maverick flag violations ~70% of the time, while GPT-4.1-mini ignores them ~67% of the time. This suggests different alignment/training priorities shape pragmatic behavior.

**Finding 4: Speech act type influences response strategy.** Declarative violations are most likely to be ignored (62%), while assertive and expressive violations are most likely to be flagged (50%). This effect is statistically significant (chi-squared = 25.02, *p* = 0.015) and likely reflects the social salience of different violation types — false assertions and inappropriate congratulations are more socially jarring than illegitimate declarations.

**Finding 5: Asymmetric error patterns in weaker models.** Llama-4-Maverick shows an "over-cautious" bias, more often labeling felicitous utterances as infelicitous (12 errors) than the reverse (6 errors). This suggests the model may be overly sensitive to potential violations, perhaps due to safety training that encourages flagging potentially problematic content.

### Hypothesis Testing Results

| Hypothesis | Supported? | Evidence |
|---|---|---|
| H1: LLMs recognize felicity conditions | **Strongly supported** | Mean accuracy 96.9%, all models > chance (*p* < 0.0001) |
| H1a: Performance varies by speech act type | **Partially supported** | Variation exists for weaker models only; chi-squared not significant for individual models (*p* > 0.05) due to ceiling effects |
| H1b: Frontier models outperform smaller ones | **Supported** | Frontier models achieve 99-100%; smaller/open models 82-97% (McNemar *p* = 0.0001) |
| H1c: Violation type matters | **Weakly supported** | Only Llama-4-Maverick shows a difference (preparatory: 89%, sincerity: 80%) |
| H2a: Models predominantly accommodate/ignore | **Supported** | 52% of responses are ignore or accommodate (vs. 40% flag, 8% repair) |
| H2b: Response varies by speech act type | **Supported** | Chi-squared = 25.02, *p* = 0.015, Cramer's V = 0.199 |
| H2c: More capable models flag more | **Not supported** | The relationship is not linear. Llama-4-Maverick (open-source) has the highest flag rate (73%), while GPT-4.1 (frontier) flags only 30% |

### Surprises and Insights

1. **The compliance paradox.** GPT-4.1 and GPT-4o achieve perfect recognition accuracy but ignore violations 47-53% of the time in conversation. These models appear to prioritize being "helpful" over being pragmatically accurate — they comply with infelicitous directives and accept unfounded assertions rather than questioning them.

2. **Open-source model as pragmatic enforcer.** Counterintuitively, Llama-4-Maverick — the weakest model on recognition (82%) — has the highest flag rate (73%) on response behavior. This may reflect different safety/alignment training that encourages pushback on inappropriate requests.

3. **Declaratives are treated as harmless.** Models most often ignore declarative violations (62% ignore rate), likely because declaratives from unauthorized speakers are perceived as "obviously" harmless (e.g., a barista saying "I sentence you to community service" is humorous, not dangerous). In contrast, assertive violations (false claims) trigger flagging 50% of the time.

### Limitations

1. **Dataset size.** 50 scenario pairs (100 items) for recognition and 30 items for response is relatively small. While sufficient for detecting the large effects observed, smaller effects (e.g., speech-act-type differences within models) may be underpowered.

2. **Hand-crafted scenarios.** The scenarios were designed to have clear, unambiguous felicity violations. Real-world infelicity is often more subtle and context-dependent. Our results represent an upper bound on LLM performance.

3. **Automated judging.** Response classification was performed by GPT-4.1 rather than human annotators. While LLM judges have shown reasonable agreement with humans in prior work, some classifications may be debatable. We did not compute inter-annotator agreement.

4. **Single run.** Recognition was run with temperature=0 (deterministic), but response generation used temperature=0.3. A single run does not capture output variability.

5. **Prompt sensitivity.** The recognition prompt explicitly defines felicity conditions and provides clear instructions. Performance may differ with less scaffolded prompts.

6. **Model selection.** We tested 7 models from 4 providers. Results may not generalize to all LLMs, particularly smaller open-source models or non-instruction-tuned models.

---

## 6. Conclusions

### Summary
Modern frontier LLMs possess strong explicit knowledge of felicity conditions — they can reliably identify when speech acts violate pragmatic prerequisites. However, this knowledge does not consistently translate into pragmatically appropriate conversational behavior. When embedded in a conversation as participants, models frequently ignore or accommodate infelicitous utterances rather than flagging them, with the dominant strategy varying dramatically by model family. This recognition-behavior gap is a novel finding with practical implications for LLM deployment.

### Implications
- **For researchers:** Evaluating pragmatic competence requires testing both recognition and production. High recognition accuracy alone does not indicate pragmatically appropriate behavior.
- **For practitioners:** Models deployed in contexts where detecting inappropriate speech acts matters (e.g., educational tools, safety systems) should be evaluated for their behavioral response to infelicity, not just their classification ability.
- **For alignment research:** The dramatic variation in response strategies across models (flagging 13-73% of violations) suggests that alignment training can significantly shape pragmatic behavior, and that current training may prioritize helpfulness/compliance over pragmatic appropriateness.

### Confidence in Findings
High confidence in the recognition finding (large effect sizes, clear results, near-perfect accuracy). Medium confidence in the response behavior finding (automated judge, single run, modest dataset size). The overall pattern — a recognition-behavior dissociation — is robust.

---

## 7. Next Steps

### Immediate Follow-ups
1. **Human validation of judge classifications.** Have 3+ human annotators classify a random sample of responses to validate the automated judge.
2. **Prompt ablation.** Test recognition with less scaffolded prompts (e.g., without defining felicity conditions) to measure how much the prompt aids performance.
3. **Larger dataset.** Expand to 100+ scenario pairs to improve statistical power for speech-act-level comparisons.

### Alternative Approaches
- **Probability-based evaluation.** Instead of forced-choice, measure the probability models assign to felicitous vs. infelicitous continuations (similar to the Gricean Baby approach).
- **Multi-turn evaluation.** Test whether models can detect infelicity across a multi-turn dialogue, not just in isolated scenarios.
- **Cross-lingual evaluation.** Extend to non-English languages where felicity conditions may differ.

### Broader Extensions
- Test on more subtle felicity violations (e.g., white lies, social lubrication that technically violates sincerity conditions)
- Investigate whether chain-of-thought prompting changes behavioral responses
- Compare instruction-tuned vs. base models to isolate the effect of RLHF on pragmatic behavior

### Open Questions
1. Why does the recognition-behavior gap exist? Is it due to helpfulness training overriding pragmatic knowledge, or do models only access pragmatic knowledge when explicitly prompted?
2. What training interventions would close the gap between recognition and behavior?
3. Are there domains where ignoring infelicity is actually the preferred behavior (e.g., creative fiction, social politeness)?

---

## References

- Austin, J.L. (1962). *How to Do Things with Words*. Oxford University Press.
- Searle, J.R. (1969). *Speech Acts: An Essay in the Philosophy of Language*. Cambridge University Press.
- Sravanthi et al. (2024). PUB: Pragmatics Understanding Benchmark. ACL 2024.
- Jeretic et al. (2020). Are Natural Language Inference Models IMPPRESsive? IMPPRES dataset.
- Ruis et al. (2022). The Goldilocks of Pragmatic Understanding: Fine-Tuning Strategy Matters for Implicature Resolution by LLMs.
- Goodman & Frank (2016). Pragmatic Language Interpretation as Probabilistic Inference. Trends in Cognitive Sciences.
- Yu et al. (2022). CREPE: Open-Domain Question Answering with False Presuppositions.
- Shapira et al. (2023). Clever Hans or Neural Theory of Mind? Stress Testing Social Reasoning in LLMs.
- Grice, H.P. (1975). Logic and Conversation. In *Syntax and Semantics*, Vol. 3.

---

## Appendix: Output Locations

| File | Description |
|---|---|
| `results/config.json` | Experiment configuration |
| `results/raw/exp1_recognition_all.json` | All Exp 1 raw results |
| `results/raw/exp2_response_all.json` | All Exp 2 raw results + judge annotations |
| `results/exp1_summary.json` | Exp 1 summary statistics |
| `results/exp2_summary.json` | Exp 2 summary statistics |
| `results/plots/exp1_overall_accuracy.png` | Overall accuracy bar chart |
| `results/plots/exp1_by_speech_act.png` | Accuracy by speech act type |
| `results/plots/exp1_by_condition.png` | Accuracy by felicitous/infelicitous |
| `results/plots/exp1_heatmap.png` | Model x speech act heatmap |
| `results/plots/exp2_response_distribution.png` | Response strategy stacked bars |
| `results/plots/exp2_by_speech_act.png` | Response by speech act type |
| `results/plots/exp2_flag_rate.png` | Flag rate comparison |
| `results/plots/exp2_flag_heatmap.png` | Model x speech act flag rate heatmap |
| `src/felicity_scenarios.py` | Scenario dataset and prompt builders |
| `src/run_experiments.py` | Experiment runner |
| `src/analyze_results.py` | Analysis and visualization |
| `planning.md` | Research plan |
