# Making code easier to change — Chapter 4

This chapter is about understanding existing code, changing the relevant part,
and checking the outcome. That is the practical purpose of maintainability.
A working program will need new features, new callers and larger inputs; its
structure determines how much work those changes require.

The independent runtime report continues the Git lesson's job-time story.
Each example answers a concrete change request. Apply the same reasoning to
the functions you extracted in Fieldcheck during Lab 2. These demonstrations
add no required lab. Chapter 5, starting at slide 68, covers debugging and logging.

From this directory, use Python 3.12 (or your Python 3 launcher, `python3`):

```sh
python runtime_report.py
```

Expected output:

```text
Named calculation: 90 seconds per job
Mean runtime: 90 s
Mean runtime: 1.5 min
{"mean_seconds": 90.0}
Object state: [60, 120]; mean: 90 seconds
```

- **Slide 62 — why this matters:** the report already calculates the mean of
  `[60, 90, 120]` seconds correctly. New requests include different display
  units, incoming job times, another output format and larger files. First
  identify which responsibility each request changes.
- **Slide 63 — different display units:** `mean_seconds` still returns `90.0`
  seconds; `minutes_report` converts it to `1.5 min` when formatting. The
  calculation and input reader need no changes. The function name makes its
  unit explicit. This is an intentional output change, not a refactoring.
- **Slide 64 — incoming job times:** a `RuntimeLog` instance remembers times
  as they arrive. It groups that state with `add` and `mean` methods. Two
  instances have separate lists; `self` identifies the instance receiving a
  call. A class is one useful design option when state and operations belong
  together. A single calculation can remain a function.
- **Slide 65 — another output format:** `text_report` and `json_report` share
  the `mean_seconds` calculation and empty-input rule. A rule change has one
  implementation to update. Similar-looking operations with different meanings,
  such as a sum and a mean, remain distinct.
- **Slide 66 — another caller:** the docstring explains the inputs, unit,
  result and empty-input error. The comment records why no jobs is not a measured
  zero. These descriptions help a caller reuse the function and help a developer
  preserve its intended behavior when changing it. The README covers setup and
  complete runs. This example expects numeric durations; it is not a general
  data-validation library.

For **slide 67 — less waiting with the same results**, run:

```sh
python profile_demo.py
```

The script creates 4,500 synthetic rows in a temporary CSV: 50 groups, each
with 30 repeats of the job durations 60, 90 and 120 seconds. Every group's
independently expected mean is 90 seconds.

`cProfile` records 50 calls to `load_jobs` when the CSV is read inside the group
loop, and one after moving the read before the loop. Its cumulative time
includes work called by `load_jobs`; cumulative times must not be added across
parent and child functions. Separate `timeit` runs measure each complete
reporting function without profiler overhead. The reported best of three runs
excludes fixture creation and uses the same temporary file. Both versions are
checked against the independent expected dictionary before timing.

The slide reports one local run, not a promised speedup. Machine load, Python,
filesystem caching and input size affect timings. The example still scans the
parsed rows for each group; further changes would require another measurement.
For real projects, use a representative workload and check results after each
optimization before considering vectorization or parallel execution.

The chapter ends with the same cycle it began with: understand the code, make
a focused change, and check the result. In this example, every group must still
have a mean of 90 seconds after the performance change.

The recorded Python 3.12.13 run used on slide 67 is preserved in
[`profile-sample.json`](profile-sample.json): 50 CSV reads and about 113 ms
before the change; one read and about 5.2 ms afterwards. These timings are
unprofiled whole-report runs, separate from the recorded `cProfile` statistics.
