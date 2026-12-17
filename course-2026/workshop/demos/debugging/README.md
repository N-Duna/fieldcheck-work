# Debugging and logging — Chapter 5

The goal is to investigate observed behavior and retain useful evidence of a
run. This independent runtime-report example continues Chapter 4's story.
It is instructor demonstration material, not another required lab or a
Fieldcheck implementation to copy.

Use Python 3.12. Run the commands below from this directory:
`course-2026/workshop/demos/debugging/`.

## Reproduce, inspect, explain, then repair

`runtime_bug.py` deliberately contains a wrong seconds-to-minutes conversion.
The three job durations are 60, 90 and 120 seconds. Their mean is 90 seconds,
which is 1.5 minutes. First reproduce the mismatch:

```sh
python runtime_bug.py
```

Actual output: `Mean runtime: 0.9 min`.

```sh
python runtime_bug.py --debug
```

`--debug` is this demo's option for enabling its `breakpoint()` call. Python
pauses before `mean_s` is assigned. At the `(Pdb)` prompt, enter these commands
one at a time:

```text
p seconds
n
p mean_s
n
p mean_min
c
```

The inputs are correct, and the first step produces `mean_s = 90.0`. The next
step produces `mean_min = 0.9`. This locates the error in conversion: the code
divides by 100, but one minute contains 60 seconds. In a disposable copy,
change that divisor to 60 and rerun without `--debug`; the output becomes
`Mean runtime: 1.5 min`. Keep the supplied faulty version for the demonstration.
The [recorded session](pdb-session.txt) contains the actual commands and output.

`p` evaluates an expression; `n` advances in the current function; `s` can enter
a called function; `l` lists nearby source; `c` resumes execution; `q` ends this
debugging run. The arrow identifies the next line to execute. A variable being
assigned on that line does not have its new value yet. Quitting this directly
instrumented demo with `q` can end with `BdbQuit` and a nonzero exit status.

These observations explain this teaching bug. In Lab 4, use the same process
to investigate your own extracted summary function; the relevant values and
repair are for you to determine.

## Keep diagnostic events separate from results

`logging_report.py` produces a correct report in seconds. Its calculation
comes from the same `runtime_math.py` helper as the debugger example.

```sh
python logging_report.py > report.json
```

The `>` operator sends standard output (`stdout`) to `report.json`, replacing
that file if it exists. Its entire contents are JSON:

```json
{"jobs": 3, "mean_seconds": 90.0}
```

The diagnostic stream, standard error (`stderr`), still appears in the terminal:

```text
INFO: Summarized 3 jobs
```

Both streams normally appear in a terminal, but they can be directed
independently. Logging describes events during execution; a log message alone
does not establish that the numerical result is correct.

The entry point configures logging once. `getLogger(__name__)` obtains a logger
named for this module. The format supplies the level and message. In
`logger.info("Summarized %d jobs", len(seconds))`, `%d` formats the integer
passed as the next argument. The normal configuration admits INFO and more
severe events. Python's unconfigured default threshold is WARNING.

```sh
python logging_report.py --verbose
```

This demo's `--verbose` option selects DEBUG. The same JSON goes to stdout,
and stderr now contains:

```text
DEBUG: Input seconds: [60, 90, 120]
INFO: Summarized 3 jobs
```

```sh
python logging_report.py --log-file run.log > report.json
```

`--log-file` supplies `filename` to `logging.basicConfig`. The INFO line goes
to `run.log`, stderr is empty, and `report.json` still contains the JSON result.
Logs append by default; a second run adds a second line. Setting `filemode="w"`
in the file configuration would replace an old log. Each command above starts
a fresh Python process: calling `basicConfig` again normally does nothing if
the root logger already has handlers. Library code should not reconfigure it
every time a function runs.

Choose the event level by meaning: DEBUG for detailed investigation, INFO for
normal progress, WARNING for an unexpected condition that allows work to
continue, ERROR for a failed operation, and CRITICAL for failure threatening
the program as a whole. Expected observation exclusions in Fieldcheck belong
at INFO; they do not automatically imply a warning.

The slides and examples were checked with Python 3.12.13. See the official
[pdb documentation](https://docs.python.org/3.12/library/pdb.html),
[logging tutorial](https://docs.python.org/3.12/howto/logging.html), and
[logging reference](https://docs.python.org/3.12/library/logging.html).
