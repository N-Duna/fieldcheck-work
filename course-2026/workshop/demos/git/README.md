# Runtime-report demonstration for slides 43–59

This separate example teaches Git without supplying the Fieldcheck README
improvement assigned in Lab 3. It uses only the Python standard library.
Learners continue working in their own `fieldcheck-work` project for the lab.

Copy this directory to a disposable working folder outside the course
repository before creating history. Run `python runtime_demo.py` (or `python3`):

```text
Mean runtime: 90 seconds (3 jobs).
```

The three job durations are 60, 90, and 120 seconds. Their mean is 90 seconds;
the batch total is 270 seconds. The supplied `run-notes.md` deliberately omits
both the units and the meaning of its number.

Slide 53 pauses at an earlier draft: changing `Runtime: 90` to
`Runtime: 90 seconds` supplies the unit but still leaves the statistic unnamed.
The reviewer checks the arithmetic and requests that the author identify the
mean per job. The revised line is `Mean runtime: 90 seconds (3 jobs).`;
the reviewer checks it again. Slide 47 and the staging walkthrough below use
this completed edit. The example review comment is teaching material, not a
record of a hosted review.

## Show the edit, staging area, and branch

In the disposable copy, initialize history and commit its initial files:

```sh
git init -b main
git add .
git diff --staged
git commit -m "Save runtime demonstration"
git switch -c clarify-runtime
```

Edit `run-notes.md` to say `Mean runtime: 90 seconds (3 jobs).`, then:

```sh
git diff -- run-notes.md
git add run-notes.md
git diff -- run-notes.md
git diff --staged
git commit -m "Clarify runtime units and statistic"
git diff main...clarify-runtime
```

The second working-tree diff is empty because the new content is staged.
The staged diff still shows the edit. Review the claim against the program
and its output, then demonstrate the local merge:

```sh
git switch main
git merge clarify-runtime
python runtime_demo.py
git log --oneline
git show HEAD
```

Since `main` has not advanced independently, this merge can fast-forward.
The letters in the slides' history diagrams are schematic labels, not literal
commit IDs to enter at a terminal.

## Reproduce the conflict on slides 56–57

Start in a **fresh disposable copy** of this directory, with the original
`Runtime: 90` line. Initialize and commit it as above. Create `clarify-runtime`,
change that line to `Mean runtime: 90.`, and commit the change. Switch to `main`,
change its line to `Runtime: 90 seconds.`, and commit that change. Then run:

```sh
git merge clarify-runtime
git status
```

With Git's default conflict style, `run-notes.md` contains:

```text
<<<<<<< HEAD
Runtime: 90 seconds.
=======
Mean runtime: 90.
>>>>>>> clarify-runtime
```

Both edits have a useful intent. Check the calculation and replace the entire
conflict block with `Mean runtime: 90 seconds (3 jobs).`, then:

```sh
python runtime_demo.py
git diff --check
git add run-notes.md
git diff --staged
git commit
```

`git diff --check` catches leftover markers and whitespace errors; comparing
the prose with the program checks meaning. To demonstrate cancellation instead,
use `git merge --abort` while the conflict is still unresolved. Start the merge
with clean working files. No account, network, or second participant is needed.
