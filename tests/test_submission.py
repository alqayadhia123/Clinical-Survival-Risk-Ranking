import numpy as np
import pandas as pd
import pytest

from survival_ranking.submission import make_submission, validate_submission


def test_dynamic_submission():
    test = pd.DataFrame({"USUBJID": ["p2", "p9", "p4"]})
    sample = test.copy()
    sub = make_submission(sample, test, [0.1, 0.8, 0.4])
    assert sub["USUBJID"].tolist() == ["p2", "p9", "p4"]
    assert validate_submission(sub, sample) == []


def test_nonfinite_prediction_rejected():
    test = pd.DataFrame({"USUBJID": ["p1"]})
    with pytest.raises(ValueError):
        make_submission(test, test, [np.nan])
