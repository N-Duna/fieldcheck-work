# Short demonstrations supporting the core lessons

These examples restore the original course's topics without introducing another
large project. Demonstrate their purpose, show one outcome, then return to the
main lab. Basic Python, the scalar data example, and local Git are sufficient.

## Clone, fork, history, and host CLIs

`git clone REPOSITORY_URL` creates a new local working copy with history. Replace
the placeholder with the repository's actual clone URL. A fork is a hosted copy
under your account/group, useful when you lack permission to push to the original.
A branch is a named line of work in one repository. A fork is not required when
the training repository already permits your topic branches.

Inspect a project with `git log --oneline -5`, `git show HEAD`, and `git status`.
A commit message explains what changed and why. For a longer message, `git commit`
opens the configured editor; multiple `-m` options also create separate paragraphs.
Commit coherent changes, including multiple files when they belong together.

GitHub CLI: after installing `gh`, `gh auth login` sets up authentication;
`gh repo clone OWNER/REPO` clones and `gh pr create` proposes a review. GitLab's
CLI is `glab` (`glab auth login`, `glab repo clone`, `glab mr create`). These are
alternatives to the taught web UI; ordinary Git commands work with either host.
An authentication helper does not remove the need for repository permissions.

## Rebase: a disposable local example

Use a **new empty folder**, not your exercise repository. Configure your own Git
identity first if needed. Create `README.md` containing `initial`, then:

```sh
git init -b main
git add README.md
git commit -m "Initial file"
git switch -c topic
```

Create `notes.txt` containing `topic work`, then:

```sh
git add notes.txt
git commit -m "Add topic notes"
git switch main
```

Create `other.txt` containing `main work`, then:

```sh
git add other.txt
git commit -m "Add main work"
git switch topic
git log --oneline --graph --all
git rebase main
git log --oneline --graph --all
```

Before: main and topic diverge. After: the topic commit is replayed after the
new main commit, with a new ID. The file contents remain. This is different
from merging, which preserves the existing commits and may create a merge commit.
If a conflict occurs, resolve it, `git add` the file, and `git rebase --continue`;
`git rebase --abort` returns to the pre-rebase state. Use rebase only on your
unpublished work in this demonstration. The main classroom workflow uses merge
for shared reviewed changes; it does not require history rewriting or force pushes.

## Debugger and logging

Slides 70–76 use the [independent runtime-report demo](../workshop/demos/debugging/README.md).
Run its commands from `course-2026/workshop/demos/debugging` with Python 3.12.
No third-party packages are required. `python runtime_bug.py` reports 0.9 minutes
for an independently expected 1.5 minutes. `python runtime_bug.py --debug`
pauses at `breakpoint()`; use `p`, `n`, `s`, `l`, `c` and `q` at the `(Pdb)`
prompt. The supplied transcript records the actual intermediate values. Repair
a disposable copy, rerun, then let learners investigate Fieldcheck in Lab 4.

`python logging_report.py > report.json` puts JSON on stdout and an INFO event
on stderr. The shell's `>` saves stdout to the report file; the diagnostic
remains in the terminal. Run with `--verbose` to include DEBUG detail, or
`--log-file run.log` to append events to a log file. These are the demo's own
options. Each command starts a fresh program and configures logging once.
The demo README gives exact output and explains the five levels, thresholds,
module loggers, formatting and file append behavior. Lab 4 uses the CLI's
existing logger to record valid and excluded counts; it does not require
implementing file logging.

PuDB remains an optional terminal visual debugger. From the same demo folder,
`uv run --with pudb python -m pudb runtime_bug.py` provides a view of source,
stack and variables. It can download packages and is outside the locked
workshop environment. The older `examples/logging_demo.py` also remains an
optional file-logging example in package stages; run it from a package root
with `uv run --locked python examples/logging_demo.py`. Neither optional
demonstration is an additional required lab.

## Testing, documentation and review: the runtime example

Use [workshop/demos/testing](../workshop/demos/testing/README.md) for the
projected demonstrations on Day 1 slides 79–86 and throughout Day 2. Its README gives
complete commands using the existing Python 3.12 workshop environment.
Run the 14-test suite and `replay_tdd.py`: red produces the missing-exception
failure; green and refactor each pass the same two checks. The documented mean
also runs as a doctest. Learners transfer these methods to Fieldcheck themselves.

The examples include three parametrized known means, function-scoped fixtures,
`yield` cleanup, a fresh JSON report, a mocked reader failure and a real-file
integration test. Patch the name consumed by the caller, then assert observable
behavior. A mock does not verify a real service. Normal teardown closes the
resource after an assertion failure; abrupt process termination is a different case.

For sorting, `[1, 2, 2]` has the same length and ascending order as the correct
`[1, 1, 2]`, but it changes the observations. Check `Counter` equality as well
as order. The fixed random sample is reproducible in the checked environment;
a seed alone does not establish scientific correctness or cross-version identity.
Stochastic checks need justified distribution properties, tolerances and sample
sizes, rather than unexplained probabilistic pass/fail behavior.

The optional weak-coverage command explicitly runs `weak_coverage_check.py`:
its type-only assertion passes with 100% statement coverage while the conversion
returns `0.9` instead of `1.5`. This file is outside ordinary test discovery.
The authored `proposal_example.py` truncates a fractional mean and illustrates
independent review before the Fieldcheck candidate exercise. Run
`review_proposal_check.py` explicitly: the fractional case fails while the empty
case passes. It is intentionally excluded from ordinary test discovery.
`runtime_cli.py jobs.txt out.json` is the complete README example, using the
prepared Python interpreter; it writes three jobs and a 90-second mean. The optional
contract example distinguishes a false guarantee from wrong implementation;
the direct counterexample ran, but a CrossHair search was not performed.

Older Fieldcheck tests in `examples/` remain available for instructor debrief
or recovery after a saved learner attempt. Do not copy them into the required
workbook steps or project their answers before the exercise.

## Project boards

For the capstone, write three cards locally in `board.md`: threshold tests,
implementation, delivery checks. Each has an owner, priority, due date, and completion
condition. Move cards from To do to In progress to Done; link review evidence.

GitHub: open Projects, create a project with a Board view, add the three issues,
set their Status and assignees, and link the PRs. GitLab: create the three issues,
open the project's issue board, and use Open/In progress/Closed lists or labels
as appropriate to that instance. Link the MR from the issue. Both platforms
retain a relationship between work planning and the reviewed code change.
The board's purpose is visible ownership and limited simultaneous work, not
administrative overhead or a new mandatory account.

## Prerequisites for the lab interfaces

[The interface demonstrations](../workshop/demos/interfaces/README.md) give
complete runnable dictionary and CLI examples. Day 1 slide 34 teaches returning
a dictionary and retrieving a named field. Day 2 slides 45–47 teach a separate
`--digits` option: argument strings, type/default conversion, the parsed args
attribute, a successful result and two error mechanisms. Four tests check the
default, selected precision, parser exception and returned application error.
These examples do not implement Fieldcheck's summary or `--min-valid` feature.

Day 2 slide 6 separates Path joining, file creation by the program, reading text
and parsing JSON into a dictionary; the following report test shows the complete
context. The sorting demonstration uses an ordinary index loop to compare
adjacent values, followed by a Counter comparison for duplicate counts.
