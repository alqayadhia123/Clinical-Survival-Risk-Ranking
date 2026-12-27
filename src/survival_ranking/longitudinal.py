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
    value_columns: list[str] | None = None,
) -> pd.DataFrame:
    """Aggregate explicitly approved measures observed on/before landmark.

    No measurement columns are inferred automatically. This prevents numeric
    identifiers, endpoint proxies, treatment end dates, or undocumented fields
    from silently entering the feature matrix.
    """
    required = {id_column, day_column}
    missing = required - set(table.columns)
    if missing:
        raise ValueError(f"{table_name}: missing columns {sorted(missing)}")
    value_columns = value_columns or []
    unknown = set(value_columns) - set(table.columns)
    if unknown:
        raise ValueError(f"{table_name}: unknown value columns {sorted(unknown)}")
    if id_column in value_columns or day_column in value_columns:
        raise ValueError("ID and day columns cannot be measurement columns")

    eligible = table.loc[
        table[day_column].notna() & table[day_column].le(landmark_day),
        [id_column, day_column, *value_columns],
    ].copy()
    if not value_columns:
        out = eligible.groupby(id_column, sort=False).size().to_frame(
            f"{table_name}_eligible_rows"
        )
    else:
        grouped = eligible.groupby(id_column, sort=False)[value_columns]
        out = grouped.agg(["count", "median", "min", "max", "std"])
        out.columns = [f"{table_name}_{col}_{stat}" for col, stat in out.columns]
        out[f"{table_name}_eligible_rows"] = grouped.size()
    out[f"{table_name}_distinct_days"] = eligible.groupby(id_column)[day_column].nunique()
    return out
