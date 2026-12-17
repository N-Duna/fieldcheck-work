"""Run explicitly: the authored proposal intentionally fails the fractional case."""

import pytest
from proposal_example import mean_seconds


def test_fractional_mean():
    assert mean_seconds([1, 2]) == pytest.approx(1.5)


def test_empty_input():
    with pytest.raises(ValueError, match="No job times"):
        mean_seconds([])
