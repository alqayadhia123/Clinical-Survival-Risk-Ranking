import pandas as pd

from survival_ranking.validation import validate_core, validate_no_id_overlap


def test_valid_core():
    frame = pd.DataFrame({"USUBJID": ["a", "b"], "PROGRESS": [1, 0], "PROGRESSDAY": [120, 300]})
    assert validate_core(frame, event_column="PROGRESS", duration_column="PROGRESSDAY") == []


def test_duplicate_ids_and_invalid_event():
    frame = pd.DataFrame({"USUBJID": ["a", "a"], "PROGRESS": [2, 0], "PROGRESSDAY": [120, 300]})
    errors = validate_core(frame, event_column="PROGRESS", duration_column="PROGRESSDAY")
    assert any("duplicate" in e for e in errors)
    assert any("0/1" in e for e in errors)


def test_train_test_overlap():
    a = pd.DataFrame({"USUBJID": ["x"]})
    b = pd.DataFrame({"USUBJID": ["x"]})
    assert validate_no_id_overlap(a, b)
