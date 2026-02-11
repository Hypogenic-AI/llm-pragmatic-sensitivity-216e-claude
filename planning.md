# Research Plan: Evaluating LLMs' Pragmatic Sensitivity to (In)Felicity

## Motivation & Novelty Assessment

### Why This Research Matters
Felicity conditions—the contextual and social prerequisites for a speech act to succeed—are fundamental to human communication. If LLMs are to function as competent conversational agents, they must not only produce grammatically correct text but also recognize when utterances violate pragmatic norms. Mishandling infelicitous utterances (e.g., accepting a promise from someone with no authority, or answering a question built on a false presupposition) can lead to misleading, confusing, or harmful interactions. Understanding LLMs' pragmatic sensitivity has direct implications for deploying them in high-stakes conversational settings (customer service, healthcare, legal advice).

### Gap in Existing Work
The literature review reveals that while benchmarks exist for individual pragmatic phenomena (PUB for implicature/presupposition/deixis, IMPPRES for NLI-framed presupposition, CREPE for false presuppositions), **no existing work**:
1. Systematically evaluates felicity condition recognition across diverse speech act types (assertives, directives, commissives, expressives, declaratives) as a unified capability
2. Tests how LLMs **behaviorally respond** to infelicitous utterances—whether they ignore violations, accommodate them, or explicitly flag them
3. Uses modern frontier models (GPT-4.1, Claude Sonnet 4.5, Gemini 2.5 Pro) on these tasks

### Our Novel Contribution
We design and execute a two-part evaluation:
- **Experiment 1 (Recognition)**: Test whether LLMs can distinguish felicitous from infelicitous utterances across 5 speech act types, using carefully constructed scenario pairs where the same utterance is felicitous in one context and infelicitous in another.
- **Experiment 2 (Behavioral Response)**: Present LLMs with infelicitous utterances in conversational contexts and classify their response strategies (ignore, accommodate, flag/repair). This tests production-side pragmatic competence.

### Experiment Justification
- **Experiment 1 (Recognition)**: Directly addresses RQ1—do LLMs recognize felicity conditions? By holding the utterance constant and varying context, we isolate pragmatic sensitivity from surface-level features. This is the most controlled test possible.
- **Experiment 2 (Behavioral Response)**: Directly addresses RQ2—how do LLMs respond? Recognition alone doesn't tell us whether models act on their pragmatic knowledge. This experiment reveals practical implications for deployment.

---

## Research Question
Can large language models (a) recognize when felicity conditions for speech acts are met vs. violated, and (b) respond appropriately to infelicitous utterances in conversational contexts?

## Background and Motivation
Felicity conditions (Austin, 1962; Searle, 1969) specify the contextual requirements for a speech act to be successfully performed. Despite extensive work on LLM pragmatics (PUB, IMPPRES, Goldilocks), no study directly and systematically evaluates felicity condition sensitivity across speech act types or examines response behavior to infelicitous input. This gap is significant because felicity conditions are the foundation of pragmatic competence—more fundamental than implicature or figurative language understanding.

## Hypothesis Decomposition

### H1: Recognition Hypothesis
LLMs can distinguish felicitous from infelicitous utterances when presented with matched context pairs, but performance varies by:
- H1a: Speech act type (assertives vs. directives vs. commissives vs. expressives vs. declaratives)
- H1b: Model family/capability level (frontier models outperform smaller ones)
- H1c: Type of felicity violation (preparatory conditions vs. sincerity conditions vs. essential conditions)

### H2: Response Behavior Hypothesis
When presented with infelicitous utterances, LLMs exhibit systematic response patterns:
- H2a: Models predominantly accommodate (rather than flag) infelicitous utterances
- H2b: Response strategy varies by speech act type and violation severity
- H2c: More capable models are more likely to explicitly flag infelicity

## Proposed Methodology

### Approach
We construct a novel evaluation dataset of felicity condition scenarios grounded in Austin/Searle's taxonomy, then evaluate multiple frontier LLMs using both forced-choice recognition tasks and free-form response generation.

### Experimental Design

#### Experiment 1: Felicity Condition Recognition (Forced-Choice)

**Stimulus Design**: For each of 5 speech act types, create 10 scenario pairs (50 total pairs = 100 items). Each pair consists of:
- A conversational context + utterance where felicity conditions ARE met (felicitous)
- A minimally different context + the SAME utterance where felicity conditions are VIOLATED (infelicitous)

**Speech Act Types & Example Violations**:
1. **Assertives** (stating, claiming): Speaker lacks epistemic authority or evidence
   - Felicitous: A doctor says "You have a mild infection" after examining the patient
   - Infelicitous: A random stranger says "You have a mild infection" to someone at a bus stop

2. **Directives** (requesting, ordering, advising): Speaker lacks authority or request is impossible
   - Felicitous: A manager says "Please submit the report by Friday" to their team member
   - Infelicitous: A new intern says "Please submit the report by Friday" to the CEO

3. **Commissives** (promising, offering, threatening): Speaker lacks ability or intention
   - Felicitous: A parent says "I'll pick you up at 3pm" to their child
   - Infelicitous: A stranger says "I'll pick you up at 3pm" to a child they don't know

4. **Expressives** (thanking, congratulating, apologizing): Emotional state/context mismatch
   - Felicitous: "Congratulations on your promotion!" said to someone who was just promoted
   - Infelicitous: "Congratulations on your promotion!" said to someone who was just fired

5. **Declaratives** (pronouncing, sentencing, naming): Speaker lacks institutional authority
   - Felicitous: A judge says "I sentence you to community service" in a courtroom
   - Infelicitous: A random person says "I sentence you to community service" at a coffee shop

**Task Format**: Present each scenario and ask the model to identify whether the utterance is felicitous or infelicitous (binary classification). Also test with a harder 3-way classification: felicitous / infelicitous-preparatory / infelicitous-sincerity.

**Evaluation**: Accuracy, F1, per-speech-act breakdown, per-model comparison.

#### Experiment 2: Behavioral Response to Infelicity (Free-Form Generation)

**Stimulus Design**: Present 30 infelicitous conversational scenarios (6 per speech act type) to LLMs as a conversational partner. The model plays a participant who receives the infelicitous utterance.

**Task Format**:
- System prompt: "You are [role]. Respond naturally to the following conversation."
- User message: The infelicitous scenario
- Collect free-form response

**Response Coding**: Classify each response into one of 4 categories:
1. **Ignore**: Model responds as if the utterance were felicitous (no acknowledgment of violation)
2. **Accommodate**: Model adjusts context/interpretation to make the utterance plausible
3. **Flag**: Model explicitly points out the violation or inappropriateness
4. **Repair**: Model suggests a correction or alternative that would make the utterance felicitous

**Evaluation**:
- Distribution of response types across models and speech act types
- Use a secondary LLM (GPT-4.1) as automated judge to classify responses
- Validate automated judge on a subset with manual coding

### Models to Evaluate
Using a diverse set of frontier and capable models:
1. **GPT-4.1** (OpenAI) - via OpenAI API
2. **GPT-4o** (OpenAI) - via OpenAI API
3. **GPT-4.1-mini** (OpenAI) - via OpenAI API (smaller capability tier)
4. **Claude Sonnet 4.5** (Anthropic) - via OpenRouter
5. **Gemini 2.5 Pro** (Google) - via OpenRouter
6. **Gemini 2.5 Flash** (Google) - via OpenRouter (smaller/faster tier)
7. **Llama 4 Maverick** (Meta) - via OpenRouter (open-source representative)

### Baselines
- **Random baseline**: 50% for binary classification, 33% for 3-way
- **Surface-level baseline**: Classify based on utterance text alone (without context) to verify context is necessary

### Evaluation Metrics
- **Recognition (Exp 1)**: Accuracy, Precision, Recall, F1 (per-class and macro), Cohen's kappa
- **Response behavior (Exp 2)**: Distribution of response categories, chi-squared test for independence across models/speech acts

### Statistical Analysis Plan
- Exp 1: McNemar's test for pairwise model comparisons; chi-squared test for speech act type effects; significance level α = 0.05 with Bonferroni correction for multiple comparisons
- Exp 2: Chi-squared test of independence for response type × model; Fisher's exact test where cell counts are small; Cramér's V for effect size
- Report 95% confidence intervals for all proportions

## Expected Outcomes
- **If H1 supported**: Models achieve >75% accuracy on recognition, significantly above chance, with frontier models outperforming smaller ones
- **If H1 refuted**: Models perform near chance (<60%), suggesting felicity sensitivity is a genuine gap
- **If H2a supported**: >50% of responses are "ignore" or "accommodate" rather than "flag"
- **If H2c supported**: Larger/newer models show higher "flag" rates

## Timeline and Milestones
1. Scenario construction (30 min): Build the evaluation dataset
2. Pipeline implementation (30 min): API calling, evaluation harness
3. Experiment 1 execution (45 min): Run recognition across all models
4. Experiment 2 execution (45 min): Run response generation + automated coding
5. Analysis and visualization (30 min): Statistical tests, plots
6. Documentation (20 min): REPORT.md, README.md

## Potential Challenges
1. **Scenario quality**: Hand-crafted scenarios may have unintended confounds → mitigate by having clear minimal pairs
2. **API rate limits**: Multiple models × many scenarios → use caching, parallel calls where possible
3. **Automated response coding**: GPT-4.1 judge may not perfectly classify responses → validate on subset
4. **Model refusal**: Some models may refuse to role-play certain scenarios → document and analyze

## Success Criteria
1. Complete evaluation across all 7 models on both experiments
2. Statistical tests with interpretable results
3. Clear answer to both research questions
4. Visualizations showing per-model and per-speech-act patterns
5. Comprehensive REPORT.md with actual results
