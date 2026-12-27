"""Dynamic submission validation; no assumptions about test size or IDs."""
from __future__ import annotations

import numpy as np
import pandas as pd


def make_submission(sample: pd.DataFrame, test: pd.DataFrame, risk, *,
                    id_column="USUBJID", prediction_column="prediction") -> pd.DataFrame:
    if id_column not in sample or id_column not in test:
        raise ValueError(f"Both sample and test must contain {id_column}")
    values = np.asarray(risk, dtype=float)
    if len(values) != len(test):
        raise ValueError("Prediction count must equal test row count")
    if not np.isfinite(values).all():
        raise ValueError("Predictions must all be finite")
    if test[id_column].duplicated().any():
        raise ValueError("Test IDs must be unique")
    if sample[id_column].duplicated().any():
        raise ValueError("Sample submission IDs must be unique")
    expected = test[id_column].tolist()
    if sample[id_column].tolist() != expected:
        raise ValueError("Sample submission IDs/order do not match test IDs/order")
    return pd.DataFrame({id_column: expected, prediction_column: values})


def validate_submission(submission: pd.DataFrame, sample: pd.DataFrame, *,
                        id_column="USUBJID", prediction_column="prediction") -> list[str]:
    errors = []
    required = [id_column, prediction_column]
    if list(submission.columns) != required:
        errors.append(f"Expected columns in exact order: {required}")
        return errors
    if submission[id_column].duplicated().any():
        errors.append("Duplicate submission IDs")
    if submission[id_column].tolist() != sample[id_column].tolist():
        errors.append("Submission IDs/order differ from sample")
    values = pd.to_numeric(submission[prediction_column], errors="coerce").to_numpy()
    if not np.isfinite(values).all():
        errors.append("Predictions contain non-finite or non-numeric values")
    return errors
