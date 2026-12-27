import pandas as pd

from survival_ranking.longitudinal import aggregate_longitudinal


def test_landmark_filters_future_rows_and_uses_whitelist():
    frame = pd.DataFrame({
        "USUBJID": ["a", "a", "a"],
        "VISITDAY": [10, 99, 100],
        "VALUE": [2.0, 4.0, 999.0],
        "NUMERIC_CODE": [7, 8, 9],
    })
    out = aggregate_longitudinal(
        frame, id_column="USUBJID", day_column="VISITDAY",
        landmark_day=99, table_name="VS", value_columns=["VALUE"]
    )
    assert out.loc["a", "VS_VALUE_median"] == 3.0
    assert out.loc["a", "VS_eligible_rows"] == 2
    assert "VS_NUMERIC_CODE_median" not in out.columns


def test_default_does_not_infer_numeric_features():
    frame = pd.DataFrame({"USUBJID": ["a"], "DAY": [5], "VALUE": [12]})
    out = aggregate_longitudinal(
        frame, id_column="USUBJID", day_column="DAY",
        landmark_day=99, table_name="T"
    )
    assert "T_VALUE_median" not in out.columns
