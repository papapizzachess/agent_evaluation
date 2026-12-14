---
title: "Does the Final Answer Measure the Agent?"
subtitle: "Outcome-Only, Trajectory-Aware, and Human Evaluation of a Research-Assistant Agent"
author: "Ben Li"
date: "CS 6170 · Fall 2026 · December 7, 2026"
lang: en-US
bibliography: references.bib
link-citations: true
fontsize: 10pt
geometry: margin=0.75in
colorlinks: true
linkcolor: blue
urlcolor: blue
header-includes:
  - \usepackage{microtype}
  - \usepackage{float}
  - \setlength{\emergencystretch}{3em}
abstract: |
  Final-answer accuracy measures task success but can obscure how a research agent obtains and supports its answer. This project compares outcome-only, trajectory-aware, and human evaluations on 14,400 trajectories from Qwen3-1.7B, 4B, and 8B models answering 400 HotpotQA questions under three sampling seeds. ReAct interleaves reasoning with actions such as searching and reading, using the observations to guide the next step. The controlled grid compares ReAct with thinking enabled and disabled, closed-book answering, and single-shot retrieval-augmented generation. Among judge-correct ReAct answers, 12.7–32.4% fail a gold-citation grounding criterion. These cases are associated with higher closed-book accuracy, although this does not establish memorization as their cause. Human and unrestricted accuracy rankings coincide, but agreement falls to Kendall's tau of 0.60 when accuracy is evaluated under a common token threshold. The LLM holistic judge has the highest observed correlation with human process scores (Spearman's rho = 0.746; corrected 95% question-cluster interval [0.661, 0.813]), exceeding the point estimates of the two rule-based metrics specified in the hypothesis. Thinking improves average accuracy for 4B and 8B while reducing all-three-attempt success; the 1.7B thinking configuration additionally exhibits substantial tool-call parsing failures. The results support reporting answer quality, evidence use, computational cost, and repeated-run consistency separately. Interpretation is limited by a citation-based process proxy, one human annotator, imperfect judge outputs, and a restricted task setting.
---

# Introduction

A research-assistant agent may issue several searches, read documents, revise a hypothesis, and produce a final answer. Scoring only that answer discards the sequence of decisions that produced it. This distinction matters when the agent guesses correctly, relies on prior knowledge instead of retrieved evidence, or cites material that does not support its claims. Conversely, an unsuccessful answer may follow relevant retrieval and useful evidence gathering. These possibilities motivate evaluating the same trajectories from more than one perspective.

The project studies a controlled question-answering agent rather than proposing a new model or training algorithm. It combines three evaluation families: **A**, answer correctness; **B**, deterministic and LLM-based assessments of the research process; and **C**, blinded human process ratings. Its contribution is the measurement of their agreement, disagreement, ranking consequences, and relation to repeated-run reliability on a shared experimental grid.

Four research questions organize the study. **RQ1** asks how often answer correctness and evidence grounding disagree. **RQ2** asks whether outcome, process, and human evaluations rank configurations similarly, especially when computational cost is constrained. **RQ3** asks which automatic signals best track human judgments and what additional inference they require. **RQ4** asks how success changes when a configuration must answer correctly across multiple sampled attempts.

# Background and related work

**Research agents and retrieval.** ReAct interleaves reasoning with actions and observations, making the agent's intermediate behavior available for inspection [@yao2023react]. HotpotQA supplies multi-hop questions and supporting facts, enabling evidence-oriented evaluation in addition to answer matching [@yang2018hotpotqa]. The present agent searches a frozen paragraph collection using BM25 [@robertson2009bm25]. It does not reproduce an open-web research environment: freezing retrieval trades ecological breadth for experimental control. Search-R1 provides a related example of coupling language-model reasoning with search [@jin2025searchr1]; this project instead uses fixed prompts and evaluates existing policies without reinforcement learning.

**Evaluation beyond accuracy.** Agent evaluation benefits from simple baselines, explicit compute accounting, and comparisons under controlled resources [@kapoor2024agents]. These principles motivate including closed-book and single-shot RAG baselines and reporting accuracy against token cost. A complex multi-step agent should not be assumed superior merely because it performs more actions. The study assesses individual steps and categorizes errors using logged actions, a deterministic evidence proxy, and a shared human/LLM rubric. Each process score captures only part of reasoning quality.

**LLM judges and human references.** LLM judges can provide scalable evaluations but exhibit ordering and other biases [@zheng2023judging]. Accordingly, the primary Qwen judge is checked through position swaps, filler padding, and comparison with a Llama judge. Human annotations provide an additional reference, not an unquestionable gold standard. In this study, a single annotator also developed the agent, so blinded presentation reduces some information leakage while leaving annotator dependence and visible differences in trajectory length.

**Reliability across attempts.** The all-attempt-success definition of $\mathrm{pass}^{k}$ follows the reliability motivation of $\tau$-bench [@yao2024taubench]. It differs from the probability that at least one of $k$ attempts succeeds. The Qwen3 family permits comparing thinking and non-thinking modes within each checkpoint [@qwen2025qwen3], but the resulting comparison includes different sampling settings and generation procedures. It is therefore a configuration comparison, not an isolated causal intervention on reasoning alone.

# Methodology

## Task, data, and configurations

The task is to answer multi-hop questions using a fixed Wikipedia-paragraph collection. The benchmark contains 7,405 HotpotQA question records and 66,581 deduplicated paragraphs; 63 questions with conflicting gold-paragraph variants are excluded from sampling. The evaluation sample contains 400 questions: 320 bridge and 80 comparison questions. A separate 50-question pilot is used for debugging and rubric calibration. The repository provides the question files and manifest, with the corpus and BM25 index distributed as ZIP archives. Independent checks confirm the corpus size, all evaluation/pilot gold-document IDs, disjoint question sets, and agreement of the question-ID fingerprints with the manifest and raw trajectories.

The main grid is three Qwen3 model sizes (1.7B, 4B, 8B), each evaluated as ReAct without thinking, ReAct with thinking, closed-book generation, and single-shot RAG. Every configuration answers every evaluation question under seeds 0, 1, and 2: $12\times400\times3=14{,}400$ trajectories. Human-ranking comparisons use only the six ReAct configurations because the human sample excludes the baselines.

The closed-book baseline answers without retrieval. Single-shot RAG retrieves the top five paragraphs once and generates an answer with citations. ReAct exposes `search(query)`, `read(doc_id)`, and `finish(answer, cited_doc_ids)`. Its prompt requires answers to follow from read documents. The agent allows at most ten steps, a 16,000-completion-token cap, and termination after three consecutive unparseable actions. BM25 returns five documents per search. These controls make tool-use failures part of the measured system behavior rather than discarding failed trajectories.

Non-thinking policy generation uses temperature 0.7 and top-p 0.8; thinking uses temperature 0.6 and top-p 0.95. A thinking step has a 1,024-token reasoning budget before visible-action generation. The implementation can append an early-exit instruction when the reasoning budget is exhausted, and removes previous thoughts from subsequent conversation history. Logs retain actions, observations, parse status, termination reasons, and token counts. They identify vLLM as the policy backend. The experiments used two NVIDIA Tesla T4 GPUs, each reporting 15,360 MiB of memory. The supplied Kaggle software and driver snapshot is documented in Appendix B. Total GPU usage was approximately **66 GPU-hours**, as reported by the author; this is an aggregate usage estimate rather than a per-stage benchmark.

## Outcome, process, and human measurements

**Family A: outcome.** Exact match (EM) and answer-token F1 are reported alongside a reference-guided Qwen3-14B-AWQ correctness judgment. The correctness prompt receives the question, reference answer, and predicted answer and asks for semantic equivalence. All 14,400 main scores use a nonmissing judge verdict, so the final study does not mix judge correctness with EM fallback. The judge remains a measurement instrument whose possible errors must be acknowledged.

**Family B: process.** Let $G_q$ be the gold document set, $C_t$ the documents cited by trajectory $t$, and $R_t$ the documents read. The primary grounding proxy is

$$g(t)=\mathbf{1}\{C_t\ne\varnothing\ \land\ C_t\subseteq G_q\}.$$

It requires a nonempty citation set containing only gold documents. It does **not** require citing every gold document, reading all cited documents, or producing a correct answer. The implementation separately records stricter grounding and read-evidence recall, $e(t)=|R_t\cap G_q|/|G_q|$. Repeated searches and rereads contribute to a redundant-call rate $r(t)$. The deterministic composite used for ranking is

$$B(t)=\tfrac13\left[e(t)+g(t)+1-\min(1,r(t))\right].$$

The historical cell names RA-GP, RA-BP, WA-GP, and WA-BP denote the cross of judged correctness with this grounding proxy. “Good” and “bad” process in these labels are shorthand, not validated categorical judgments about the entire research process. RQ1 reports both the fraction ungrounded among correct answers and the fraction grounded among incorrect answers.

The primary LLM process judge uses Qwen3-14B-AWQ to assign a label to every step ($+1$ advances, $0$ neutral, $-1$ harmful) and a holistic score from 1 to 5. It sees a rendered trajectory without model/configuration labels, seed, token counts, automatic scores, or the gold answer. Rendered thoughts and observations are clipped, so the judge does not necessarily inspect every token in the raw log. The rubric requires a positively rated finish to follow from documents actually read.

**Family C: human.** One annotator labels 150 ReAct trajectories using the same step and holistic definitions, plus a primary error category. Sampling is stratified over configuration and correctness–grounding cell, with double allocation weight for the 4B anchor. Before the main annotation, a separate 20-trajectory pilot calibration batch was completed, containing 73 step labels and 20 holistic ratings. Its IDs, label counts, and separation from the main sample have been checked. The main correlations exclude this calibration batch. The final allocation is 20/18 trajectories for 1.7B NT/T, 40/40 for 4B, and 16/16 for 8B. The sample spans 126 distinct questions and contains 654 human step labels. Per-configuration human means are post-stratified to the configuration's cell distribution; when a cell has no labels, the implementation falls back to the configuration's available-label mean. RQ3 correlations, in contrast, use the pooled stratified sample without population reweighting. Annotation times are not recorded in the imported labels, and annotation consistency has not been independently measured.

## Cost, uncertainty, and reliability

Token cost is prompt plus completion tokens summed over a trajectory. It represents recorded model workload, not money, unique context length, or measured GPU time. The matched-cost score is the fraction of trajectories that are correct **and** use no more than 4,607 tokens, the median cost of all ReAct trajectories. Over-budget trajectories count as failures; they are not rerun under a hard token budget. Accuracy–cost Pareto comparisons include all 12 configurations.

Kendall's $\tau$ compares configuration rankings. Spearman's $\rho$ measures automatic-score association with human holistic ratings. Higher-is-worse process metrics are sign-reversed before these correlations. Confidence intervals are percentile bootstraps over questions, retaining dependent seeds and configurations together. The configured analysis defaults are 1,000 resamples for RQ1, RQ3, and RQ4, and 500 for RQ2; the original full analysis invocation was not archived. The corrected RQ3 rerun is confirmed to use 1,000 resamples. Its earlier row-level bootstrap was corrected before this report. Missing metric scores are excluded per metric; they are not imputed from human ratings. Individual correlation intervals do not constitute a paired significance test of differences between metrics.

For a question with $s$ correct outcomes among $n=3$ seeds, the all-success estimator is

$$\widehat{\mathrm{pass}^{k}}=\frac{\binom{s}{k}}{\binom{n}{k}},$$

with zero when $s<k$, averaged over questions. Thus $\mathrm{pass}^{1}$ is average accuracy, and $\mathrm{pass}^{3}$ is the fraction of questions correct in every seed. The code also assigns heuristic divergence categories to failed seeds on mixed-outcome questions. These categories prioritize parse differences and budget limits; the fallback “answer from same evidence” does not verify that two trajectories read identical documents.

## Metrics and evaluation

**RQ1** measures how often judge-correct answers lack grounding and how often judge-incorrect answers meet the grounding criterion. **RQ2** uses Kendall's $\tau$ to compare rankings by unrestricted accuracy, accuracy within 4,607 tokens, the process composite, and human ratings. **RQ3** uses Spearman's $\rho$ to compare automatic scores with human holistic ratings and reports the added model tokens for LLM judging. **RQ4** compares average accuracy ($\mathrm{pass}^{1}$) with the share of questions answered correctly in all three runs ($\mathrm{pass}^{3}$).

# Experimental execution and evidence checks

The synthetic archive contains 2,520 artificial trajectories across 14 configurations on 60 fake questions. It is a pipeline smoke test and contributes no empirical evidence to the findings below. The real pilot contains 600 trajectories (12 configurations, 50 questions, one seed): 569 finish terminations, 22 parse-failure terminations, and nine step-limit terminations. All 22 terminal parse failures occur in the 1.7B thinking configuration. The pilot is distinct from the earlier 120-trajectory smoke run.

For the main study, the supplied 36 shards each contain 400 trajectories. All 14,400 trajectory keys match the final score table. The audit also matches raw final answers, token counts, step counts, termination reasons, EM, and token F1 against that table. Question-ID fingerprints match the evaluation and pilot fingerprints recorded in the study document. The 150 human annotation IDs resolve to scored main trajectories, and the primary step-judge file contains all 7,200 ReAct keys. The newly supplied real benchmark also permits recomputing the outcome, grounding, evidence-recall, composite, cost, and judge-derived score fields from the archived main runs. All 14,400 rows reproduce the saved values within floating-point tolerance. Corpus and index ZIP integrity checks pass; no GPU inference is rerun.

The study record specifies the hypothesis decision rules and documents scope changes and the RQ3 statistical correction.

# Results

NT and T denote thinking disabled and enabled. All percentages in this section use judge-based correctness unless explicitly marked EM. Every main configuration has 1,200 trajectories.

## RQ1: correctness and evidence grounding disagree

| ReAct | Accuracy (%) | Grounded (%) | Ungrounded among correct (%) [95% CI] | Grounded among wrong (%) |
| --- | --- | --- | --- | --- |
| 1.7B NT | 41.0 | 50.7 | 31.7 [25.2, 38.4] | 38.6 |
| 1.7B T | 23.9 | 27.0 | 32.4 [25.7, 39.5] | 14.2 |
| 4B NT | 55.5 | 73.1 | 16.5 [12.0, 21.8] | 60.1 |
| 4B T | 62.6 | 74.9 | 16.2 [12.5, 19.9] | 60.1 |
| 8B NT | 65.2 | 78.8 | 14.2 [10.3, 18.3] | 65.8 |
| 8B T | 69.6 | 80.3 | 12.7 [9.3, 16.1] | 64.4 |

*Table 1. ReAct correctness and grounding. “Ungrounded among correct” is RA-BP divided by all judged-correct trajectories; brackets are 95% question-cluster intervals. “Grounded among wrong” is WA-GP divided by all judged-incorrect trajectories.*

Across all six ReAct settings, ungrounded answers account for 12.7–32.4% of judged-correct answers, exceeding the recorded H1a threshold of 10% in every setting. The model-size means decrease from 32.1% (1.7B) to 16.4% (4B) to 13.4% (8B), meeting H1b's descriptive monotonicity rule. This does not imply that each adjacent size difference is statistically established. The 8B thinking interval also extends below 10%; H1a was defined using point estimates, not a lower confidence bound.

The reverse disagreement is substantial: 14.2–65.8% of judged-incorrect ReAct answers satisfy the citation proxy. The implication is two-sided: answer success does not ensure acceptable citation behavior, and acceptable citations do not ensure semantic correctness. The proxy's permissive definition explains why these are not necessarily examples of completely sound reasoning followed by a wrong answer.

The closed-book analysis compares accuracy on RA-BP questions with accuracy on RA-GP questions for the same model. All six ReAct gaps are positive, from 18.9 to 37.8 percentage points, with their saved intervals excluding zero. For 4B NT, the gap is 37.8 points [20.2, 52.8]; for 4B T, it is 18.9 [5.7, 32.6]. This meets the recorded H1a-mechanism rule and is consistent with parametric knowledge contributing to unsupported correct answers. It is not a causal demonstration of memorization: question difficulty, answer type, and selection into the correctness/grounding cells can also produce associations.

On the same 4B trajectories, EM accuracies are 34.4% NT and 39.2% T, while semantic-judge accuracies are 55.5% and 62.6%. Across the full grid, judge/EM agreement is 81.0% with Cohen's $\kappa=0.614$, demonstrating that the outcome definition itself materially affects interpretation.

## RQ2: rankings depend on whether cost is constrained

| ReAct | Accuracy (%) | Mean tokens | Budget accuracy (%) | Human mean | Human n |
| --- | --- | --- | --- | --- | --- |
| 1.7B NT | 41.0 | 9,759 | 15.2 | 2.53 | 20 |
| 1.7B T | 23.9 | 9,231 | 7.5 | 1.45 | 18 |
| 4B NT | 55.5 | 3,630 | 47.4 | 3.14 | 40 |
| 4B T | 62.6 | 4,884 | 35.9 | 3.30 | 40 |
| 8B NT | 65.2 | 4,166 | 49.9 | 3.72 | 16 |
| 8B T | 69.6 | 5,010 | 39.8 | 3.97 | 16 |

*Table 2. ReAct configuration summaries. Human means are post-stratified scores on a 1–5 scale; the annotation allocation is unequal. Budget accuracy counts every over-budget trajectory as incorrect.*

Without cost control, human and accuracy rankings are identical ($\tau=1.00$, 95% interval [0.60, 1.00]): 8B T, 8B NT, 4B T, 4B NT, 1.7B NT, then 1.7B T. Consequently, this experiment does not support a blanket claim that humans and answer accuracy select different systems.

The result changes under the common token threshold. The matched-cost ranking is 8B NT, 4B NT, 8B T, 4B T, 1.7B NT, and 1.7B T. Its agreement with human ranking is $\tau=0.60$ [0.33, 0.87], meeting H2's point-estimate rule of $\tau<0.8$. The interval extends above 0.8, so uncertainty remains about the magnitude of disagreement. The deterministic process composite has the same ordering as budget accuracy ($\tau=1.00$), but only $\tau=0.60$ agreement with human ranking.

| Model | Baseline | Accuracy (%) | Mean tokens | All-three success (%) |
| --- | --- | --- | --- | --- |
| 1.7B | RAG | 52.5 | 689 | 51.2 |
| 4B | RAG | 61.0 | 689 | 60.5 |
| 8B | RAG | 64.0 | 687 | 63.2 |
| 1.7B | Closed-book | 26.7 | 75 | 22.5 |
| 4B | Closed-book | 25.1 | 72 | 22.8 |
| 8B | Closed-book | 33.2 | 72 | 30.8 |

*Table 3. Simpler baselines. These configurations have no human ratings and are excluded from the six-configuration human-ranking analysis.*

Single-shot RAG achieves 61.0% accuracy at approximately 689 tokens for 4B, versus 62.6% at 4,884 tokens for 4B thinking ReAct. At 8B, RAG reaches 64.0% at 687 tokens, while ReAct NT reaches 65.2% at 4,166 tokens. Their saved paired McNemar test has $p=0.415$. This test treats question–seed pairs as observations without cluster adjustment; its p-values are not definitive cluster-aware significance claims. The accuracy–cost frontier contains 8B closed-book, RAG, ReAct NT, and ReAct T.

\clearpage

## RQ3: the LLM judge best tracks the human process reference

| Metric | Spearman's rho | 95% CI | n | Q |
| --- | --- | --- | --- | --- |
| LLM holistic | 0.746 | [0.661, 0.813] | 146 | 124 |
| Answer token F1 | 0.679 | [0.583, 0.761] | 150 | 126 |
| Judge correctness | 0.611 | [0.488, 0.720] | 150 | 126 |
| Process composite | 0.435 | [0.270, 0.581] | 150 | 126 |
| Fewer redundant calls | 0.380 | [0.228, 0.501] | 150 | 126 |
| Gold-evidence recall | 0.313 | [0.142, 0.469] | 150 | 126 |

*Table 4. Selected RQ3 correlations with corrected 95% question-cluster intervals. $n$ counts valid human–metric pairs; $Q$ counts distinct questions. The full 12-metric table is supplied in the repository.*

The LLM holistic score has the highest observed correlation, $\rho=0.746$ [0.661, 0.813], based on 146 valid pairs from 124 questions. Answer F1 is next at approximately 0.679 [0.583, 0.761]. The two deterministic metrics specified in H3a are substantially lower in point estimate: gold-evidence recall is 0.313 and sign-reversed redundant-call count is 0.380. Thus H3a is not supported by its recorded decision rule. The deterministic composite reaches 0.435, which is also below the LLM holistic point estimate. This comparison does not establish statistical superiority through a paired test, particularly because the available samples differ slightly across metrics.

![Selected automatic metrics versus human holistic ratings. Intervals resample questions, not individual trajectories.](figures/rq3_validity.png){width=88%}

The primary process judge uses about 1,588 prompt-plus-completion tokens per human-sampled trajectory on average, compared with approximately 115 for the correctness judge across the full run set. Deterministic scores require no additional model inference once the trajectory and reference data exist. The saved CPU timing is a shared aggregate measurement, not a separately benchmarked runtime for every metric; it should not be treated as a precise deployment-cost comparison. Human/LLM step-label agreement is $\kappa=0.613$ across 633 valid paired steps out of 654 human-labeled steps.

Judge outputs are imperfect. Of 7,200 primary process judgments, 242 have missing holistic scores after parsing. Four belong to the human sample, leaving 146 paired holistic ratings. All four received low human scores (1 or 2), so complete-case exclusion may bias observed association; its direction and size are not established. The 200-row Llama sample has 15 missing holistic scores and 17 incomplete full parses. The 200-row verbosity file has nine missing holistic scores; overlap with valid original judgments leaves 187 usable comparisons.

Position-swapped judgments are consistent for 121 of 200 pairs (60.5%), below H3b's 90% threshold. Mean verbosity drift is -0.112 on the 1–5 scale, with a saved Wilcoxon $p=0.054$, so that test does not cross its 0.05 threshold. Across 178 valid paired Qwen/Llama ratings, holistic Spearman agreement is 0.814, and Qwen's mean score is 0.242 points lower. Its absolute difference is below the recorded 0.25 threshold. H3b is therefore flagged by one of its three criteria, specifically position inconsistency. A difference between two judges evaluating only Qwen policies is not by itself a clean identification of self-preference; family and general rating calibration remain confounded.

## RQ4: average success and consistent success differ

| ReAct | $\mathrm{pass}^{1}$ (%) | $\mathrm{pass}^{3}$ (%) [95% CI] | $\mathrm{pass}^{3}/\mathrm{pass}^{1}$ | Mixed (%) |
| --- | --- | --- | --- | --- |
| 1.7B NT | 41.0 | 33.00 [28.5, 37.5] | 0.805 | 16.5 |
| 1.7B T | 23.9 | 7.75 [5.5, 10.8] | 0.324 | 35.0 |
| 4B NT | 55.5 | 52.25 [47.5, 57.0] | 0.941 | 7.2 |
| 4B T | 62.6 | 50.75 [46.2, 55.8] | 0.811 | 24.5 |
| 8B NT | 65.2 | 60.75 [55.8, 65.3] | 0.932 | 8.8 |
| 8B T | 69.6 | 59.75 [55.0, 64.2] | 0.859 | 18.5 |

*Table 5. ReAct all-attempt reliability. $\mathrm{pass}^{3}$ requires success on all three seeds. “Mixed” is the fraction of questions with both successful and failed seeds.*

Thinking raises single-run accuracy by 7.1 percentage points for 4B and 4.4 points for 8B. However, all-three-attempt success falls from 52.25% to 50.75% for 4B and from 60.75% to 59.75% for 8B. Mixed-outcome questions increase from 7.25% to 24.5% for 4B and from 8.75% to 18.5% for 8B. These are descriptive differences; individual marginal intervals do not establish significance of the paired changes.

The most severe failure is 1.7B T: average correctness is 23.9%, but all-three success is only 7.75%, and 35% of questions have mixed outcomes. Raw logs show 707 of its 1,200 trajectories terminate in parse failure (58.9%), compared with 22 of 50 pilot trajectories. This configuration's poor results cannot be attributed solely to factual reasoning quality. Tool formatting and the surrounding generation/scaffold interaction are central contributors. The study retains these failures rather than selecting them out.

![Repeated-run reliability of the six ReAct configurations. NT is solid; T is dashed. Success means all selected attempts are correct.](figures/rq4_reliability.png){width=83%}

Only 1.7B T has $\mathrm{pass}^{3}/\mathrm{pass}^{1}<0.7$; the other five ratios range from 0.805 to 0.941. H4 required the threshold in every ReAct configuration and is therefore not supported. Single-shot RAG is comparatively stable, with ratios from 0.976 to 0.992. The seed-difference categories offer diagnostic leads, not causal explanations; for example, the 1.7B T divergence table attributes 197 failed-seed comparisons to parse differences, while that count is neither its total parse-failure terminations nor the number of distinct affected questions.

# Discussion and limitations

**Outcome and process should be reported together.** The central finding is disagreement between imperfect measurements, not that a correct answer is intrinsically untrustworthy or that trajectory scores should replace accuracy. Citation grounding exposes unsupported success while missing other forms of process quality. Human rankings happen to agree with unrestricted accuracy in this experiment, yet rankings change under a budget threshold. The effect of evaluation choice depends on the decision setting.

**Thinking is a resource and interface choice.** Thinking helps 4B and 8B average accuracy but costs more tokens and does not improve their all-three-seed success. The 1.7B result shows that a reasoning mode can interact poorly with tool-call formatting. Different sampling temperatures, action generation, context histories, and parse handling accompany the mode switch. A causal claim about the intrinsic value of reasoning would require a more tightly isolated intervention.

**Human association is not universal evaluator validity.** Ratings come from one developer-annotator under a rubric shared with the LLM judge. Agreement can partly reflect that shared operational definition. The stratified sample overrepresents rare cells and the 4B anchor; pooled RQ3 correlations describe that sample, not an unbiased estimate over all deployment trajectories. Model/configuration names and scores are removed, but thought length can reveal thinking mode. There is no independent estimate of human annotation consistency.

**Uncertainty and missingness constrain claims.** The RQ3 bootstrap now respects repeated questions, while the unchanged point estimates show that the correction concerns uncertainty rather than a new model result. Missing judge scores, especially the four low-rated human cases, remain a possible selection mechanism. Individual correlation intervals and point-estimate hypothesis thresholds should not be mistaken for tests of superiority. Multiple related hypotheses and metrics are reported without a multiplicity-adjusted confirmatory analysis. H2's interval crossing 0.8 is particularly relevant when summarizing its nominal support.

**Grounding and memorization require cautious interpretation.** Gold-only citations need not cover every supporting paragraph or be read by the agent. Conversely, useful evidence outside the annotated gold set may be penalized. The closed-book association is consistent with parametric recall, but conditioning on answer correctness and grounding does not isolate a mechanism. The frozen distractor-style setting and a single 400-question sample also limit transfer to long-form research, live web search, or other model families.

**Artifact coverage and resource accounting.** The repository and supplied archives provide the real benchmark, compressed corpus and BM25 index, raw main and pilot runs, completed calibration batch, judge outputs, main human labels, and final analysis tables. Sample membership and score alignment have been verified. The author reports approximately 66 GPU-hours of total usage. Human annotation duration is not recorded, and the report makes no measured annotation-time claim.

# Conclusion

Across a controlled 14,400-trajectory study, final-answer correctness does not fully characterize a research agent. Between 12.7% and 32.4% of judged-correct ReAct answers fail the citation-grounding proxy. Human and ordinary accuracy rankings agree, but cost-constrained rankings differ. The LLM holistic judge has the strongest observed association with the human process reference, while positional inconsistency and missing outputs demonstrate that the judge also requires evaluation. Thinking improves average success for the larger policies without improving success on all three seeds. The practical recommendation is to report outcome correctness, evidence use, resource cost, and repeated-run consistency as distinct quantities, with explicit definitions and uncertainty, rather than compressing agent quality into a single answer score.

\clearpage

# References

::: {#refs}
:::

\clearpage
\appendix

# Hypothesis outcomes and artifact provenance

| Hypothesis | Recorded rule | Outcome |
| --- | --- | --- |
| H1a | Ungrounded among correct $\ge 10\%$ in every ReAct setting | Met: 6/6 settings |
| H1a-mechanism | Closed-book accuracy gap $>0$ with CI excluding zero | Met as an association, not causal proof |
| H1b | Mean disagreement decreases 1.7B $>$ 4B $>$ 8B | Met descriptively |
| H2 | Human vs. budget-accuracy $\tau<0.8$ | Met by point estimate; CI crosses 0.8 |
| H3a | Specified rule-based correlation $\ge$ LLM holistic | Not met |
| H3b | Any specified judge-bias criterion is triggered | Met through position inconsistency |
| H4 | $\mathrm{pass}^{3}/\mathrm{pass}^{1}<0.7$ in every ReAct setting | Not met; only 1.7B T crosses threshold |

*Table A1. “Supported” means the recorded decision rule is met; it is not a blanket statistical-significance or causal claim. Rules and dates are preserved in the study record, including post-analysis corrections.*

The analysis uses the repository version following merge `e738800`, including the RQ3 question-bootstrap correction introduced in `65ab2d9`. Main and pilot question-ID fingerprints are `2939bc3d80b8980e` and `dc5906e0740e8780`. Every main shard repeats the main fingerprint and reports 400 completed questions. Both fingerprints were independently recalculated from the supplied trajectory IDs. Archive names, SHA-256 checksums, coverage checks, and annotation/judge counts are recorded in `evidence_audit.json` alongside this report.

# Supplementary data, calibration, environment, and resource record

The benchmark includes `questions_all.jsonl`, `questions_eval.jsonl`, `questions_pilot.jsonl`, and `manifest.json`. `corpus.zip` contains `corpus.jsonl` (66,581 records); `bm25.zip` contains `bm25.pkl`. ZIP integrity checks pass. The 400 evaluation questions and 50 pilot questions are disjoint, every gold-document ID resolves to the corpus, and both fingerprints match the recorded values. The available question records also confirm that 63 conflicting questions are excluded from both samples.

The completed calibration batch includes the anonymous items, key, spreadsheet, HTML view, batch metadata, and imported labels. All 20 trajectories come from the pilot question set, contain the required step labels and valid holistic scores, and are separate from the 150 main human-rated trajectories. Calibration data are used to document rubric development, not to enlarge the main analysis sample.

Total GPU usage was approximately **66 GPU-hours**, supplied by the author as an aggregate estimate. The earlier approximately 78 GPU-hour value was a throughput-based policy-grid projection, not final usage. No per-stage runtime or human annotation-duration claim is inferred from these totals. No additional experimental inputs are required for the report's current scope.

\clearpage

## Recorded Kaggle environment

The supplied `versions.txt` and `gpu.txt` record the following Kaggle environment snapshot. The accompanying notebook is `project.ipynb`.

| Component | Recorded value |
| --- | --- |
| GPU hardware | 2 × NVIDIA Tesla T4; 15,360 MiB per GPU |
| Operating system | Linux-6.18.55+-x86_64-with-glibc2.39 |
| Python | 3.13.16 |
| vLLM | 0.34.0 |
| PyTorch | 2.14.0 |
| Transformers | 5.20.2 |
| Hugging Face Hub | 2.4.0 |
| NumPy | 2.1.3 |
| SciPy | 1.16.3 |
| pandas | 2.3.3 |
| PyArrow | 23.0.1 |
| NVIDIA driver | 580.178.04 |
| Driver-reported CUDA compatibility | 13.0 |

*Table B1. Software versions and GPU/driver details from the supplied Kaggle records.*

The CUDA 13.0 field is the compatibility level reported by `nvidia-smi` for NVIDIA driver 580.178.04. It is not a separately verified PyTorch CUDA build version or installed CUDA toolkit version. These observed package versions complement the dependency requirements in `pyproject.toml`.
