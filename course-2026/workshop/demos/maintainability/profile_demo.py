"""Profile repeated CSV loading, then time both versions without the profiler."""

import cProfile
import csv
import json
from pathlib import Path
import pstats
import statistics
import sys
from tempfile import TemporaryDirectory
import timeit

from runtime_report import mean_seconds


def load_jobs(path):
    with path.open(newline="") as source:
        return [
            (row["group"], float(row["seconds"]))
            for row in csv.DictReader(source)
        ]


def reports_reloading(path, groups):
    reports = {}
    for group in groups:
        rows = load_jobs(path)
        seconds = [duration for name, duration in rows if name == group]
        reports[group] = mean_seconds(seconds)
    return reports


def reports_read_once(path, groups):
    rows = load_jobs(path)
    reports = {}
    for group in groups:
        seconds = [duration for name, duration in rows if name == group]
        reports[group] = mean_seconds(seconds)
    return reports


def measure(function, path, groups, expected):
    profiler = cProfile.Profile()
    result = profiler.runcall(function, path, groups)
    assert result == expected, "Report differs from the independent expected means"
    stats = pstats.Stats(profiler)
    matches = [values for key, values in stats.stats.items() if key[2] == "load_jobs"]
    assert len(matches) == 1
    _, calls, own_time, cumulative_time, _ = matches[0]
    repeats = timeit.repeat(lambda: function(path, groups), repeat=3, number=1)
    return {
        "csv_reads": calls,
        "load_jobs_own_seconds": own_time,
        "load_jobs_cumulative_seconds": cumulative_time,
        "profile_total_seconds": stats.total_tt,
        "unprofiled_best_seconds": min(repeats),
        "unprofiled_median_seconds": statistics.median(repeats),
        "unprofiled_repeats_seconds": repeats,
    }


def main():
    groups = [f"group-{number:02}" for number in range(50)]
    # Each group has thirty repeats of 60, 90 and 120 seconds: mean 90.
    expected = {group: 90.0 for group in groups}
    with TemporaryDirectory(prefix="runtime-profile-") as directory:
        path = Path(directory) / "jobs.csv"
        with path.open("w", newline="") as destination:
            writer = csv.writer(destination)
            writer.writerow(["group", "seconds"])
            for group in groups:
                writer.writerows((group, duration) for duration in [60, 90, 120] * 30)
        before = measure(reports_reloading, path, groups, expected)
        after = measure(reports_read_once, path, groups, expected)
    assert before["csv_reads"] == 50
    assert after["csv_reads"] == 1
    print(json.dumps({
        "python": sys.version.split()[0],
        "groups": len(groups),
        "rows": len(groups) * 90,
        "expected_mean_seconds": 90.0,
        "both_results_match_expected": True,
        "before": before,
        "after": after,
        "timing_method": "Best of three unprofiled timeit runs; one call per run; setup excluded.",
    }, indent=2))


if __name__ == "__main__":
    main()
