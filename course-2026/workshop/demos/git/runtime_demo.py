"""Small independent example for the Git lesson, not a Fieldcheck solution."""

durations_seconds = [60, 90, 120]
mean_seconds = sum(durations_seconds) / len(durations_seconds)
print(f"Mean runtime: {mean_seconds:g} seconds ({len(durations_seconds)} jobs).")
