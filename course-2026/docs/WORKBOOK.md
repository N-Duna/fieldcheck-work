# Participant workbook

These labs practise the basics of modern software project engineering and
management: organizing code and environments, collaborating through Git,
maintaining quality, automating checks, delivering software, and planning work.
Fieldcheck begins as one ad hoc Python script. Across the labs you will extract
its calculation into a package, introduce a reproducible environment, review
changes, test and repair behavior, document interfaces, and automate delivery.
Your Lab 1 issue inventory becomes a small backlog: revisit it as the project
improves. The aim is a maintainable project, not only a corrected number.

Read [the exercise brief](EXERCISE.md) before the first lab. It explains the
inputs and the independently calculated answer: four usable values, mean 0.25.

Complete the labs in your own working project. Copy `workshop/starter/`
to `fieldcheck-work` **beside** the `course-2026` materials folder. All commands
run in that working copy unless stated otherwise. The Lab 1 starter contains
`analysis.py`, `README.md`, and `data/`; it has no package, tests, or environment
metadata. Keep the course materials separate so you can add later scaffolds.
You need basic functions, conditions, loops, and lists; advanced NumPy indexing
is not required.

All eleven labs have a required path. Only their extra stretch tasks are optional.
The teaching order is Labs 1–6 on day one and Labs 7–11 on day two. Finishing
extensions is not a prerequisite for the next lab. Ask for the day-one
checkpoint if an environment or Git problem is consuming the learning time.

## Before the workshop

Install Git, an editor you already know, uv, and Python 3.12. The interpreter
choice is fixed for the exercises, not a recommendation to avoid newer Python.
Installation reference: https://docs.astral.sh/uv/getting-started/installation/.
Use an institution-approved installation method and package source.

Check that your terminal can run Python, Git, and uv:

```sh
python --version
git --version
uv --version
```

Use `python3` throughout if that is your Python 3 launcher. Python 3.12 is the
course baseline. If Python is missing, the instructor can help you install it
with `uv python install 3.12`; `uv run --no-project --python 3.12 python` runs that
interpreter. If no `python` launcher is on your PATH, use that full prefix in
place of `python`: for example,
`uv run --no-project --python 3.12 python analysis.py`.
Do not initialize a package or install project dependencies yet.
Running and investigating `analysis.py` is the first lab.

If GitHub or GitLab is available, verify authentication and that you can create a private
training repository before the workshop. Otherwise all review tasks can use
local branches and diffs. AI access is optional: the same candidate and rubric
are provided to everyone. Use only approved tools and synthetic exercise data.

Lab 1 uses only the standard library. Lab 2 requires network access or a prepared
cache to install its locked dependencies. After setup,
the core data and numerical exercises do not need a network connection. A fully
offline class requires the instructor to pre-stage Python and dependency caches
for each operating system; the source ZIP alone is not an offline installer.

**Readiness check:** before class, create `practice.py` in your working folder,
save the code below, and run `python practice.py` in the terminal. Predict
the output first: it should print approximately `0.5` and then `None`. This checks only the Python
skills used by the labs; it is not the complete scientific calculation.

```python
def difference_ratio(red, nir):
    if red + nir == 0:
        return None
    return (nir - red) / (nir + red)


for red, nir in [(0.2, 0.6), (0.0, 0.0)]:
    print(difference_ratio(red, nir))
```

Show your instructor any difficulty with saving/running the file, indentation,
the function call, or the loop before the workshop. You do not need NumPy,
Git, pytest, or packaging knowledge yet. Keep this practice file separate from the workshop starting script.

## How to follow a command or example

Use a terminal opened in your working project folder, not a Python `>>>` prompt.
It contains `analysis.py` in Lab 1 and `pyproject.toml` after Lab 2. For example, if you copied the
starter to a folder named `fieldcheck-work`, open that folder in your editor
and its integrated terminal. From Lab 2 onward, `uv run` selects the project environment;
`python` runs Python, `pytest` runs tests, and `fieldcheck` runs our CLI.
A CLI is a program controlled with command-line arguments.

Keep the **course materials** folder and your **working project** separate.
Paths starting with `docs/` or `workshop/templates/` refer to the course
materials. Paths starting with `src/`, `tests/`, `reviews/`, `examples/`, or
`data/` refer to your working project. Stage commands assume the sibling-folder
layout described above. If your folders are elsewhere, replace
`../course-2026/workshop/stage_project.py` with its actual path (quote paths
containing spaces); keep the final `.` to mean your current working directory. Open and save the named file in your
editor before rerunning a command; copying Python source into the terminal
does not edit the file.

| What you see | What to enter there |
| --- | --- |
| Terminal prompt, often ending in `$`, `%`, or `>` | Commands such as `uv run pytest -q`; do not copy the prompt itself. |
| A Python source file in your editor | Code such as `def test_excluded():`; save the file before running it. |
| Debugger prompt `(Pdb)` during Lab 4 | Debugger commands such as `p valid_values`, `n`, or `c`. |

If a terminal shows Python's `>>>` prompt, type `exit()` to return to the shell.

Commands below are single lines unless explicitly shown with Unix `\`
continuations. In PowerShell, paste those continued commands as one line with
the backslashes removed. A return/exit code of 0 means success; the exercised
CLI validation errors return 2. `NaN` represents a missing numeric value and
`float("nan")` creates it; `math.isnan(value)` checks for it.

From Lab 2 onward, supplied examples are under `examples/`. They are **demonstrations**, outside
ordinary `tests/` discovery: the TDD file deliberately starts red; the report
example only becomes green after day one. Each lab states its starting point,
purpose, first action, expected result, and completion evidence. Stretch tasks
stay at the end of each lab.

## The data and expected results

The script, and later the package, analyzes rows of already-scaled, dimensionless red and near-infrared
reflectance. These are synthetic observations. The rules below deliberately
simplify real satellite products.

- After extraction in Lab 2, inputs to `ndvi(red, nir, quality)` are equally shaped one-dimensional arrays.
  Shape mismatch, non-1-D input, and quality codes other than 0 or 1 raise
  `ValueError`. Do not rely on implicit NumPy broadcasting here.
- Quality 0 is clear; quality 1 is excluded. A row is valid only if both bands
  are finite and in [0,1], quality is 0, and the sum of bands is positive.
- Compute `(nir-red)/(nir+red)` for each valid row. Return `NaN` for invalid
  measurements, preserve row order and length, and do not modify inputs.
- Negative and zero NDVI values are valid. Never clip them into a different
  scientific meaning or replace missing values with zeros.
- `summarize(values)` reports `n_total`, the count of finite values `n_valid`,
  and the mean of those values. Empty/all-invalid input gives `mean_ndvi=None`.
- The supplied Lab 2 CLI writes JSON only for a successful analysis and uses exit status 2
  for the exercised input/analysis errors. It rejects an all-invalid input.
  It writes a checksum and software versions as provenance. Logs go to stderr.
- A failure must not create or overwrite a report for the exercised validation
  cases. An existing old report is not deleted: use fresh output paths in tests.
  Input and output must never be the same file.

In `data/tiny.csv`, rows a–d give `[0.5, -0.5, 0, 1]`; rows e–h are invalid.
Total = 8, valid = 4, mean = 0.25. Check floats with a justified tolerance.
The test oracle comes from these values, not from the implementation being tested.

Here, “valid” means usable under the stated measurement rules. It does not mean
vegetated or scientifically representative. In particular, a negative value and
a measured zero still count; a missing value does not. We are averaging the
per-observation indices with equal weight. The data contain no coordinates or
area weights, so this exercise does not establish a regional vegetation estimate.

## Lab 1 — Run and review an ad hoc script (15 minutes)

**Why:** Engineering starts by understanding what a program does and what makes
it difficult to trust, change, test, or maintain. A script can produce an answer
and still be a poor foundation for a project.

**Starting point:** your untouched copy of `workshop/starter/`. Open `analysis.py`,
`data/tiny.csv`, and the exercise brief. There are no tests or package files yet.

1. **Run it (3 minutes).** In the directory containing `analysis.py`, run
   `python analysis.py`. Record the command, working directory, Python version,
   terminal output, and what appears in `report.json`. If it fails, preserve the
   full error and investigate the first cause. A failed attempt
   is useful evidence; do not spend the whole lab on setup.
2. **Check the result (3 minutes).** Use the hand-worked table in the brief to
   compare the row results, the count, and the mean. Does the report agree with
   the requirements? Does its count agree with the values the script printed?
3. **Read the whole script (5 minutes).** Trace the input, calculation, and output.
   Find at least four issues: at least one correctness defect and at least two
   engineering issues. Consider hard-coded choices, duplication, responsibilities,
   names, failure handling, reuse, tests, and documentation. For each issue,
   point to a line or an observed behavior and explain its consequence. “Bad
   code” or “needs tests” alone is not an explanation.
4. **Prioritize (4 minutes).** Create `review-notes.md` using the course template
   [project-review.md](templates/project-review.md). Include run evidence, the
   issue inventory, and a proposed improvement for each issue. Decide which
   issue you would tackle first and why.

**Done:** you have recorded the actual run or error and at least four
specific issues, including both correctness and engineering concerns, with
consequences and priorities. Keep the original script and input data unchanged.
No repairs are required yet.

**Prompts if stuck:** How would you use another input or output path? Could you
import just the calculation without reading or writing files? Can you test the
mean without opening a CSV? If you change the summary, how many places need
editing? What would an empty or malformed file do? Which facts are known only
to the author?

**Extension:** from the parent directory, try `python fieldcheck-work/analysis.py`.
Compare with running it inside `fieldcheck-work`. Record any path failure and
explain why the script's location and the working directory are different.
Return to `fieldcheck-work` before Lab 2.

## Lab 2 — Extract a package and reproduce the baseline (25 minutes)

**Why:** Separating calculation from input/output makes it possible to reuse and
test the calculation. Project metadata and a lockfile specify how to install
and run the project consistently. We first preserve the observed tiny-data
calculation; deliberate numerical repairs follow in Labs 4–5.

**Starting point:** your Lab 1 script, data, and `review-notes.md`. Your review is
the backlog; mark the structure/reuse issues as the focus of this lab.

**Dictionary reference (Day 1 slide 34):** a dictionary maps a named key to a
value. Braces contain comma-separated `key: value` pairs. A function can return
that one object, and its caller retrieves a field with `record["hours"]`:

```python
def describe_run(name, minutes):
    return {"name": name, "hours": minutes / 60}

record = describe_run("thermal", 90)
print(record["hours"])  # 1.5
```

The separate [interface demo](../workshop/demos/interfaces/README.md) is runnable.
Use the mapping idea for the required summary fields below; choose the summary
calculation and implementation yourself.

1. **Add the package scaffold (3 minutes).** From `fieldcheck-work`, run:

   ```sh
   python ../course-2026/workshop/stage_project.py package .
   ```

   This preserves your README, data, and review notes. It moves the original
   script to `archive/analysis.py` and its report, if present, to
   `archive/baseline.json`. It adds metadata, a locked environment specification,
   a supplied reader/CLI/array wrapper, one smoke test, and two **unfinished**
   functions in `src/fieldcheck/core.py`. Existing different files cause it to
   stop before changing anything. Do not rerun this stage after editing its files.
2. **Extract the calculation (8 minutes).** Open the archived script beside
   `core.py`. Identify which statements calculate one observation and which
   summarize the results. Decide which values each calculation needs and which
   result it returns, then complete the two unfinished functions. Keep the
   supplied input checks and conversion to Python numbers.

   | Function | Required interface |
   | --- | --- |
   | `ndvi_value(red, nir, quality)` | Receive one observation's measurements and quality flag; return its calculated value. |
   | `summarize(values)` | Receive the calculated values; return a dictionary with `n_total`, `n_valid`, and `mean_ndvi`. If no finite values remain, `mean_ndvi` must be `None`. |

   Keep file access and printing outside these functions, remove repeated
   summary computation, and preserve the **tiny-data numerical result**. Choose
   the implementation yourself. The empty-mean requirement is an explicit
   interface rule; you do not have to reproduce every failure of the old script.
3. **Install and compare (5 minutes).** Run:

   ```sh
   uv sync --locked
   uv lock --check
   uv run --locked python examples/compare_baseline.py
   uv run --locked pytest -q
   uv run --locked fieldcheck data/tiny.csv --output reports/baseline.json
   ```

   The comparison must print `Original tiny-data behavior preserved` and the
   smoke test must pass. The package should still report total 8, valid 5, mean
   about 0.183333. This is a **known incorrect baseline**, not acceptance of the
   scientific result. If `NotImplementedError` appears, complete both functions.
4. **Explain the boundaries (4 minutes).** Trace data → supplied CSV reader →
   your functions → supplied CLI. Open `pyproject.toml` and locate the package
   name, NumPy dependency, development tools, build backend, and `fieldcheck`
   entry point. Compare metadata with `uv.lock` and `.python-version`.
   Run `uv run --locked python examples/environment_info.py` and check that
   `in_virtual_environment` is `true`.
5. **Document the new project (5 minutes).** Replace README's obsolete script-only
   instructions with the setup, test, and CLI commands. State the expected correct
   result and the current defects. Explain where the calculation now lives, what
   was supplied, and which Lab 1 engineering issues have been improved. Check
   the written commands against the ones you actually ran.

**Done:** your two functions contain the extracted calculation, the baseline
comparison and smoke test pass, and the CLI reproduces the known wrong summary.
Your README describes the package and its current limitations. You can explain
why moving code into functions is different from proving that its answer is right.

**Hint:** function parameters replace global variables; `return` sends a value
back to the caller. File reading/writing belongs in the supplied `io.py` and
`cli.py`, not in these calculation functions. The supplied array wrapper calls
`ndvi_value` for each observation; you do not need to write NumPy indexing code.

After Lab 4 the repaired count will be 6; after Lab 5 the selection rules will
reduce it to 4 and the mean will be 0.25. At that point `compare_baseline.py`
should fail because the old result is deliberately no longer preserved. Keep
that comparison out of ordinary tests and CI; replace its role with tests of
independently specified requirements.

**Recovery — after saving your own attempt:** if packaging blocks further learning, copy
`workshop/checkpoints/package/` to a separate folder and bring your review notes
and README across manually. It contains the extraction, with the original
numerical defects. Do not overwrite your own attempt.

**Extension — reproduce in a clean copy:** copy the extracted project without
`.venv`, caches, reports, or build outputs. Run the setup and baseline commands
there. Compare interpreter paths, dependency versions, and file checksums from
`examples/environment_info.py`. The environment path should change; the data,
metadata, and lockfile checksums should agree. A lockfile does not capture
hardware, input data, or all system libraries.

**uv command reference:** `uv add PACKAGE` intentionally changes dependency
metadata and the lockfile; `uv add --dev PACKAGE` adds a development dependency.
`uv lock --check` checks freshness without updating the lockfile.
`uv sync --locked` refuses a stale lockfile. `uv run --locked COMMAND` runs in
the project environment with the same freshness requirement. Without `--locked`,
`uv run` can update the lockfile. `--frozen` skips the freshness check; it is not
interchangeable with `--locked`. Keep `.venv` out of Git.

**Later reference — start a separate project:** after the workshop, use this
sequence in a directory where you want a new `field-notes` folder. It creates a
different package; it is not a step in the Fieldcheck lab.

```sh
uv init --package --python 3.12 field-notes
cd field-notes
uv add numpy
uv add --dev pytest ruff
uv run python -c "import numpy"
uv build
```

`init --package` creates an installable project structure; `--python 3.12`
sets the initial Python requirement and `.python-version`. `add` records
dependencies and updates the lockfile and environment. The import command
checks that NumPy is available. `build`
creates distribution files in `dist/`; it does not publish them. Review the
generated `pyproject.toml`, `.python-version`, and `uv.lock`, and keep them in
version control. For deliberate dependency upgrades later, use
`uv lock --upgrade`, then run the project's tests and review the changes.


## Lab 3 — Review and merge one README change (30 minutes)

**Why:** A branch lets you propose a small change while colleagues continue to
use `main`. A pull request (PR) gives the change a review discussion before it
joins `main`. We use documentation so this lab does not require test-writing
knowledge yet.

**Starting point:** your Lab 2 working project and its passing smoke test.
Choose one review route after making the documentation commit: the local route
is sufficient; the optional hosted alternative requires a prepared training
repository where you can push and merge. Review your own diff against the
requirements and label the record **Self-review**. This practises the workflow
without claiming independent peer review.

**Time budget:** history and branch setup 5 minutes; improve one passage 10;
review, check and revise 10; merge and verify 5. The runtime-report example in
the slides demonstrates the technique; choose the change in your own README.

### Prepare the history and remote

If the copied project has no Git history, initialize it once:

```sh
git init -b main
git status
git add .
git diff --staged
git commit -m "Start workshop project"
```

Inspect `git status` before committing: `.venv`, `reports`, and caches must be
ignored. If Git requests identity, set it locally with `git config user.name
"Your Name"` and `git config user.email "your-address"`, substituting your own
actual identity.

For the hosted path, the instructor supplies an **empty training repository**
(no generated README or initial commit). Copy its clone URL from GitHub's Code
menu. Replace `TRAINING_REPOSITORY_URL` below with that actual URL; it is a
placeholder, not a command to copy literally:

```sh
git remote add origin TRAINING_REPOSITORY_URL
git remote -v
git push -u origin main
```

Run `remote add` only if `origin` is absent. If it exists, verify the address
with the instructor. A project cloned from a prepared training repository
already has history and `origin`: skip initialization and remote creation.
Do not connect an unrelated local history to a populated repository or force
push to overcome a setup error. The shared starting point is now `main`.

### Make a small change

Create a Git branch for the README edit. We use `document-run` as its name;
the name is arbitrary. `git switch -c document-run` creates that branch and
switches to it. Keep the same branch name in the later diff, push and merge
commands.

```sh
git switch main
git switch -c document-run
```

Read your README and choose **one concrete ambiguity or missing explanation**.
For example: which folder to run setup from, how to inspect individual rows,
what the input fields mean, or how the observed result differs from the intended
result. The exercise brief and your Lab 2 runs supply the facts to check.

Choose the specific problem before editing. Improve the relevant passage
and check its factual claims with the appropriate
commands or specification. Keep the change focused; do not append a duplicate
checklist if the information is already present. You choose the wording and
evidence. Then:

```sh
uv run --locked pytest -q
git diff
git add README.md
git diff --staged
git commit -m "Clarify README instructions"
```

Expected: the supplied smoke test still reports `1 passed`. This verifies the
setup, not every calculation; those tests arrive in Lab 5.

### Local route: review and merge in your project

After the documentation commit, inspect `git diff main...document-run`.
In `review.md`, record a **Self-review**: the problem you chose, what the diff
changes, which facts and instructions you checked, the command/result evidence,
and any finding. If no correction is needed, explain what you checked rather
than inventing a review comment. Correct README if needed, then:

```sh
uv run --locked pytest -q
git add README.md review.md
git diff --staged
git commit -m "Record README self-review"
git switch main
git merge document-run
uv run --locked pytest -q
```

This completes the required branch/edit/review/merge workflow locally.
A PR or hosted CI run is not part of this route. Continue at **Done** below.


### Optional hosted alternative: open and revise one PR or MR

Use this route instead of the local merge above. Start after the documentation
commit on `document-run`, before merging it into `main`.

```sh
git push -u origin document-run
```

On GitLab, use **Merge requests → New merge request**, with source
`document-run` and target `main`. Changes and discussions play the same role
as GitHub Files changed and review; push fixes to the same MR. The remaining
walkthrough names GitHub controls. See CI-GUIDE.md for the host mapping.

`origin` names the remote repository; `-u` remembers which remote branch to use
for later pushes. A push uploads commits. It does not itself create a PR.

1. Open the repository on GitHub: **Pull requests → New pull request**.
   Choose base `main` (destination) and compare `document-run` (your change).
   Check that the diff contains only the intended documentation.
2. Choose a title describing your actual change. In the description, answer:
   what was unclear, what did you change, and which commands or requirements
   support it? Include the actual command/output from your checks. Create the
   PR. A draft marks a change that is not ready to merge.
3. Open **Files changed** and check the diff against the exercise brief and
   commands you ran. Record the findings in a comment labelled **Self-review**.
   If you find an ambiguity, correct it on the same branch, then run:

```sh
uv run --locked pytest -q
git add README.md
git commit -m "Clarify reviewed instructions"
git push
```

4. The existing PR updates automatically. Recheck any correction and record
   the result. Mark a draft ready when the change is complete. Do not present
   your own check as someone else's approval.
5. Inspect checks if configured. A failing required check needs investigation
   and repair; a green check does not replace human review. Day one has only
   the local smoke test unless the instructor configured CI. “No checks” is
   not evidence of a passing run. Lab 8 adds the automated workflow.
6. After self-review and required checks, merge through the PR's merge controls
   if repository rules allow it. If independent approval is required, use the
   local route for the lab; do not bypass the rule or wait for a classmate.
   Select **Delete branch** after the merge to remove the
   completed remote topic branch. The PR discussion remains available.
7. Bring the merged result into your local project:

```sh
git switch main
git pull --ff-only origin main
git fetch --prune
uv run --locked pytest -q
```

Keep your changes committed before switching. `--ff-only` refuses to combine
diverged histories automatically: ask the instructor to inspect if it fails.
`fetch --prune` removes stale remote-tracking references, not local branches.
The local `document-run` branch can remain; start the next task on a new
branch from the updated `main`. Do not perform a second local merge after the
PR has been merged. A PR proposes and discusses a change; `git pull` updates
your local files. Merging changes source history; it does not itself deploy a
package or service.

**Done:** `main` contains the reviewed README, the smoke test passes, and you
can show either the merged PR and its discussion or the local review record.
Explain what the review checked and whether it found a problem. Keep the PR
URL or local record in your existing learning notes.

**Hint:** `git commit -am` will not include a new `review.md`; stage it explicitly.
Check the staged diff as well as the working-tree diff before committing.

**Extension:** resolve an intentional README conflict in a disposable copy.
Explain both intents before choosing the merged text; do not discard a side blindly.

## Lab 4 — Fix the counting bug (20 minutes)

**Why:** Use runtime evidence to explain a wrong count, make a focused repair,
and record useful diagnostic events. The counting defect is separate from the
measurement-validation work in Lab 5.

**Starting point:** your `fieldcheck-work` project after Lab 3, including the
`summarize` function you extracted in Lab 2. Run commands from that project
root, beside `pyproject.toml`. The runtime-report example on Day 1 slides 70–76
demonstrates the technique; this lab applies it to your own implementation.

**Investigate and repair — about 12 minutes.**

1. Run `uv run --locked python examples/inspect_rows.py`. Compare the printed
   finite values with the reported count. Record the expected and observed
   counts in `review-notes.md` before changing the code.
2. In `src/fieldcheck/core.py`, place `breakpoint()` in `summarize` just before
   the calculation of its count. Run the same command. Use `l` to see nearby
   code, `p` with your variable names to inspect the values, and `n` to step
   through the calculation. Record an observation that explains the mismatch.
   Continue with `c`. Debugger commands belong at `(Pdb)`, not in the shell.
3. Repair the counting behavior you diagnosed. Keep the existing mean and
   measurement-selection rules for this lab. Remove the breakpoint and rerun
   the row helper.
4. Run `uv run --locked python examples/count.py` for a smaller independent
   check using `[0.0, 0.5, NaN]`. A finite zero is a measurement; NaN is missing.
   The required results are:

   | Check | `n_total` | `n_valid` | `mean_ndvi` |
   | --- | ---: | ---: | ---: |
   | `examples/inspect_rows.py` | `8` | `6` | Approximately `0.183333` |
   | `examples/count.py` | `3` | `2` | `0.25` |

**Add a diagnostic event — about 5 minutes.**

5. In `src/fieldcheck/cli.py`, use the existing `logger` after the summary is
   available. Add one INFO event containing the valid and excluded counts,
   calculated from the report. Choose clear wording. Logging is already
   configured at startup; you do not need another `basicConfig` call.
6. Run `uv run --locked fieldcheck data/tiny.csv --output reports/count-fixed.json`.
   Expect the new INFO event to report 6 valid and 2 excluded observations.
   Check the diagnostic message and JSON report separately.

**Check and record — about 3 minutes.**

7. Confirm the JSON still parses:
   `uv run --locked python -m json.tool reports/count-fixed.json`.
   Review your diff for a leftover breakpoint and unrelated edits. Save the
   diagnosis, before/after results and logging check in `review-notes.md`.

**Done:** explain which values the original count missed and why; show both
checks above passing; show the INFO event and valid JSON. These are Lab 4
checkpoints: the measurement-selection defect remains, so the full report's
mean stays approximately 0.183333. Lab 5 repairs those rules and reaches the
final scientific answer. Its all-invalid CLI check belongs after that repair.

**Hint:** reduce the problem to the three-value example and compare the values
present with the values that contribute to the count. A breakpoint helps you
understand the failure; the next testing block will protect the repaired behavior.

**Extension:** add an explicit test for empty input and document its library and
CLI behavior. Avoid broad `except Exception: pass` workarounds.

## Lab 5 — Implement the measurement rules with tests (35 minutes)

**Why:** Turn a stated requirement into an executable check, then use its
failure to guide a small implementation change.

**Starting point:** your Lab 4 project. Counting is repaired, but `ndvi_value`
does not yet enforce all measurement rules. The array wrapper is supplied.
Use the [exercise specification](EXERCISE.md) and the hand-worked data table as
the source of expected answers.

**First action:** run `uv run --locked pytest -q` in `fieldcheck-work`, then
create `tests/test_scalar.py`. The independent
[runtime testing demo](../workshop/demos/testing/README.md) shows complete pytest
tests, expected exceptions and red–green–refactor without solving Fieldcheck.

1. **Choose cases and expectations (10 minutes).** Write your own tests for
   usable positive, negative and zero results; excluded quality; nonfinite or
   out-of-range bands; zero sum; and an unknown quality code. Consider both band
   arguments. Import `ndvi_value` from `fieldcheck.core`. Use `pytest.approx`
   for finite numerical answers, `math.isnan` for a missing result, and
   `pytest.raises` for a required exception. Run the tests before editing the
   calculation. Some cases legitimately already pass.
2. **Implement in small steps (20 minutes).** Read a failing assertion, locate
   the violated rule in the specification, and edit `src/fieldcheck/core.py`.
   Rerun that test, then the suite. Preserve the Lab 4 count repair and valid
   zero/negative values. Inspect the supplied shape check; no vectorized-array
   implementation is required. Keep one meaningful before/after failure.
3. **Verify the complete behavior (5 minutes).** Run:

```sh
uv run --locked pytest -q
uv run --locked python examples/inspect_rows.py
uv run --locked fieldcheck data/tiny.csv --output reports/lab5-tiny.json
uv run --locked fieldcheck data/all_invalid.csv --output reports/lab5-invalid.json
```

Rows a–d must give `0.5, -0.5, 0, 1`; rows e–h must be missing. The helper
shows what your code does; it is not the source of the expected answer.
The tiny report must give `n_total: 8`, `n_valid: 4`, and `mean_ndvi` approximately
`0.25`. The all-invalid command must exit `2` and create no new report.
Immediately inspect its status with `echo $?` (PowerShell: `$LASTEXITCODE`).
Choose a fresh failure-output filename if it already exists: a failed run
preserves older reports.

From the course materials directory containing `workshop/`, run the independent
checker with the actual path to your project:

```sh
python3 workshop/check_submission.py /absolute/path/to/fieldcheck-work
```

Use `python` if that is your Python 3 launcher; quote a path containing spaces.
The checker uses your locked environment and independent inputs and expectations.
Expect **27 passed**. Keep your own tests: the checker is feedback, not a proof
for every possible input.

**Done:** your tests distinguish usable values, missing measurements and schema
errors; the suite and independent checks pass; the report gives `8 / 4 / 0.25`;
you can explain an assertion that failed before its repair and passed afterwards.

**Hint:** write down the possible outcomes before editing the function. Decide
which rule applies to each input and which assertion can distinguish it from a
wrong result. Save your attempt before requesting a reference walkthrough.

**Extension:** test band-swap sign symmetry and input immutability. Keep both
bands within the specified reflectance range when exploring scale invariance.

## Lab 6 — Check the project from a fresh clone (15 minutes)

**Why:** A fresh clone exposes missing tracked files and setup steps hidden by
your current environment. Check that the committed project is sufficient.

**Starting point:** your corrected day-one project. Revisit `review-notes.md`:
mark resolved issues with evidence and keep remaining work visible.

**Interpret provenance (Day 1 slide 89):** provenance records the inputs, code,
environment and command behind a result. The report's `input_sha256` is a
64-character SHA-256 fingerprint of the input file's bytes. Comparing all 64
characters with your earlier run gives strong evidence that the input bytes are
identical; a difference means the bytes changed, even if only whitespace did.
The shortened classroom example starts `72415845c441…`; use your full value.
A checksum says nothing about whether the scientific method is correct.

The report's `versions` identifies Python and installed packages. `git rev-parse
HEAD` separately identifies the committed source; it does not describe
uncommitted edits or the environment. Keep the exact command and revision with
your report because Fieldcheck does not automatically add those two records.

Update README's obsolete known-defect warning, test, and commit the
repairs. A clone contains committed files only; `HEAD` does not describe uncommitted
edits. Inspect before staging and include any additional lab files deliberately:

```sh
uv run --locked pytest -q
git diff
git add src/fieldcheck/core.py src/fieldcheck/cli.py tests README.md
git diff --staged
git commit -m "Repair and test day-one analysis"
git status --short
```

If the changes are already committed, skip the commit. Resolve any remaining
source/test/README edits before cloning. From `fieldcheck-work`, run:

```sh
git clone . ../fieldcheck-check
cd ../fieldcheck-check
uv sync --locked
uv run --locked pytest -q
uv run --locked fieldcheck data/tiny.csv --output reports/fresh.json
git rev-parse HEAD
```

Use a new destination name if `fieldcheck-check` already exists. The clone
gets the currently checked-out committed branch; it does not copy `.venv` or
untracked reports. Check the setup and run commands against README. Open
`reports/fresh.json`: expect total `8`, valid `4`, mean `0.25`, input SHA-256,
and software versions. Compare the full input SHA-256 with your previous
`tiny.csv` report and explain the match. Record the command, result, and tested revision in your
existing learning notes. The CLI does not automatically know the Git revision.

Return to your original `fieldcheck-work` directory for day two. If you found
a missing file or instruction, fix it there and commit it; use a new clone to
verify a correction. Keep the recorded revision tied to the run you checked.

**Done:** the fresh clone installs, its tests pass, and its report gives
`8 / 4 / 0.25`. No existing environment or uncommitted file was needed.

**Hint:** an ignored file in the original working directory is absent from the
clone. Diagnose that difference before changing the calculation.

**Extension:** identify one limitation the lockfile does not solve.

## Day 2 route

Continue in the same `fieldcheck-work` project. The Day 2 deck opens the testing
continuation on slide 2, automation on 16, documentation on 25, packages on 31,
coding assistants on 37, and planning on 42. The lab briefs are slides 15, 24,
36, 41 and 49. Slides 50–53 are an optional contracts extension; the core course
closes on slides 54–55. Chapter markers orient the lesson; the labs below retain
their original durations and order.

## Lab 7 — Challenge your tests (35 minutes)

**Why:** Show which regression your test catches, rather than treating a green
suite as complete evidence of correctness.

**Starting point:** your repaired Day 1 project. If recovery is needed, copy
`checkpoints/day1/` into a new directory, preserve your earlier attempt and label
the result as checkpoint-based. Initialize and commit that copy using Lab 3's
instructions before later branch work; the checkpoint has no learner Git history.

**First action:** create `tests/test_report.py`. Use `fieldcheck.cli.main(argv)`:
it accepts a list of **strings** representing command-line arguments and
returns the application status. The list omits the program name. Convert a Path
to a string with `str(output)` when placing it in that list.
The separate [runtime demo](../workshop/demos/testing/README.md) demonstrates
`tmp_path`, JSON checks and controlled failures. Predict the expected report
before running your first test.

**File-test reference (Day 2 slides 6–8):** pytest supplies `tmp_path` as a
`pathlib.Path` for a fresh directory. `output = tmp_path / "report.json"` appends
a filename without creating a file. The program being tested writes it.
`text = output.read_text()` then reads a string; `result = json.loads(text)`
parses that JSON object into a Python dictionary. A field such as `result["jobs"]`
can then be checked against an independently expected value. JSON is stored
text, while the parsed dictionary is a Python object. Write Fieldcheck's own
arguments and assertions yourself.

1. **Write a report test (15 minutes).** Use `tmp_path` for a new output file.
   Call the CLI with `data/tiny.csv` and `--output`, check success, load the JSON
   with `json.loads`, and check total `8`, valid `4`, and mean approximately
   `0.25`. Write the assertions yourself. A file-existence check alone accepts
   many incorrect reports. Run `uv run --locked pytest tests/test_report.py -q`.
2. **Check a failure path (10 minutes).** Add a test using malformed input or
   `data/all_invalid.csv`. Check status `2` and that a fresh report was not
   created. A log message alone does not establish either outcome. Read the
   mocked-reader example and identify the name it replaces; a mock is optional
   for this lab because a small real file is sufficient.
3. **Challenge and restore (10 minutes).** Save the passing result. In
   `summarize`, deliberately change the count so it excludes valid zeros. Keep
   the numerical values and mean unchanged. Your report test must now fail on
   count `3` versus expected `4`. Record the assertion, restore the implementation
   and rerun the test and whole suite. An import or syntax error is not the
   intended detection. Do not commit the temporary defect.

**Done:** the same named report test passes, detects the counting regression,
then passes after restoration; a failure-path test also passes. Keep the
pass → intended failure → pass evidence in your existing notes.

**Hint:** compare the loaded report's values with your independent expectation.
Do not calculate the expected result by calling the function being tested.
Reference Fieldcheck tests are recovery material after a saved attempt.

**Extension:** verify that an existing report is preserved on a rejected request,
and that identical input/output paths cannot overwrite the input.

## Lab 8 — Run the same checks locally and in CI (30 minutes)

**Why:** A CI service should repeat the checks you can already run and debug locally.

**Starting point:** the repaired day-one project, including the report test from
Lab 7. All required work runs locally. See [CI-GUIDE.md](CI-GUIDE.md) for complete
GitHub and GitLab instructions and a side-by-side mapping.

1. Add the automation supports from the course materials, then open
   `scripts/check_project.py`. Identify the sequence: lint → format → tests →
   docs → build. These files enter the project now, rather than arriving with
   the Lab 1 script. Run both commands in your working project:

```sh
python ../course-2026/workshop/stage_project.py automation .
```

Then run the local checks:

```sh
uv run --locked python scripts/check_project.py
```

It runs Ruff checks, format checks, pytest with coverage, documentation generation,
and `uv build`. Expect `CHECKS PASSED`. Inspect `reports/tests.xml`,
`reports/coverage.xml`, `api-docs/index.html`, and `dist/`. If format checking
fails, run `uv run --locked ruff format .`, inspect the diff, then rerun. For an `I001`
import-order error, run `uv run --locked ruff check --select I --fix .` and inspect the
diff; formatting alone does not sort imports. Formatting is
expected as you add code; do not weaken a scientific assertion to obtain a pass.

2. Repeat the Lab 7 nonzero-count mutation. Rerun the same command: the report
   test must fail with 3 instead of 4. Fix that one edit and rerun to a pass.
   Record the first failed command, the error, and the repair.
3. Open both templates in the course materials:
   `workshop/templates/workflows/ci.yml` and
   `workshop/templates/gitlab/gitlab-ci.yml`. Find the same project command and
   identify the trigger, environment, job, and saved artifacts.
4. If hosting is ready, copy **one** template to its project destination and
   inspect its run: `.github/workflows/ci.yml` for GitHub or `.gitlab-ci.yml`
   for GitLab. The local pass/fail/pass evidence is sufficient for this lab.
5. **Check the installed distribution (Day 2 slide 23).** A build collects
   package files into a **wheel** (`.whl`), a distribution that an installer
   unpacks. The delivery checker installs it in a fresh environment and runs
   from outside your source folder. This can expose a missing packaged file or
   command entry point that source-tree tests did not detect. Run delivery locally:

```sh
uv run --locked python scripts/check_project.py --deliver
```

This repeats the checks, builds, and runs the installed wheel in a temporary
folder outside your source tree. It verifies total 8, valid 4, and mean 0.25,
then saves `reports/wheel.json`. Expected final line:
`CHECKS PASSED; installed wheel verified`. A failed run must not be reported as
a successful delivery merely because old output files still exist.

**Done:** a meaningful pass → fail → pass sequence, a verified wheel, and an
explanation of where the same command runs on either host. CI integrates changes
and checks them; delivery makes a checked artifact available; deployment puts
it into service. No hosted CI, Pages, or registry access is required.

**Hint:** the local checker prints each command before running it and stops on
its first failure. Run that individual command while diagnosing the cause.

**Extension:** use a separate copy to run a second interpreter with
`uv run --locked --python 3.14 python scripts/check_project.py`. Read the matrix
variants in the templates; do not change the class interpreter halfway through a lab.

## Lab 9 — Deliver a package and usable documentation (20 minutes)

**Why:** Document a usable interface, then check the artifact users install.
An editable installation can hide omissions from a built package.

**Starting point:** your passing Lab 8 pipeline. **First action:** open the
`ndvi_value` docstring in `src/fieldcheck/core.py` and compare it with the exercise
specification. Preserve the numerical implementation.

1. **Describe the interface (8 minutes).** Write your own NumPy-style Parameters,
   Returns and Raises sections. Explain units/ranges, quality codes, usable and
   missing outputs, and rejected inputs. Add a small independently checked
   example. The [runtime docstring](../workshop/demos/testing/runtime_report.py)
   demonstrates the structure; the Fieldcheck reference docstring is for
   recovery after your attempt.
2. **Rebuild and inspect (7 minutes).** Run:

```sh
uv run --locked python scripts/check_project.py --deliver
```

   Open `api-docs/index.html`, follow **Calculation API** to
   `fieldcheck.core.html`, and read the rendered function description. Expect
   `CHECKS PASSED; installed wheel verified` and `8 / 4 / 0.25` in
   `reports/wheel.json`. The checker runs the installed wheel outside the
   source tree. An old report is not evidence that the current command succeeded.
3. **Check usability (5 minutes).** Compare README's setup/run command, expected
   result and limitations with the actual installed result and API page. Correct
   discrepancies. Record the tested revision and wheel checksum using Lab 11's
   evidence commands; commit reviewed documentation/source before the final build.

To inspect individual operations, `uv build` creates the wheel and source
archive in `dist/`; `uv run --locked python scripts/build_docs.py` regenerates
local HTML. The builder uses `pydoc` to display docstrings. Sphinx with numpydoc
can interpret the section format more richly. Neither building a site nor
building a package publishes it.

**Done:** the rendered API explains the interface, the installed-wheel check
passes, and README matches the verified behavior. Keep the revision, artifact
checksum and command result with the documentation evidence.

**Extension:** read [CI-GUIDE.md](CI-GUIDE.md) and
[PUBLICATION.md](PUBLICATION.md). Identify the deployment trigger, checked
artifact, destination and authentication. Publication is optional, uses a
separately named/licensed project, and is outside this lab. The classroom
package remains private.

## Lab 10 — Audit an AI-style patch (25 minutes)

**Why:** Evaluate a proposed change against independent requirements and retain
the actual evidence for your review decision.

**Starting point:** your tested package and the exercise specification.
**First action:** add the review material from `fieldcheck-work`:

```sh
python ../course-2026/workshop/stage_project.py review .
```

The supplied `reviews/candidate.py` is authored defective teaching code, not a
transcript from a real assistant. The slides demonstrate the method on a
separate runtime-mean proposal; discover this candidate's problems yourself.

1. **Specify and challenge (13 minutes).** Before opening the candidate, choose
   at least three distinct cases from the measurement requirements and write
   down their expected outcomes. Inspect its public `candidate_ndvi(red, nir,
   quality)` interface, which accepts arrays/lists and returns an array. Create
   `reviews/test_my_review.py`, importing `candidate_ndvi` from its sibling
   `candidate` module. Write your own assertions, then run the file explicitly:

```sh
uv run --locked pytest reviews/test_my_review.py -q
```

   Keep the deliberately failing review checks outside ordinary `tests/`
   discovery. Relate each observed failure to a stated requirement. Seek three
   distinct violations; a syntax error or repeated instances of the same
   mistake are not three behavioral findings.
2. **Repair and review (8 minutes).** Make a justified repair manually or with
   an approved assistant. If using assistance, supply the interface, constraints,
   independent acceptance cases and exact check command. Inspect every changed
   file and rerun the review tests and `uv run --locked pytest -q` yourself.
   Record any remaining failure. Save your attempt before consulting a reference.
3. **Record (4 minutes).** Complete your own `assistance-record.md` using the
   course [template](templates/assistance-record.md). Include the proposed change,
   decision, three counterexamples, reviewed diff and actual command outcomes.
   State when you used the manual route; no live AI account is required.

**Done:** three requirement-linked findings, a justified and reviewed repair,
passing review checks and normal project tests, and an honest assistance record.

**Hint:** compare what the proposal preserves, excludes and rejects with the
specification. A convincing explanation or another model's agreement does not
replace an independently expected result.

**Extension:** examine input mutation, schema handling or a boundary your first
three cases did not cover.

## Lab 11 — Implement and deliver a bounded feature (45 minutes)

**Why:** Connect requirements, ownership, tests, implementation, documentation,
review and a verified delivered artifact.

**Starting point:** your working project without `--min-valid`.
**First action:** run `git switch -c feature/min-valid`. Create `board.md` with
To do, In progress and Done columns. Add three tasks: acceptance tests, CLI
implementation, documentation/delivery. Give each an owner (you), priority,
due date and observable completion condition. Record blockers and next actions.
A local file is sufficient; hosted boards can represent the same work.

**CLI reference (Day 2 slides 45–47):** the separate
[runtime option demo](../workshop/demos/interfaces/README.md) uses `--digits`
to choose displayed decimal places. `ArgumentParser()` creates the parser;
`add_argument` declares an option, `type=int` converts its string value, and
`default=1` supplies an omitted value. `parse_args(argv)` returns an object with
a named attribute such as `args.digits`.

Its successful call `main(["--digits", "2"], [60, 91, 120])` prints `90.33` and
returns `0`. Invalid integer text raises `SystemExit(2)` during parsing, so a
test captures it with `pytest.raises(SystemExit)` and checks `error.value.code`.
An application failure such as empty data instead returns `2`, so its test
checks the returned value. Validation happens before output. These are distinct
paths even though both failures appear as exit status `2` at the terminal.

**Request:** add `--min-valid N`, default `1`, with integer `N >= 1`. Before
writing a report, reject a summary with fewer than `N` valid observations.
Successful reports record the selected `N` as `parameters.min_valid`.
Keep the numerical calculation unchanged. This limits sample count; it does not
calculate statistical confidence.

| Case | Required behavior |
| --- | --- |
| Option omitted | Default `1`; preserve the previously valid run behavior |
| `tiny.csv`, `--min-valid 4` | Status `0`; report has `parameters.min_valid: 4` and `8 / 4 / 0.25` |
| `tiny.csv`, `--min-valid 5` | Status `2`; neither create nor overwrite a report |
| `0`, a negative value, or a non-integer such as `1.5` | Reject the argument with status `2` |

1. **Specify and test (10 minutes).** Create your own `tests/test_threshold.py`
   from the table. Use fresh output paths and also a pre-existing sentinel report
   for the preservation check. Run it before editing the CLI. Unknown-option
   failures are expected initially; invalid-argument cases alone cannot prove
   completion because an unknown option also exits `2`.
2. **Implement and review (20 minutes).** Work in `src/fieldcheck/cli.py`.
   Identify where arguments are parsed, where the summary becomes available,
   and where output is written. Decide how to validate `N` and enforce the
   threshold before changing the output. Use the distinction taught by the runtime CLI example: calling `main`
   directly returns a status for application errors, while argument-parser
   errors raise `SystemExit`. Write the appropriate kind of check for each path. Update help and README, run tests, inspect the diff and record
   self-review in `review.md` (or use a PR/MR if already available).
3. **Verify delivery (15 minutes).** Run the independent capstone check from
   the course materials directory:

```sh
python3 workshop/check_submission.py /absolute/path/to/fieldcheck-work --capstone
```

Expect **34 passed**. Commit the reviewed source, tests and documentation, check
`git status --short`, and build/verify that revision from your project:

```sh
uv run --locked python scripts/check_project.py --deliver
git rev-parse HEAD
uv run --locked python -c "import hashlib; from pathlib import Path; wheel = Path('dist/fieldcheck_workshop-0.1.0-py3-none-any.whl'); print(wheel.name); print(hashlib.sha256(wheel.read_bytes()).hexdigest())"
```

Keep the source revision, wheel filename and SHA-256 with the observed results.
The checksum identifies the exact built file; rebuilding may change it. If
review changes source, commit, rebuild and repeat the checks. Distinguish the
tested source revision from a later commit that merely records the evidence.

**Installed-wheel boundary checks:** after that successful build, run each
command separately with a new output filename:

```sh
uv run --isolated --no-project --with dist/fieldcheck_workshop-0.1.0-py3-none-any.whl fieldcheck data/tiny.csv --output reports/threshold4.json --min-valid 4
uv run --isolated --no-project --with dist/fieldcheck_workshop-0.1.0-py3-none-any.whl fieldcheck data/tiny.csv --output reports/threshold5.json --min-valid 5
```

Immediately inspect each exit status with `echo $?` (PowerShell:
`$LASTEXITCODE`). The first succeeds and records threshold `4`; the second exits
`2` and creates no new report. Also run the rejection using an existing report
and verify its contents are unchanged. The shared checker supplies the additional
installation check outside the source tree.

**Done:** your tasks have linked completion evidence; the default and both
threshold boundaries behave as specified; bad arguments are rejected; existing
reports survive rejection; the capstone checks pass. Retain your self-review,
tested revision, wheel checksum and installed-command results. Explain why the
feature preserves the specified measurement calculation.

**Hint:** use the existing argument parser and error-handling boundaries. Keep
the decision to reject a request ahead of its output side effects. The slides
and table state the contract; choose and implement the design yourself.

**Extension:** use an assistant for one bounded step and document what you kept,
changed or rejected. Keep the feature scope small.

## Your next-week commitment

Write one concrete change to your real research project: a minimal regression
test, a reproducible run command, or a check in CI. Name the owner and date, the result it
protects, and the evidence that will establish completion.

## Evidence to keep as you go

Use one `learning-notes.md` file or an existing lab notebook to record these
results. Link to the files, commits, or review discussion you already made;
this is a navigation aid, not eleven extra reports. Record whether you used a
hint or checkpoint so the notes describe what you actually verified.

| Lab | Evidence of completion |
| --- | --- |
| 1 | `review-notes.md`: reproducible run evidence and at least four prioritized bugs/engineering issues, each with a consequence and proposed improvement. |
| 2 | Extracted functions, passing baseline comparison and smoke test, and `README.md` with the new commands and known defects. |
| 3 | Reviewed README on `main`, with the PR/MR link or `review.md`. |
| 4 | Row helper reports count `6`; `examples/count.py` reports `2`; excluded-count log is outside JSON. |
| 5 | Scientific tests pass; tiny data give `8 / 4 / 0.25`; all-invalid input exits `2`. |
| 6 | Passing tests and the correct report from a fresh clone, with the tested source revision. |
| 7 | The same report test passes, detects the count mutation, then passes after repair. |
| 8 | Local checker stops on that regression; repaired delivery verifies the installed wheel. |
| 9 | Rebuilt API docs, a passing installed-wheel check, and README matching the checked result. |
| 10 | Three failing counterexamples, the reviewed repair, and `assistance-record.md`. |
| 11 | Installed wheel passes at `--min-valid 4`, fails at `--min-valid 5`, with revision and checksum. |

## Worked demonstrations and optional tool setup

The concepts below are taught in the course. Their separate tool installations
and extra practice are not prerequisites for the next lab. See
[REFERENCE-DEMONSTRATIONS.md](REFERENCE-DEMONSTRATIONS.md) for runnable examples
of rebase, clone/fork and host CLIs, PuDB, file logging, fixture cleanup,
MagicMock, sorting-test quality, and project boards.
