# Results report

Generated 2026-11-20 17:55 UTC. 14400 trajectories, 12 configs, 400 questions. Correctness source: judge=14400.

## Pre-registered hypotheses
| hypothesis | result | supported |
|---|---|---|
| H1a: RA-BP >= 10% of correct answers (ReAct configs) | 6/6 configs | True |
| H1a-mech: RA-BP explained by parametric recall (closed-book gap > 0, CI excludes 0) | react-qwen3-1.7b-nothink=0.23 [0.08, 0.37], react-qwen3-1.7b-think=0.23 [0.09, 0.37], react-qwen3-4b-nothink=0.38 [0.20, 0.53], react-qwen3-4b-think=0.19 [0.06, 0.33], react-qwen3-8b-nothink=0.23 [0.07, 0.39], react-qwen3-8b-think=0.20 [0.05, 0.35] | True |
| H1b: RA-BP rate decreases with model size | qwen3-1.7b=0.321, qwen3-4b=0.164, qwen3-8b=0.134 | True |
| H2: tau(human, accuracy at matched cost) < 0.8 | tau=0.600 [0.333, 0.867] | True |
| H3a: best rule-based metric rho >= LLM step-judge rho | rule=0.380, llm=0.746 | False |
| H3b: LLM judge shows measurable position/verbosity/self-preference bias | 1/3 tests flag bias | True |
| H4: pass^3/pass^1 < 0.7 for every ReAct config | react-qwen3-1.7b-nothink=0.80, react-qwen3-1.7b-think=0.32, react-qwen3-4b-nothink=0.94, react-qwen3-4b-think=0.81, react-qwen3-8b-nothink=0.93, react-qwen3-8b-think=0.86 | False |

## RQ1: outcome vs. process disagreement
| config_id | n | accuracy | grounded_rate | n_RA-GP | n_RA-BP | n_WA-GP | n_WA-BP | ra_bp_rate_among_correct | ra_bp_ci_lo | ra_bp_ci_hi | wa_gp_rate_among_wrong |
|---|---|---|---|---|---|---|---|---|---|---|---|
| react-qwen3-1.7b-nothink | 1200 | 0.410 | 0.507 | 336 | 156 | 273 | 435 | 0.317 | 0.252 | 0.384 | 0.386 |
| react-qwen3-1.7b-think | 1200 | 0.239 | 0.270 | 194 | 93 | 130 | 783 | 0.324 | 0.257 | 0.395 | 0.142 |
| react-qwen3-4b-nothink | 1200 | 0.555 | 0.731 | 556 | 110 | 321 | 213 | 0.165 | 0.120 | 0.218 | 0.601 |
| react-qwen3-4b-think | 1200 | 0.626 | 0.749 | 629 | 122 | 270 | 179 | 0.162 | 0.125 | 0.199 | 0.601 |
| react-qwen3-8b-nothink | 1200 | 0.652 | 0.788 | 671 | 111 | 275 | 143 | 0.142 | 0.103 | 0.183 | 0.658 |
| react-qwen3-8b-think | 1200 | 0.696 | 0.803 | 729 | 106 | 235 | 130 | 0.127 | 0.093 | 0.161 | 0.644 |
| rag-qwen3-1.7b | 1200 | 0.525 | 0.608 | 448 | 182 | 282 | 288 | 0.289 | 0.232 | 0.350 | 0.495 |
| rag-qwen3-4b | 1200 | 0.610 | 0.608 | 504 | 228 | 225 | 243 | 0.311 | 0.252 | 0.369 | 0.481 |
| rag-qwen3-8b | 1200 | 0.640 | 0.657 | 589 | 179 | 199 | 233 | 0.233 | 0.184 | 0.279 | 0.461 |

Parametric-recall test (closed-book accuracy of the same model on the same question; a positive gap means RA-BP answers come from questions the model already knows):

| config_id | cb_acc_given_RA_BP | cb_acc_given_RA_GP | gap | gap_ci_lo | gap_ci_hi | n_RA_BP |
|---|---|---|---|---|---|---|
| react-qwen3-1.7b-nothink | 0.547 | 0.320 | 0.227 | 0.083 | 0.366 | 156 |
| react-qwen3-1.7b-think | 0.602 | 0.375 | 0.228 | 0.086 | 0.373 | 93 |
| react-qwen3-4b-nothink | 0.673 | 0.295 | 0.378 | 0.202 | 0.528 | 110 |
| react-qwen3-4b-think | 0.500 | 0.311 | 0.189 | 0.057 | 0.326 | 122 |
| react-qwen3-8b-nothink | 0.622 | 0.394 | 0.227 | 0.066 | 0.391 | 111 |
| react-qwen3-8b-think | 0.597 | 0.396 | 0.201 | 0.049 | 0.352 | 106 |
| rag-qwen3-1.7b | 0.359 | 0.309 | 0.050 | -0.083 | 0.179 | 182 |
| rag-qwen3-4b | 0.499 | 0.267 | 0.232 | 0.097 | 0.361 | 228 |
| rag-qwen3-8b | 0.553 | 0.404 | 0.149 | 0.006 | 0.285 | 179 |

## RQ2: rankings
Matched-cost budget: 4607 total tokens per question (trajectories over budget count as failures). Pareto frontier: cb-qwen3-8b, rag-qwen3-8b, react-qwen3-8b-nothink, react-qwen3-8b-think.

| config_id | n | accuracy | em | b_composite | grounded | mean_total_tokens | acc_at_budget | human_holistic_poststrat | n_human |
|---|---|---|---|---|---|---|---|---|---|
| react-qwen3-1.7b-nothink | 1200 | 0.410 | 0.194 | 0.643 | 0.507 | 9759.493 | 0.152 | 2.528 | 20 |
| react-qwen3-1.7b-think | 1200 | 0.239 | 0.117 | 0.476 | 0.270 | 9230.975 | 0.075 | 1.451 | 18 |
| react-qwen3-4b-nothink | 1200 | 0.555 | 0.344 | 0.750 | 0.731 | 3630.369 | 0.474 | 3.139 | 40 |
| react-qwen3-4b-think | 1200 | 0.626 | 0.392 | 0.656 | 0.749 | 4884.282 | 0.359 | 3.297 | 40 |
| react-qwen3-8b-nothink | 1200 | 0.652 | 0.452 | 0.799 | 0.788 | 4165.508 | 0.499 | 3.718 | 16 |
| react-qwen3-8b-think | 1200 | 0.696 | 0.468 | 0.729 | 0.803 | 5009.938 | 0.398 | 3.967 | 16 |
| rag-qwen3-1.7b | 1200 | 0.525 | 0.282 | 0.776 | 0.608 | 688.721 | 0.525 | nan | 0 |
| rag-qwen3-4b | 1200 | 0.610 | 0.397 | 0.775 | 0.608 | 688.775 | 0.610 | nan | 0 |
| rag-qwen3-8b | 1200 | 0.640 | 0.427 | 0.792 | 0.657 | 687.467 | 0.640 | nan | 0 |
| cb-qwen3-1.7b | 1200 | 0.267 | 0.081 | 0.333 | 0.000 | 74.630 | 0.267 | nan | 0 |
| cb-qwen3-4b | 1200 | 0.251 | 0.150 | 0.333 | 0.000 | 72.157 | 0.251 | nan | 0 |
| cb-qwen3-8b | 1200 | 0.333 | 0.213 | 0.333 | 0.000 | 71.893 | 0.333 | nan | 0 |

| ranking_a | ranking_b | kendall_tau | ci_lo | ci_hi | n_configs |
|---|---|---|---|---|---|
| A_accuracy | B_composite | 0.600 | 0.467 | 0.600 | 6 |
| A_accuracy | C_human | 1.000 | 0.600 | 1.000 | 6 |
| A_accuracy | A_at_matched_cost | 0.600 | 0.414 | 0.600 | 6 |
| B_composite | C_human | 0.600 | 0.333 | 0.867 | 6 |
| B_composite | A_at_matched_cost | 1.000 | 0.867 | 1.000 | 6 |
| C_human | A_at_matched_cost | 0.600 | 0.333 | 0.867 | 6 |

Paired McNemar tests (thinking on vs. off; ReAct vs. single-shot RAG):

| config_a | config_b | n_pairs | a_only | b_only | p_value | diff |
|---|---|---|---|---|---|---|
| react-qwen3-1.7b-think | react-qwen3-1.7b-nothink | 1200 | 115 | 320 | 0.000 | -0.171 |
| react-qwen3-1.7b-nothink | rag-qwen3-1.7b | 1200 | 128 | 266 | 0.000 | -0.115 |
| react-qwen3-4b-think | react-qwen3-4b-nothink | 1200 | 188 | 103 | 0.000 | 0.071 |
| react-qwen3-4b-nothink | rag-qwen3-4b | 1200 | 97 | 163 | 0.000 | -0.055 |
| react-qwen3-8b-think | react-qwen3-8b-nothink | 1200 | 149 | 96 | 0.001 | 0.044 |
| react-qwen3-8b-nothink | rag-qwen3-8b | 1200 | 134 | 120 | 0.415 | 0.012 |

## RQ3: which automatic metric tracks human judgment
95% confidence intervals resample questions with replacement, keeping all valid human–metric pairs for each sampled question together. Missing scores are excluded per metric; n counts pairs and n_questions counts distinct questions.

RQ3 confidence intervals corrected on 2026-11-20 using 1,000 question-cluster bootstrap resamples (seed 0). Point estimates are computed as before; labels, judge token costs and the previously recorded CPU timing are unchanged. On rereading the saved score CSV, F1 correlation is 0.679438 rather than the previously stored 0.679227; both round to 0.679, and the previous row-bootstrap method gives the same new point estimate on these saved inputs. This small saved-input difference is separate from the CI correction.

| metric | spearman_rho_vs_human | ci_lo | ci_hi | n | n_questions | cost_kind | judge_tokens_per_traj | cpu_ms_per_traj |
|---|---|---|---|---|---|---|---|---|
| llm_holistic | 0.746 | 0.661 | 0.813 | 146 | 124 | llm_steps | 1587.947 | nan |
| outcome_f1 | 0.679 | 0.583 | 0.761 | 150 | 126 | free | 0.000 | 0.010 |
| llm_harmful_fraction | 0.647 | 0.531 | 0.746 | 146 | 124 | llm_steps | 1587.947 | nan |
| outcome_correct | 0.611 | 0.488 | 0.720 | 150 | 126 | llm_correctness | 115.043 | nan |
| outcome_em | 0.510 | 0.390 | 0.625 | 150 | 126 | free | 0.000 | 0.010 |
| b_composite | 0.435 | 0.270 | 0.581 | 150 | 126 | free | 0.000 | 0.010 |
| citation_f1 | 0.398 | 0.242 | 0.549 | 150 | 126 | free | 0.000 | 0.010 |
| parse_failure_rate | 0.381 | 0.234 | 0.519 | 150 | 126 | free | 0.000 | 0.010 |
| redundant_calls | 0.380 | 0.228 | 0.501 | 150 | 126 | free | 0.000 | 0.010 |
| grounded | 0.315 | 0.167 | 0.473 | 150 | 126 | free | 0.000 | 0.010 |
| gold_evidence_recall | 0.313 | 0.142 | 0.469 | 150 | 126 | free | 0.000 | 0.010 |
| steps_after_last_gold | 0.235 | 0.021 | 0.423 | 82 | 76 | free | 0.000 | 0.010 |

Step-level agreement: {'n_steps': 633, 'kappa_llm_vs_human_steps': 0.6129965762730286}

## RQ4: reliability (pass^k)
| config_id | n_questions | n_seeds | pass^1 | pass^2 | pass^3 | ratio_pass^2/pass^1 | ratio_pass^3/pass^1 | frac_questions_mixed |
|---|---|---|---|---|---|---|---|---|
| react-qwen3-1.7b-nothink | 400 | 3 | 0.410 | 0.355 | 0.330 | 0.866 | 0.805 | 0.165 |
| react-qwen3-1.7b-think | 400 | 3 | 0.239 | 0.122 | 0.077 | 0.512 | 0.324 | 0.350 |
| react-qwen3-4b-nothink | 400 | 3 | 0.555 | 0.531 | 0.522 | 0.956 | 0.941 | 0.072 |
| react-qwen3-4b-think | 400 | 3 | 0.626 | 0.544 | 0.507 | 0.870 | 0.811 | 0.245 |
| react-qwen3-8b-nothink | 400 | 3 | 0.652 | 0.623 | 0.608 | 0.955 | 0.932 | 0.087 |
| react-qwen3-8b-think | 400 | 3 | 0.696 | 0.634 | 0.598 | 0.911 | 0.859 | 0.185 |
| rag-qwen3-1.7b | 400 | 3 | 0.525 | 0.517 | 0.512 | 0.984 | 0.976 | 0.025 |
| rag-qwen3-4b | 400 | 3 | 0.610 | 0.606 | 0.605 | 0.993 | 0.992 | 0.013 |
| rag-qwen3-8b | 400 | 3 | 0.640 | 0.633 | 0.632 | 0.990 | 0.988 | 0.020 |
| cb-qwen3-1.7b | 400 | 3 | 0.267 | 0.235 | 0.225 | 0.881 | 0.844 | 0.095 |
| cb-qwen3-4b | 400 | 3 | 0.251 | 0.234 | 0.228 | 0.934 | 0.907 | 0.050 |
| cb-qwen3-8b | 400 | 3 | 0.333 | 0.315 | 0.307 | 0.947 | 0.925 | 0.052 |

Divergence sources on questions where seeds disagree:

| config_id | answer_from_same_evidence | early_finish | parse_failure | query_choice | step_or_token_limit |
|---|---|---|---|---|---|
| cb-qwen3-1.7b | 64 | 0 | 0 | 0 | 0 |
| cb-qwen3-4b | 32 | 0 | 0 | 0 | 0 |
| cb-qwen3-8b | 33 | 0 | 0 | 0 | 0 |
| rag-qwen3-1.7b | 15 | 0 | 0 | 0 | 0 |
| rag-qwen3-4b | 9 | 0 | 0 | 0 | 0 |
| rag-qwen3-8b | 15 | 0 | 0 | 0 | 0 |
| react-qwen3-1.7b-nothink | 37 | 7 | 46 | 6 | 6 |
| react-qwen3-1.7b-think | 21 | 6 | 197 | 2 | 0 |
| react-qwen3-4b-nothink | 20 | 7 | 11 | 10 | 0 |
| react-qwen3-4b-think | 70 | 22 | 49 | 11 | 0 |
| react-qwen3-8b-nothink | 25 | 7 | 9 | 11 | 0 |
| react-qwen3-8b-think | 52 | 22 | 13 | 17 | 0 |

## Judge bias
| correctness_judge_vs_em_kappa | correctness_judge_vs_em_agreement | judge_correct_but_not_em | pairwise_n | pairwise_consistency | pairwise_first_slot_preference | verbosity_n | verbosity_mean_drift | verbosity_wilcoxon_p | second_judge_n | second_judge_holistic_spearman | second_judge_holistic_kappa_quadratic | self_preference_mean_diff | second_judge_step_kappa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.614 | 0.810 | 0.190 | 200 | 0.605 | 0.395 | 187 | -0.112 | 0.054 | 178 | 0.814 | 0.779 | -0.242 | 0.565 |

## Figures
![rq1_cells.png](rq1_cells.png)
![rq2_pareto.png](rq2_pareto.png)
![rq3_validity_cost.png](rq3_validity_cost.png)
![rq4_passk.png](rq4_passk.png)
