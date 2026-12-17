"""Check a participant copy against independent, hand-worked scientific cases.

Run with the Python standard library; uv supplies the selected project's locked
environment. The participant's own tests and the instructor solution are not
used as an oracle. This is a teaching aid, not a sandbox for untrusted code.
"""

import argparse
import os
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="path to your working project")
    parser.add_argument(
        "--capstone", action="store_true", help="also check the --min-valid feature"
    )
    args = parser.parse_args()
    project = args.project.resolve()
    if (project / "analysis.py").is_file() and not (
        project / "pyproject.toml"
    ).is_file():
        parser.error(
            "This is the Lab 1 script. Complete the Lab 2 extraction before checking a package."
        )
    for name in ("pyproject.toml", "uv.lock", "src/fieldcheck/core.py"):
        if not (project / name).is_file():
            parser.error(f"not a workshop project: missing {project / name}")
    uv = shutil.which("uv")
    if uv is None:
        parser.error("install uv and put it on PATH before running this checker")
    tests = Path(__file__).resolve().parent / "acceptance"
    selected = [tests / "test_scientific_contract.py"]
    if args.capstone:
        selected.append(tests / "test_capstone.py")
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    env.pop("PYTEST_ADDOPTS", None)
    env.pop("PYTEST_PLUGINS", None)
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    command = [
        uv,
        "run",
        "--locked",
        "--project",
        str(project),
        "python",
        "-I",
        "-m",
        "pytest",
        "-c",
        str(tests / "pytest.ini"),
        "--import-mode=importlib",
        "-p",
        "no:cacheprovider",
        "-q",
        *map(str, selected),
    ]
    print(f"Checking project: {project}", flush=True)
    print("Expected tiny result: total=8, valid=4, mean=0.25", flush=True)
    return subprocess.run(command, cwd=project, env=env, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
