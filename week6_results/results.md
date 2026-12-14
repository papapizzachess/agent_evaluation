# Week 6: 4B MVP results (preliminary)

The supplied `results_mvp_table_week6.zip` contains the first empirical RQ1 and RQ4 tables for Qwen3-4B ReAct with thinking off and on. The upstream report was generated on **2026-11-14 at 01:50 UTC**. Its empirical tables and figures are preserved in [results/](results/), including the [score table](results/scores.csv), [generated report](results/report.md), CSV summaries, and figures. Empty sections outside the current study scope have been removed from the report.

## Coverage and provenance

- 2,400 unique trajectory keys: two configurations × 400 questions × seeds 0, 1, 2, with every question represented in each seed and configuration.
- **Correctness is exact match (EM)**: all 2,400 judge verdicts are absent, and every `correct` value equals EM. The generated report's `auto=2400` means automatic fallback to EM, not completed LLM judging.
- “Good process” is the deterministic `grounded` proxy: at least one citation, all cited documents gold, and at least one gold document cited. It does not establish that the agent read the cited documents or reasoned correctly. Human process ratings are not included.
- The attachment includes no raw trajectories, manifest, run metadata, code SHA, model/backend versions, or analysis invocation. Scoring from raw runs and matching the sample fingerprint cannot be independently verified from this bundle. It does not establish completion of the other models or baselines.
- Source archive SHA-256: `d9e7355a6c36c6bd8d1f82912f3cb27476ba2be352ea84f1b94bedf4d5bfe89e`.

## RQ1: outcome/process disagreement

Percentages below use EM correctness and the deterministic grounding proxy. RA = right answer, WA = wrong answer, GP = good process proxy, BP = bad process proxy.

| 4B ReAct setting | Trajectories | EM accuracy | Grounded | RA-GP | RA-BP | WA-GP | WA-BP | RA-BP among correct (95% CI) | WA-GP among wrong |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| No thinking | 1,200 | 34.42% | 73.08% | 341 | 72 | 536 | 251 | 17.43% [11.04%, 23.72%] | 68.11% |
| Thinking | 1,200 | 39.17% | 74.92% | 396 | 74 | 503 | 227 | 15.74% [11.11%, 20.62%] | 68.90% |

Source: [rq1_cells.csv](results/rq1_cells.csv). The supplied confidence intervals are question-cluster bootstrap intervals; the bootstrap count is not recorded in the bundle. Repository default is 1,000 resamples.

**H1a meets its ≥10% point-estimate threshold in both observed 4B settings.** This is a provisional, EM-based subset result, not confirmation across all six planned ReAct configurations. RA-BP shows that exact-match success can occur without satisfying the citation proxy. WA-GP shows that satisfying the citation proxy does not ensure exact-match success; an EM mismatch is not necessarily a semantically wrong answer.

![RQ1 outcome/process cells](results/rq1_cells.png)

## RQ4: reliability across three seeds

Here **pass^k means all k trials succeed**, not at least one succeeds. With three seeds, pass^3 is the fraction of questions correct in all three runs.

| 4B ReAct setting | pass^1 (95% CI) | pass^2 | pass^3 (95% CI) | pass^3 / pass^1 | Questions with mixed seed outcomes |
|---|---:|---:|---:|---:|---:|
| No thinking | 34.42% [30.16%, 39.17%] | 32.33% | 31.75% [27.50%, 36.50%] | 0.923 | 25/400 (6.25%) |
| Thinking | 39.17% [35.08%, 43.33%] | 32.50% | 29.50% [25.25%, 34.25%] | 0.753 | 80/400 (20.00%) |

Source: [rq4_passk.csv](results/rq4_passk.csv). Thinking has higher single-run EM accuracy but lower observed all-three-run success. These are descriptive comparisons; the displayed intervals do not test the difference between settings.

**H4 is not supported in this subset:** neither ratio is below the pre-registered 0.7 threshold. Keep the original hypothesis unchanged.

![RQ4 all-trials-success reliability](results/rq4_passk.png)

The [divergence table](results/rq4_divergence.csv) contains one row per failed seed on a question with mixed outcomes, not one row per question:

| Setting | Answer from same evidence | Early finish | Parse failure | Query choice | Total failed seeds on mixed questions |
|---|---:|---:|---:|---:|---:|
| No thinking | 16 | 8 | 12 | 7 | 43 |
| Thinking | 54 | 18 | 42 | 10 | 124 |

These are heuristic categories. In particular, `parse_failure` can indicate more intermediate parse failures than the successful reference seed; it is not restricted to termination by parse failure. `answer_from_same_evidence` is a fallback category based on evidence recall, not a verified identical-document comparison.

## Additional observations and remaining work

- Thinking improves EM by **4.75 percentage points** (470/1,200 versus 413/1,200). The supplied paired McNemar test has 139 thinking-only successes and 82 no-thinking-only successes, p = 0.000152999. This test treats the 1,200 question-seed pairs as observations; the three seeds share questions, so this is not a question-cluster-adjusted significance claim.
- Mean total tokens are 4,884.28 with thinking and 3,630.37 without. At the supplied median budget of 3,828 tokens, accuracy-at-budget is 16.75% and 23.08%, respectively. These cost observations cover only this two-config subset.
- Terminal outcomes: no-thinking has 1,182 `finish` and 18 `parse_failure`; thinking has 1,189 `finish` and 11 `parse_failure`. A `finish` is not evidence of answer correctness.
- No closed-book mechanism test, human ranking/validity, or judge-bias assessment can be inferred from this bundle. Empty tables and NaNs are missing analyses, not negative findings.
- After rubric calibration and freezing, run correctness and step judges, regenerate scores and analyses, and extend coverage to the remaining configurations and baselines. Preserve these EM-based MVP outputs as the week-6 snapshot.

## Validation

Checked the 2,400 unique keys, identical question coverage across configurations and seeds, EM fallback, cell counts, and pass^k summaries against the supplied scores. Recomputed RQ1/RQ4 point estimates and divergence classifications with the repository analysis code; bootstrap intervals remain the original supplied values. Raw policy runs were not rerun.
