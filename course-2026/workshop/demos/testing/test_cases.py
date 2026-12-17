"""One test body, three independently specified cases."""

import pytest
from runtime_report import mean_seconds


@pytest.mark.parametrize(
    "seconds,expected", [([60, 90, 120], 90), ([0], 0), ([30, 90], 60)]
)
def test_known_means(seconds, expected):
    assert mean_seconds(seconds) == pytest.approx(expected)
