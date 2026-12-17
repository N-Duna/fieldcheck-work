# Testing, documentation and review demonstrations

These examples continue the runtime-report story from the debugging chapter.
They teach the method on job durations, leaving the Fieldcheck tests and repairs
for participants to write. They are instructor demonstrations and an optional
reference, not another project learners must build.

Use the existing Python 3.12 workshop environment. From `fieldcheck-work`, with
`course-2026` beside it, run:

```sh
uv run --locked python -m pytest ../course-2026/workshop/demos/testing -q
uv run --locked python ../course-2026/workshop/demos/testing/replay_tdd.py
uv run --locked python -m doctest ../course-2026/workshop/demos/testing/runtime_report.py
```

The first command runs 14 tests. The second creates disposable copies and runs
the same two tests against three implementations: red gives one failure and
one pass; green and refactor each give two passes. It checks those statuses and
exits successfully when the demonstration behaves as intended. It never edits
the learner's project. The doctest checks the documented 90-second result;
success is silent.

On the slides, short commands such as `python -m pytest test_runtime.py -q`
assume this demo directory is current and `python` is the prepared workshop
interpreter. The complete commands above work without changing directories or
creating another environment. To select one test from `fieldcheck-work`, append
its name to the path, for example:

```sh
uv run --locked python -m pytest ../course-2026/workshop/demos/testing/test_runtime.py::test_mean_seconds -q
```

| File | Demonstrates | Expected observation |
| --- | --- | --- |
| `test_runtime.py` | A known answer and an expected exception | `2 passed`; mean `90.0`, empty input raises `ValueError` |
| `replay_tdd.py` | Red, green, refactor with the same requirements | Red fails because no `ValueError` was raised; both later stages pass |
| `test_cases.py` | Parametrization | `3 passed`; each input has an independent expectation |
| `test_fixtures.py` | Function-scoped setup, `yield`, resource cleanup | `2 passed`; the file closes after the test |
| `test_files.py` | Fresh JSON output, a controlled reader failure, real integration | `3 passed`; report payload and error behavior checked |
| `test_properties.py` | Reproducible inputs and limits of weak properties | `4 passed`; duplicate counts distinguish the wrong sorted output |
| `runtime_report.py` | A documented interface and simple input boundary | Seconds internally; minutes divide by `60`; input unchanged |
| `runtime_cli.py`, `jobs.txt` | A complete README command with a visible artifact | Exit `0`; JSON contains `3` jobs and mean `90.0` seconds |
| `proposal_example.py` | An authored faulty proposal to review | `[1, 2]` returns `1`, violating the expected `1.5` |
| `review_proposal_check.py` | Independent checks of that proposal, run explicitly | `1 failed, 1 passed`; the fractional case exposes truncation |
| `contract_demo.py` | Explicit validation and an intentionally false contract | `remaining(2, 2)` returns `0`, contradicting `post: __return__ > 0` |

`mean_seconds` assumes the caller has validated individual durations.
`read_seconds` performs that validation for file input. Empty input raises.
`report_from_file` returns `2` for I/O/value errors; a rejected input is handled
before writing. This small demonstration does not promise atomic output writes
or model a production data-ingestion service.

## Run the documented command

From this demo directory, with `python` set to the prepared workshop interpreter:

```sh
python runtime_cli.py jobs.txt out.json
```

`jobs.txt` contains `60`, `90`, and `120` on separate lines. The command exits
`0` and writes `{"jobs": 3, "mean_seconds": 90.0}` to `out.json`. Choose a
temporary output path if you want to keep the demo directory clean. An unreadable
or empty input exits `2` before writing a new report. The README example describes
the command; the function docstring describes the callable interface.

For the CI-log demonstration, make a disposable copy of `runtime_report.py` and
`test_files.py`. Change only the report's `jobs` value from `len(seconds)` to
`len(seconds) - 1`, then run `python -m pytest test_files.py -q --tb=short` in
that copy. The output test and real-file integration test both fail: **2 failed,
1 passed**. The diff says `{'jobs': 2} != {'jobs': 3}`. Restore the count and
rerun: **3 passed**. The slide quotes this local output; it is not a hosted CI run.

## Review the separate proposal

From `fieldcheck-work`, run the intentionally failing review checks explicitly:

```sh
uv run --locked python -m pytest ../course-2026/workshop/demos/testing/review_proposal_check.py -q
```

Expect **1 failed, 1 passed**: the mean of `[1, 2]` must be `1.5`, while the
proposal returns `1`; its empty-input error already works. This file's name
keeps it outside ordinary test discovery. Repair a disposable copy, inspect
the changed expression, and rerun the review check; both cases should pass.
The proposal is authored teaching code, not a live assistant transcript. It
teaches the review method without revealing the Fieldcheck candidate's defects.

## Show why full coverage is insufficient

`coverage_example.py` deliberately divides seconds by 100. Its companion
`weak_coverage_check.py` checks only the result type and is excluded from ordinary
pytest discovery by its filename. From `fieldcheck-work`, run it explicitly:

```sh
uv run --locked python -m pytest ../course-2026/workshop/demos/testing/weak_coverage_check.py --cov=coverage_example --cov-report=term-missing -q
```

The test passes and reports 100% statement coverage, yet `minutes(90)` is `0.9`
instead of `1.5`. Executing a statement is different from checking its answer.
Ask what assertion would detect the conversion error before showing the known
answer. Keep this deliberate defect confined to the demo.

## Optional contracts extension

`unsafe_slots(0)` raises `AssertionError` in ordinary Python but returns `0`
under `python -O`, because its only check is an `assert`. `require_slots(0)`
raises `ValueError` in both modes: its explicit conditional is required runtime
validation. `divide` provides a second example of explicit validation. These
checks concern the application boundary; pytest assertions state test expectations.

The `remaining` docstring uses CrossHair's PEP 316 contract syntax. Ordinary
Python does not enforce these docstring contracts. The direct counterexample
`capacity=2, used=2` is enough to expose the false strict-positive guarantee;
the implementation correctly returns zero remaining slots.

An optional CrossHair installation can search supported code with
`crosshair check contract_demo.remaining`. It is not part of the locked course
environment and was not executed for the slide revision. A bounded search that
finds no counterexample is not a proof for all inputs.

See the source notes in the slide deck for the official pytest, Python, NumPy,
numpydoc, coverage and CrossHair documentation used by these demonstrations.
