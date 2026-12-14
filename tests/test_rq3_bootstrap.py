import numpy as np
import pandas as pd
import pytest

from agent_eval.analysis import rq3_validity


def _inputs(copies=1):
    # Two configurations per question, with different score pairs within clusters.
    metric = [0.1, 0.3, 0.2, 0.4, 0.5, 0.2, 0.7, 0.8, 0.6, 0.9, 0.8, 0.4]
    human_scores = [1, 2, 2, 1, 4, 3, 3, 5, 4, 3, 5, 2]
    scores, human = [], []
    for copy in range(copies):
        for i, (value, rating) in enumerate(zip(metric, human_scores)):
            key = f"trajectory-{copy}-{i}"
            scores.append({
                "key": key, "question_id": f"q{i // 2}", "perturb_p": 0,
                "gold_evidence_recall": value, "llm_judge_tokens": np.nan,
            })
            human.append({
                "key": key, "batch": "main", "holistic": rating,
                "step_labels": [1], "error_category": "none",
            })
    return pd.DataFrame(scores), pd.DataFrame(human)


def test_rq3_duplicate_rows_do_not_create_independent_questions():
    scores, human = _inputs()
    repeated_scores, repeated_human = _inputs(copies=4)
    result, _ = rq3_validity(scores, human, n_boot=300)
    repeated, _ = rq3_validity(repeated_scores, repeated_human, n_boot=300)
    # Copying every observation within its question adds no independent evidence.
    # A row bootstrap changes (and typically narrows) these intervals instead.
    for col in ["spearman_rho_vs_human", "ci_lo", "ci_hi"]:
        assert repeated.iloc[0][col] == pytest.approx(result.iloc[0][col])
    assert result.iloc[0]["n"] == 12
    assert repeated.iloc[0]["n"] == 48
    assert result.iloc[0]["n_questions"] == repeated.iloc[0]["n_questions"] == 6
    assert result.iloc[0]["ci_lo"] < result.iloc[0]["ci_hi"]


def test_rq3_missing_metric_scores_are_excluded_without_imputation():
    scores, human = _inputs()
    # Exclude both records for one question, plus one record for another.
    scores.loc[[0, 1, 2], "gold_evidence_recall"] = np.nan
    result, _ = rq3_validity(scores, human, n_boot=100)
    complete = scores.dropna(subset=["gold_evidence_recall"])
    expected, _ = rq3_validity(complete, human, n_boot=100)
    pd.testing.assert_frame_equal(result, expected)
    assert result.iloc[0]["n"] == 9
    assert result.iloc[0]["n_questions"] == 5
