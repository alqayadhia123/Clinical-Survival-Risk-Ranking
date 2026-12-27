"""Concordance metrics with explicit event/censoring conventions."""
from __future__ import annotations

import numpy as np


def harrell_c_index(duration, event, risk) -> float:
    """Harrell C where larger risk means earlier event.

    A pair is comparable if the shorter observed time belongs to an event.
    Ties in time are not comparable; tied risks receive half credit.
    """
    t = np.asarray(duration, dtype=float)
    e = np.asarray(event, dtype=bool)
    r = np.asarray(risk, dtype=float)
    if not (len(t) == len(e) == len(r)):
        raise ValueError("duration, event and risk must have equal lengths")
    if np.isnan(t).any() or np.isnan(r).any():
        raise ValueError("duration and risk must not contain NaN")
    concordant = 0.0
    comparable = 0
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            if t[i] == t[j]:
                continue
            early, late = (i, j) if t[i] < t[j] else (j, i)
            if not e[early]:
                continue
            comparable += 1
            if r[early] > r[late]:
                concordant += 1
            elif r[early] == r[late]:
                concordant += 0.5
    if comparable == 0:
        return float("nan")
    return concordant / comparable


def domain_stratified_c_index(labels, predictions, *, study_column="STUDYTYPE",
                              duration_column="PROGRESSDAY", event_column="PROGRESS",
                              id_column="USUBJID", prediction_column="prediction") -> dict:
    merged = labels[[id_column, study_column, duration_column, event_column]].merge(
        predictions[[id_column, prediction_column]], on=id_column, validate="one_to_one"
    )
    scores = {}
    for study, group in merged.groupby(study_column, dropna=False):
        scores[str(study)] = harrell_c_index(
            group[duration_column], group[event_column], group[prediction_column]
        )
    valid = [v for v in scores.values() if np.isfinite(v)]
    scores["macro"] = float(np.mean(valid)) if valid else float("nan")
    return scores
