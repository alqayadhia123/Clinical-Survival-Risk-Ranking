import pytest

from survival_ranking.metrics import harrell_c_index


def test_c_index_direction():
    # Patient A progresses earlier and must receive higher risk.
    assert harrell_c_index([10, 20, 30], [1, 1, 0], [3, 2, 1]) == pytest.approx(1.0)


def test_censored_earlier_pair_is_not_comparable():
    assert harrell_c_index([10, 20], [0, 1], [2, 1]) != 1.0
