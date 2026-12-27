"""Repeated stratified CV for registry-only model development."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.model_selection import RepeatedStratifiedKFold

from .metrics import harrell_c_index
from .modeling import CoxPHRidge


def evaluate_cox_cv(
    X: pd.DataFrame,
    duration,
    event,
    *,
    penalty: float = 1.0,
    n_splits: int = 5,
    n_repeats: int = 2,
    seed: int = 42,
) -> dict[str, pd.DataFrame]:
    """Return fold metrics and repeated OOF risk predictions.

    All preprocessing and model fitting occur within each training fold. This
    routine estimates performance only for the population represented in the
    labeled training data; it cannot estimate an unseen study domain's score.
    """
    t = np.asarray(duration, dtype=float)
    e = np.asarray(event, dtype=int)
    if len(X) != len(t) or len(t) != len(e):
        raise ValueError("X, duration and event lengths differ")
    if not np.isin(e, [0, 1]).all():
        raise ValueError("event must be binary")
    if np.bincount(e, minlength=2).min() < n_splits:
        raise ValueError("Each event class must have at least n_splits observations")

    splitter = RepeatedStratifiedKFold(
        n_splits=n_splits, n_repeats=n_repeats, random_state=seed
    )
    prediction_sum = np.zeros(len(X), dtype=float)
    prediction_count = np.zeros(len(X), dtype=int)
    records = []
    for fold, (train_idx, valid_idx) in enumerate(splitter.split(X, e)):
        model = CoxPHRidge(penalty=penalty).fit(
            X.iloc[train_idx], t[train_idx], e[train_idx]
        )
        risk = model.predict_risk(X.iloc[valid_idx])
        prediction_sum[valid_idx] += risk
        prediction_count[valid_idx] += 1
        records.append({
            "fold": fold,
            "n_train": len(train_idx),
            "n_valid": len(valid_idx),
            "events_valid": int(e[valid_idx].sum()),
            "c_index": harrell_c_index(t[valid_idx], e[valid_idx], risk),
            "converged": bool(model.optimization_.success),
            "iterations": int(model.optimization_.nit),
        })
    oof = np.divide(
        prediction_sum, prediction_count,
        out=np.full_like(prediction_sum, np.nan),
        where=prediction_count > 0,
    )
    return {
        "fold_metrics": pd.DataFrame.from_records(records),
        "oof_predictions": pd.DataFrame({"prediction": oof}),
    }
