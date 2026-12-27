"""Leakage-conscious baseline feature assembly."""
from __future__ import annotations

import pandas as pd

from .longitudinal import aggregate_longitudinal


def build_feature_matrix(
    core: pd.DataFrame,
    auxiliary: dict[str, pd.DataFrame],
    *,
    id_column: str = "USUBJID",
    landmark_day: int = 99,
    day_columns: dict[str, str] | None = None,
    excluded_columns: tuple[str, ...] = ("PROGRESS", "PROGRESSDAY"),
) -> pd.DataFrame:
    if id_column not in core:
        raise ValueError(f"Missing ID column {id_column}")
    day_columns = day_columns or {}
    base = core.drop(columns=[c for c in excluded_columns if c in core], errors="ignore").copy()
    base = base.set_index(id_column)
    for name, table in auxiliary.items():
        if name not in day_columns:
            raise ValueError(f"No day-column configuration supplied for {name}")
        block = aggregate_longitudinal(
            table, id_column=id_column, day_column=day_columns[name],
            landmark_day=landmark_day, table_name=name
        )
        base = base.join(block, how="left", validate="one_to_one")
    return base
