"""Descriptive train/test domain and missingness summaries."""
from __future__ import annotations

import pandas as pd


def domain_profile(train: pd.DataFrame, test: pd.DataFrame, *, study_column="STUDYTYPE") -> dict:
    result = {}
    for name, frame in (("train", train), ("test", test)):
        if study_column not in frame:
            result[name] = {"error": f"missing {study_column}"}
            continue
        result[name] = {
            "rows": int(len(frame)),
            "study_counts": {str(k): int(v) for k, v in frame[study_column].value_counts(dropna=False).items()},
            "all_zero_columns": [
                c for c in frame.select_dtypes(include="number")
                if frame[c].notna().all() and frame[c].eq(0).all()
            ],
        }
    return result
