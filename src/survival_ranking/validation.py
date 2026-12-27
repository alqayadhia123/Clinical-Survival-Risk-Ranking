"""Schema and identity checks that fail closed."""
from __future__ import annotations

import pandas as pd


def validate_core(
    frame: pd.DataFrame,
    *,
    id_column: str = "USUBJID",
    event_column: str | None = None,
    duration_column: str | None = None,
) -> list[str]:
    errors: list[str] = []
    if id_column not in frame:
        return [f"Missing required ID column: {id_column}"]
    if frame[id_column].isna().any():
        errors.append(f"{id_column} contains missing values")
    if frame[id_column].duplicated().any():
        errors.append(f"{id_column} contains duplicate values")
    if event_column:
        if event_column not in frame:
            errors.append(f"Missing event column: {event_column}")
        elif not frame[event_column].dropna().isin([0, 1]).all():
            errors.append(f"{event_column} must contain only 0/1 values")
        elif frame[event_column].isna().any():
            errors.append(f"{event_column} contains missing values")
    if duration_column:
        if duration_column not in frame:
            errors.append(f"Missing duration column: {duration_column}")
        elif frame[duration_column].isna().any() or (frame[duration_column] <= 0).any():
            errors.append(f"{duration_column} must be non-missing and positive")
    return errors


def validate_no_id_overlap(train: pd.DataFrame, test: pd.DataFrame, id_column: str = "USUBJID") -> list[str]:
    if id_column not in train or id_column not in test:
        return [f"Both train and test must contain {id_column}"]
    overlap = set(train[id_column].dropna()) & set(test[id_column].dropna())
    return [f"Train/test ID overlap: {len(overlap)}"] if overlap else []
