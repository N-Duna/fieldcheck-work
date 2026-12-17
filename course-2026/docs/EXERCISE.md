# Fieldcheck: the workshop practice project

This course teaches the basics of modern software project engineering and
management. Fieldcheck is a small Python project used to practise those methods:
organizing an environment, reviewing changes, testing, automating checks,
documenting and delivering software, and planning a small feature.

The [starter](../workshop/starter/) is one ad hoc Python script,
[`analysis.py`](../workshop/starter/analysis.py), with a small CSV dataset.
It mixes file handling, calculation, printing, and report writing. It contains
numerical defects and problems with maintainability, reuse, error handling, and
reproducibility. Lab 1 asks you to run it and review it before making changes.

Across the course, you will develop this same calculation into a structured,
tested, documented Python package. Lab 2 supplies packaging and input/output
plumbing, but leaves the calculation functions for you to extract from the
script. Later labs add reviewed changes, tests, documentation, automated checks,
and a managed feature. Your issue inventory connects each improvement to a
concrete problem in the original program.

The calculation is small enough to check by hand. You need basic Python, not
remote-sensing expertise: the data, formula, and expected behavior follow.

## What are we calculating?

The question is: **What is the mean NDVI of the observations that meet the
stated quality rules?**

Each row contains two measurements of reflected light: `red` and `nir`
(near-infrared). The **normalized difference vegetation index**, or **NDVI**, is:

```text
NDVI = (nir - red) / (nir + red)
```

For `red = 0.2` and `nir = 0.6`, subtracting gives `0.4`, adding gives `0.8`,
and dividing gives `0.5`. Reversing the bands gives `-0.5`. Equal nonzero bands
give `0.0`. A negative result and a zero result can both be valid; neither is a
reason to discard a measurement.

NDVI is used in vegetation analysis. Here it provides a small numerical example
whose answer we can check by hand. Our eight synthetic rows do not represent a
landscape or support an ecological conclusion.

## Which measurements may contribute to the mean?

Apply these workshop rules to each row **before** using its result:

1. `quality = 0` means usable; `quality = 1` means excluded by a quality check.
2. Both measurements must be finite numbers in `[0, 1]`, including the endpoints.
3. Their sum must be greater than zero, so the denominator is not zero.

Represent an excluded row with `NaN` (“not a number”), a missing numeric result.
Do not replace it with zero: zero is a possible measurement. A quality code other
than `0` or `1` is an input-format error and must raise `ValueError`.

The summary counts **every finite result**, including negative values and zero,
and averages those results with equal weight. If none remain, its mean is `None`;
the command-line program must report an error rather than write a successful report.

## Work out the expected answer

Open `data/tiny.csv` in the starter project. Its columns are:

| Column | Meaning |
| --- | --- |
| `id` | A label used to identify the observation while debugging. |
| `red` | Already-scaled red reflectance; no unit conversion is needed here. |
| `nir` | Already-scaled near-infrared reflectance. |
| `quality` | The workshop's binary inclusion/exclusion flag. |

Predict the result of each row, then compare with this reference:

| Row | `red` | `nir` | `quality` | Expected result | Reason |
| --- | --- | --- | --- | --- | --- |
| `a` | `0.2` | `0.6` | `0` | `0.5` | Usable measurement. |
| `b` | `0.6` | `0.2` | `0` | `-0.5` | Negative does not mean missing. |
| `c` | `0.3` | `0.3` | `0` | `0.0` | Equal bands; this observation still counts. |
| `d` | `0.0` | `0.8` | `0` | `1.0` | One zero band is allowed. |
| `e` | `0.0` | `0.0` | `0` | `NaN` | Zero denominator. |
| `f` | `NaN` | `0.4` | `0` | `NaN` | Missing measurement. |
| `g` | `0.2` | `0.8` | `1` | `NaN` | Excluded by its quality flag. |
| `h` | `1.2` | `0.4` | `0` | `NaN` | Red is outside the permitted range. |

The four usable values are `[0.5, -0.5, 0.0, 1.0]`. Their sum is `1.0`, so:

```text
total observations = 8
usable observations = 4
mean NDVI = 1.0 / 4 = 0.25
```

These numbers are the expected answer because they follow from the rules and
the data, not because a particular implementation prints them.

## Run the starting script

Copy `workshop/starter/` to `fieldcheck-work`, beside the `course-2026` materials
folder. Open a terminal inside that copy, beside `analysis.py`, and try:

```sh
python analysis.py
```

Use `python3` if that is your Python 3 launcher. The script uses only the standard
library; there is no package or project environment to install yet. It reads
`data/tiny.csv`, prints row results and a summary, and writes `report.json`.
Record what actually happens, including any error. Compare the results with the
hand calculations above. Preserve the input data and original script in Lab 1.

Then read the entire script. Look for correctness defects **and** engineering
issues: what would make the program hard to reuse, test, run on another input,
or change safely? Each issue needs evidence and a concrete
consequence. Use [the review template](templates/project-review.md) to create
`review-notes.md`. Do not simply list preferred tools.

## What you build, and what is supplied

| Stage | Your work | Supplied support |
| --- | --- | --- |
| Lab 1: ad hoc script | Run it, inspect its code and output, prioritize bugs and engineering issues. | `analysis.py`, small CSV inputs, and independently worked requirements. |
| Lab 2: package extraction | Move calculation and summary into functions in `src/fieldcheck/core.py`; preserve the tiny-data baseline; rewrite the run instructions. | Incomplete function slots; metadata and lockfile; array wrapper, CSV reader, CLI, and one smoke test. |
| Labs 3–6: maintainable project | Review changes with Git, debug, add correctness tests, repair validation, and verify setup from a fresh clone. | Focused examples and independent acceptance checks. |
| Labs 7–9: dependable delivery | Challenge tests, add automation, document the API, and verify an installed wheel. | Automation scripts introduced in Lab 8 and optional host workflow templates. |
| Labs 10–11: reviewed development | Evaluate a proposed patch and implement a planned, tested feature. | A faulty review candidate introduced in Lab 10; a feature brief and review rubric. |

The original script is archived during Lab 2. There is one evolving project;
you continue in the same working directory. Recovery copies exist after package
extraction and after day one, but they are not the normal starting point.
Keep `data/` unchanged throughout.

## How the course breaks this into manageable steps

The [workbook](WORKBOOK.md) gives the full instructions and hints for each lab.
The slides explain the concepts before you use them.

| Labs | Question you will answer | Result you produce |
| --- | --- | --- |
| 1 | What does this script do, and what prevents it becoming a dependable project? | Run evidence and a prioritized inventory of bugs and engineering issues. |
| 2 | How can we separate responsibilities and reproduce the calculation? | Extracted functions in an installable package, a checked baseline, and a new run recipe. |
| 3 | How do I inspect and review a change with Git? | One README improvement on a reviewed Git branch. |
| 4 | Why does the program count six values as five? | A debugger observation and a repaired count. The scientific result is still wrong at this point. |
| 5–6 | Which rows belong in the calculation, and how do I keep the repair correct? | Tests, the repaired `0.25` result, and a verified run from a fresh clone. |
| 7–9 | Will future changes or packaging break it? | A test that catches a deliberate regression, automated checks, documentation, and an installed package. |
| 10 | Should I trust a proposed automated repair? | Counterexamples and a reasoned review of a supplied faulty candidate. |
| 11 | Can I implement and verify one additional requirement? | A `--min-valid N` option that rejects reports with too few usable observations. |

## What counts as a completed project?

Your package has clear calculation, I/O, and CLI boundaries; an environment
that can be recreated; reviewed changes; useful documentation; and automated
checks. Your row output agrees with the table. Your tests would fail if one of the fixed
bugs returned. The command below writes a JSON report containing `n_total = 8`,
`n_valid = 4`, and `mean_ndvi` approximately `0.25`:

```sh
uv run --locked fieldcheck data/tiny.csv --output reports/tiny.json
```

Here `fieldcheck` is the installed command-line program, `data/tiny.csv` is the
input, and `--output` names the file to create. Open that JSON file in your editor
to inspect the result. The program also records the input checksum and software
versions to identify the calculation.

Check this result yourself against the independent expected values. Later labs
check a fresh clone, the installed package, and the new threshold option. A passing
smoke test alone is insufficient: the Lab 2 test also passes on the still-faulty
extracted package. Use your Lab 1 issue inventory to explain what improved and
what limitations remain.
