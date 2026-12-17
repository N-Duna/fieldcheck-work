"""Repeatability, invariants and a sorting counterexample."""

from collections import Counter

import numpy as np
from runtime_report import mean_seconds


def test_repeatable_input():
    first = np.random.default_rng(1234)
    again = np.random.default_rng(1234)
    np.testing.assert_array_equal(first.integers(0, 100, 5), again.integers(0, 100, 5))


def test_mean_is_between_extremes():
    rng = np.random.default_rng(1234)
    seconds = rng.integers(0, 100, 5).tolist()
    result = mean_seconds(seconds)
    assert min(seconds) <= result <= max(seconds)


def test_sort_preserves_values():
    values = [1, 2, 1]
    result = sorted(values)
    for index in range(1, len(result)):
        assert result[index - 1] <= result[index]
    assert Counter(result) == Counter(values)


def test_order_alone_misses_changed_values():
    values = [1, 2, 1]
    wrong = [1, 2, 2]
    for index in range(1, len(wrong)):
        assert wrong[index - 1] <= wrong[index]
    assert Counter(wrong) != Counter(values)
