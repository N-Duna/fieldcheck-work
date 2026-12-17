"""Intentionally weak check; run explicitly, outside the normal demo suite."""

from coverage_example import minutes


def test_only_the_type():
    """Execute the function without checking its numerical requirement."""
    assert isinstance(minutes(90), float)
