"""Patient-level summaries restricted to a documented landmark window."""
from __future__ import annotations

import pandas as pd


def aggregate_longitudinal(
    table: pd.DataFrame,
    *,
    id_column: str,
    day_column: str,
    landmark_day: int,
    table_name: str,
) -> pd.DataFrame:
    """Aggregate numeric measurements on/before landmark; ignore later records.

    This generic helper does not establish that a particular column is clinically
    eligible. Callers must explicitly select eligible measurement columns and exclude
    post-baseline treatment/outcome leakage before using the result.
    """
    required = {id_column, day_column}
    missing = required - set(table.columns)
    if missing:
        raise ValueError(f"{table_name}: missing columns {sorted(missing)}")
    eligible = table.loc[table[day_column].notna() & table[day_column].le(landmark_day)].copy()
    value_cols = [
        c for c in eligible.select_dtypes(include="number").columns
        if c not in {day_column}
    ]
    if not value_cols:
        return eligible[[id_column]].drop_duplicates().set_index(id_column).iloc[0:0]
    grouped = eligible.groupby(id_column, sort=False)[value_cols]
    out = grouped.agg(["count", "median", "min", "max", "std"])
    out.columns = [f"{table_name}_{col}_{stat}" for col, stat in out.columns]
    out[f"{table_name}_eligible_rows"] = grouped.size()
    out[f"{table_name}_distinct_days"] = eligible.groupby(id_column)[day_column].nunique()
    return out
