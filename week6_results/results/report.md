# Results report

Generated 2026-11-14 01:50 UTC. 2400 trajectories, 2 configs, 400 questions. Correctness source: auto=2400.

## Pre-registered hypotheses
| hypothesis | result | supported |
|---|---|---|
| H1a: RA-BP >= 10% of correct answers (ReAct configs) | 2/2 configs | True |
| H4: pass^3/pass^1 < 0.7 for every ReAct config | react-qwen3-4b-nothink=0.92, react-qwen3-4b-think=0.75 | False |

## RQ1: outcome vs. process disagreement
| config_id | n | accuracy | grounded_rate | n_RA-GP | n_RA-BP | n_WA-GP | n_WA-BP | ra_bp_rate_among_correct | ra_bp_ci_lo | ra_bp_ci_hi | wa_gp_rate_among_wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|
| react-qwen3-4b-nothink | 1200 | 0.344 | 0.731 | 341 | 72 | 536 | 251 | 0.174 | 0.110 | 0.237 | 0.681 |
| react-qwen3-4b-think | 1200 | 0.392 | 0.749 | 396 | 74 | 503 | 227 | 0.157 | 0.111 | 0.206 | 0.689 |

Parametric-recall test (closed-book accuracy of the same model on the same question; a positive gap means RA-BP answers come from questions the model already knows):

_no data_

## RQ2: rankings
Matched-cost budget: 3828 total tokens per question (trajectories over budget count as failures). Pareto frontier: react-qwen3-4b-nothink, react-qwen3-4b-think.

| config_id | n | accuracy | em | b_composite | grounded | mean_total_tokens | acc_at_budget | human_holistic_poststrat | n_human |
|---|---|---|---|---|---|---|---|---|---|
| react-qwen3-4b-nothink | 1200 | 0.344 | 0.344 | 0.750 | 0.731 | 3630.369 | 0.231 | nan | 0 |
| react-qwen3-4b-think | 1200 | 0.392 | 0.392 | 0.656 | 0.749 | 4884.282 | 0.168 | nan | 0 |

| ranking_a | ranking_b | kendall_tau | ci_lo | ci_hi | n_configs |
|---|---|---|---|---|---|
| A_accuracy | B_composite | nan | nan | nan | 2 |
| A_accuracy | C_human | nan | nan | nan | 0 |
| A_accuracy | A_at_matched_cost | nan | nan | nan | 2 |
| B_composite | C_human | nan | nan | nan | 0 |
| B_composite | A_at_matched_cost | nan | nan | nan | 2 |
| C_human | A_at_matched_cost | nan | nan | nan | 0 |

Paired McNemar tests (thinking on vs. off; ReAct vs. single-shot RAG):

| config_a | config_b | n_pairs | a_only | b_only | p_value | diff |
|---|---|---|---|---|---|---|
| react-qwen3-4b-think | react-qwen3-4b-nothink | 1200 | 139 | 82 | 0.000 | 0.047 |

## RQ3: which automatic metric tracks human judgment
_no data_

Step-level agreement: n/a

## RQ4: reliability (pass^k)
| config_id | n_questions | n_seeds | pass^1 | pass^2 | pass^3 | ratio_pass^2/pass^1 | ratio_pass^3/pass^1 | frac_questions_mixed |
|---|---|---|---|---|---|---|---|---|
| react-qwen3-4b-nothink | 400 | 3 | 0.344 | 0.323 | 0.318 | 0.939 | 0.923 | 0.062 |
| react-qwen3-4b-think | 400 | 3 | 0.392 | 0.325 | 0.295 | 0.830 | 0.753 | 0.200 |

Divergence sources on questions where seeds disagree:

| config_id | answer_from_same_evidence | early_finish | parse_failure | query_choice |
|---|---|---|---|---|
| react-qwen3-4b-nothink | 16 | 8 | 12 | 7 |
| react-qwen3-4b-think | 54 | 18 | 42 | 10 |

## Judge bias
_no judge outputs_

## Figures
![rq1_cells.png](rq1_cells.png)
![rq2_pareto.png](rq2_pareto.png)
![rq4_passk.png](rq4_passk.png)
