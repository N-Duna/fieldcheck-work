"""Authored faulty proposal for review practice, not a live assistant transcript."""


def mean_seconds(seconds):
    """Deliberately truncate fractional means so reviewers have a counterexample."""
    if not seconds:
        raise ValueError("No job times")
    return int(sum(seconds) / len(seconds))
