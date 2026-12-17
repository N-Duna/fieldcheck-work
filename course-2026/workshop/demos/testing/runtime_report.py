"""Small independent runtime report used to demonstrate tests and documentation."""

import json
import math
from pathlib import Path


def mean_seconds(seconds):
    """Return the arithmetic mean
    of validated job durations.

    Parameters
    ----------
    seconds : list of float
        Job durations in seconds,
        already checked by the caller.

    Returns
    -------
    float
        Mean seconds; input list unchanged.

    Raises
    ------
    ValueError
        If the list is empty.

    Examples
    --------
    >>> mean_seconds([60, 90, 120])
    90.0
    """
    if not seconds:
        raise ValueError("No job times")
    return sum(seconds) / len(seconds)


def mean_minutes(seconds):
    """Express the mean duration in minutes."""
    return mean_seconds(seconds) / 60


def read_seconds(path):
    """Read one finite, nonnegative duration per nonblank line."""
    seconds = [
        float(line) for line in Path(path).read_text().splitlines() if line.strip()
    ]
    if any(not math.isfinite(value) or value < 0 for value in seconds):
        raise ValueError("Job times must be finite and nonnegative")
    return seconds


def write_report(seconds, output):
    """Write the count and mean to JSON; reject an empty list before writing."""
    report = {"jobs": len(seconds), "mean_seconds": mean_seconds(seconds)}
    Path(output).write_text(json.dumps(report, allow_nan=False) + "\n")


def report_from_file(source, output):
    """Return 0 on success or 2 on I/O/value errors; reject bad input before writing."""
    try:
        seconds = read_seconds(source)
        write_report(seconds, output)
    except (OSError, ValueError):
        return 2
    return 0
