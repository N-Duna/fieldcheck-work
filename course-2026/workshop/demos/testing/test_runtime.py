"""The two requirements used in the red/green/refactor demonstration."""

import pytest
from runtime_report import mean_seconds


def test_mean_seconds():
    seconds = [60, 90, 120]
    actual = mean_seconds(seconds)
    assert actual == pytest.approx(90.0)


def test_empty_input():
    with pytest.raises(ValueError, match="No job times"):
        mean_seconds([])
