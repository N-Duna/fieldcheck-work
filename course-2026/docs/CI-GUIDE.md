# One checking path: local, GitHub, GitLab

These commands apply from Lab 8 onward. First add `scaffolds/automation/` to
your working project with the stage command in the workbook. The Lab 1 starting
script and the day-one recovery checkpoint do not contain these scripts yet.

Run from your working project, beside `pyproject.toml`. Finish the day-one
repairs first. Use Python 3.12 for the class. No Git hosting, container engine,
credentials, or publishing account is needed for the local route.

```sh
uv run --locked python scripts/check_project.py
uv run --locked python scripts/check_project.py --deliver
```

The first command runs Ruff linting and formatting checks, pytest with coverage,
the documentation build, and `uv build`. It stops on the first failed command.
The second repeats those gates, then installs the new wheel in an isolated
environment, runs it from a temporary directory outside the source tree, and
checks the known report. It prints `CHECKS PASSED; installed wheel verified` only
after all steps succeed. The numerical answer must be total 8, valid 4, mean 0.25.
The Lab 2 extracted package may pass its deliberately weak smoke test but fails delivery until
its numerical defects are repaired. A passing setup test is not scientific validation.

| Output | Meaning |
| --- | --- |
| `reports/tests.xml` | Test results, also readable by CI services. |
| `reports/coverage.xml` | Executed-line coverage in Cobertura format. |
| `api-docs/index.html` | Local documentation landing page; open it in a browser. |
| `dist/` | Built source distribution and wheel. |
| `reports/wheel.json` | Verified installed-wheel report, copied here after delivery succeeds. |

Old output files may remain after a later failed run. Use the current command's
exit status and log, not the existence of an old report, as evidence. First use
can download the build backend, interpreter, and dependencies. For an offline
class, pre-stage those caches as well as the ordinary project environment.

## Translate to a hosting service

Paths below are **inside your working project**, not the outer course repository.
Copy templates using your editor or file manager. All commands and paths are
listed in the templates; no rewriting of tests or numerical code is needed.

| Concern | Local | GitHub | GitLab |
| --- | --- | --- | --- |
| Start | Run command | Push or PR event | Push or MR event |
| Configuration | `scripts/check_project.py` | `.github/workflows/ci.yml` | `.gitlab-ci.yml` |
| Execute | Your terminal | Runner, job, `steps` | Runner, stage, job, `script` |
| Review | Diff and `review.md` | Pull request; base/compare | Merge request; target/source |
| Checks | `check_project.py` | Same command | Same command |
| Delivery | Add `--deliver` | `delivery.yml`, manual dispatch | `delivery` job, manual gate on default branch |
| Evidence | Local output folders | Run artifacts | Job artifacts and test report |

### GitHub

1. Follow workbook Lab 3 for repository setup. Copy
   `workshop/templates/workflows/ci.yml` to `.github/workflows/ci.yml`.
2. Commit and push. Open **Actions → checks → run → test**. Expand the command
   step to see the same output as your local run. Download `check-results`
   from the successful run's artifacts.
3. Copy `delivery.yml` to `.github/workflows/delivery.yml`, review, and merge it
   to `main`. Open **Actions → delivery → Run workflow**. Download `checked-wheel`
   after success; it contains the distributions, verified report, and docs.
4. If the job fails, fix the first failed command locally and push the repair.
   Branch protection can require the checks and review before merging.

### GitLab

1. Use the same Git branch workflow. Choose **Merge requests → New merge request**;
   source is your topic branch, target is `main`. Push fixes to the same MR.
2. Copy `workshop/templates/gitlab/gitlab-ci.yml` to `.gitlab-ci.yml`. The runner
   must support the supplied container image; check availability with the
   instructor before class. Validate the configuration in GitLab's pipeline editor.
3. Commit and push. Open **Build → Pipelines** and the `checks` job (menu wording
   can vary with self-managed versions). Inspect the log, test report, and artifacts.
4. On the default branch, the `delivery` job is a manual gate. A pipeline marked
   **blocked** here is waiting for that gate, not reporting a failed scientific
   check. Start the job to run `--deliver`, then download its artifacts. Failure
   of this required job prevents a successful complete pipeline.
5. The template avoids duplicate push and MR pipelines for an open MR. Both
   hosting services still require real runner access; local validation cannot
   establish an organization's permissions or runner configuration.

GitHub and GitLab use different YAML and review UI. They execute the same project
script and preserve the same output formats. Read the local command before
reading the surrounding host configuration.

## Version matrices and coverage

A matrix is one job repeated for several interpreters. The supplied compatibility
variants cover the project's declared Python range, 3.12–3.15. The normal class
uses only 3.12; teach what the matrix means without asking every learner to
install four interpreters.

- GitHub: copy `workshop/templates/workflows/compatibility.yml` as an additional
  workflow. Its matrix selects the interpreter and gives artifacts distinct names.
- GitLab: use `workshop/templates/gitlab/compatibility.yml` **instead of** the
  standard configuration. Its `parallel: matrix` produces the interpreter jobs.
- Local: in a separate project copy, run
  `uv run --locked --python 3.14 python scripts/check_project.py`.
  The script keeps that interpreter for its subprocesses. Return to 3.12 for
  the class. The selected interpreter/dependencies may need downloading.

Coveralls and similar services collect coverage from CI and can show a badge;
the local coverage report teaches the same measurement without an account.
Coverage is execution evidence, not a correctness score. The course uses Ruff
for the linting role previously demonstrated with Pylama. Neither requires
publishing project data to an external reporting service.

## Documentation deployment

The local build is the required part of the exercise. The following adapters
show how to automate publishing that output; they are not installed by default.

- GitHub: copy `workflows/pages.yml`, enable **Settings → Pages → GitHub Actions**,
  and set repository variable `PUBLISH_DOCS=true` when publication is intended.
  The job checks the project, uploads `api-docs`, and deploys to Pages with
  `pages: write` and `id-token: write`. Review/pin the versioned Pages actions
  before using the teaching example for a real deployment.
- GitLab 17.10+: append `gitlab/pages-job.yml` to the full configuration, ensure
  Pages is available, and set `PUBLISH_DOCS=true`. `pages.publish: api-docs`
  selects the directory, which includes the required `index.html`.
- Read the deployment's displayed URL instead of guessing a URL from the
  repository name; access rules and self-managed domains vary.

The default pipeline stores docs as downloadable artifacts even without Pages.
Sphinx and pdoc can replace the standard-library builder when a project needs
cross-references and a richer user guide; the build → check → publish path stays
the same.
