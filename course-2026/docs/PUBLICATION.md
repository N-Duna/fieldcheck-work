# From local delivery to publication

Teaching outcome: understand how a checked distribution becomes a release.
The required lab verifies the wheel locally with `check_project.py --deliver`.
The following commands and templates are for a **separate release project**;
no upload is needed to complete this course.

## Prepare a release

Choose a unique distribution name, a new version, appropriate license, ownership,
and README. Confirm what data/code may be distributed. The workshop's
`Private :: Do Not Upload` classifier deliberately prevents public PyPI upload;
keep it in the teaching copies. In a separately authorized release project,
replace the workshop metadata, remove that guard deliberately, and update the
wheel path in `check_project.py` to the chosen name/version.

Build once, test that wheel, then publish those exact files. Record the version,
source revision, tests, and artifact checksum. A version bump is a new release;
do not overwrite or silently replace a previously published version.

## Manual route: TestPyPI rehearsal

The standard tools from the original course still apply. These are shell
commands for the separate release project, after installing `build` and `twine`:

```sh
python -m build
python -m twine check dist/*
python -m twine upload --repository testpypi dist/*
```

Use TestPyPI credentials from an appropriate credential store, not source files.
TestPyPI and PyPI are separate services. For a real PyPI release, the corresponding
upload is `python -m twine upload dist/*`. `uv build` and `uv publish` provide the
same build/upload roles in the course toolchain; Twine is not needed by the local
classroom pipeline. Clear or choose the new release's distribution files so an
old `dist/` directory is not accidentally uploaded too.

After a TestPyPI upload, verify the uploaded package in a fresh environment:
install its known runtime dependencies from their normal trusted index, then
install the **exact release name/version** from TestPyPI with `--no-deps`, and
run the CLI on the eight-row input. This avoids treating TestPyPI as a complete
mirror of the runtime dependencies. For example, replacing `YOUR_NAME` and
`YOUR_VERSION`:

```sh
python -m venv release-check
# Use release-check/bin/python (Windows: release-check/Scripts/python.exe):
release-check/bin/python -m pip install numpy
release-check/bin/python -m pip install --no-deps --index-url https://test.pypi.org/simple/ YOUR_NAME==YOUR_VERSION
```

Run from outside the source tree using the environment's `fieldcheck` entry
point (or the new project's entry point). Verify the report with the supplied
`check_report.py`, as in local delivery. A successful upload alone is not enough.

## GitHub: release event and trusted publishing

`workshop/templates/workflows/testpypi.yml` is a complete teaching adapter:

1. Adapt it for the separate release project and copy it into `.github/workflows/`.
2. Configure a TestPyPI trusted publisher for the actual repository, workflow
   filename, and `testpypi` environment. Configure any release approval gate there.
3. Set `PUBLISH_TESTPYPI=true` only when you intend to upload. A published GitHub
   release triggers the job; the job checks/builds/verifies before `uv publish`.
4. `id-token: write` lets the job obtain an identity token. The index exchanges
   that identity for short-lived publishing authority; no long-lived PyPI token
   needs to be committed. Trust configuration must match the actual job.
5. Test the downloaded release as above. For real PyPI, configure its own trusted
   publisher and upload destination; do not treat a TestPyPI setup as PyPI approval.

## GitLab: a tagged internal package release

Append `workshop/templates/gitlab/registry-job.yml` to the full pipeline in a
separate release project. Set `PUBLISH_PACKAGE=true` when intended. A tag starts
the checking pipeline; the publishing job runs after checks and verifies the
wheel again before uploading it to the **project's GitLab PyPI registry**.
It uses the CI job token through environment variables. Do not print the token
or put it in committed URLs. Readers need access to that registry to install.

This example uses a different destination from public PyPI. For public PyPI
from GitLab, follow PyPI's supported trusted-publisher configuration for the
actual GitLab host; self-managed installations may need a different credentials
strategy. Do not assume GitHub's identity setup can be copied unchanged.

## Scope of verification

The course validates local checking, building, and installed-wheel behavior.
Templates are inspected against primary documentation; they have not been used
to publish a package, deploy Pages, or run an organization's hosted pipelines.
A real release requires checking its own name, version, permissions, runner,
index identity, and install result.
