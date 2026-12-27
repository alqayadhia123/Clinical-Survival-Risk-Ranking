import numpy as np
import pandas as pd

from survival_ranking.evaluation import evaluate_cox_cv


def test_repeated_cv_returns_finite_oof_predictions():
    rng = np.random.default_rng(13)
    x = pd.DataFrame({"x": rng.normal(size=60), "z": rng.normal(size=60)})
    event = np.tile([0, 1], 30)
    duration = rng.uniform(100, 800, size=60)
    result = evaluate_cox_cv(
        x, duration, event, n_splits=3, n_repeats=2, seed=3
    )
    assert len(result["fold_metrics"]) == 6
    assert result["oof_predictions"]["prediction"].notna().all()
