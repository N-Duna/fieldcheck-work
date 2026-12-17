"""Independent runtime-report examples for Day 1 slides 62–66."""

import json


def mean_seconds(seconds):
    """Return the mean in seconds.

    Input: a list of job durations in seconds.
    Raises ValueError when seconds is empty.
    """
    if not seconds:
        # No jobs means no measured mean.
        raise ValueError("No job times")
    return sum(seconds) / len(seconds)


class RuntimeLog:
    """Remember job times as they arrive."""

    def __init__(self):
        self.seconds = []

    def add(self, seconds):
        self.seconds.append(seconds)

    def mean(self):
        return mean_seconds(self.seconds)


def text_report(seconds):
    """Format the shared mean for a terminal."""
    mean = mean_seconds(seconds)
    return f"Mean runtime: {mean:g} s"


def minutes_report(seconds):
    """Change the displayed unit while keeping the calculation in seconds."""
    mean = mean_seconds(seconds)
    return f"Mean runtime: {mean / 60:g} min"


def json_report(seconds):
    """Format the same quantity for a machine-readable report."""
    mean = mean_seconds(seconds)
    return json.dumps({"mean_seconds": mean})


def main():
    job_seconds = [60, 90, 120]
    total_seconds = sum(job_seconds)
    job_count = len(job_seconds)
    mean_job_seconds = total_seconds / job_count
    print(f"Named calculation: {mean_job_seconds:g} seconds per job")
    print(text_report(job_seconds))
    print(minutes_report(job_seconds))
    print(json_report(job_seconds))
    run = RuntimeLog()
    run.add(60)
    run.add(120)
    print(f"Object state: {run.seconds}; mean: {run.mean():g} seconds")


if __name__ == "__main__":
    main()
