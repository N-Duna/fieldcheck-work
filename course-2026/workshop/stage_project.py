"""Add the support files for a workshop stage without replacing learner work."""

import argparse
import shutil
from pathlib import Path

WORKSHOP = Path(__file__).resolve().parent


def stage_project(stage, destination):
    """Preflight conflicts, copy new support files, and archive the Lab 1 script."""
    destination = Path(destination).resolve()
    if not destination.is_dir():
        raise ValueError("Destination must be your existing working directory.")
    if not (destination / "data/tiny.csv").is_file():
        raise ValueError("Expected data/tiny.csv in the working directory.")
    source = WORKSHOP / "scaffolds" / stage
    copies = [
        (p, destination / p.relative_to(source))
        for p in sorted(source.rglob("*"))
        if p.is_file()
    ]
    moves = []
    if stage == "package":
        script = destination / "analysis.py"
        archived = destination / "archive/analysis.py"
        if script.is_file():
            moves.append((script, archived))
        elif not archived.is_file():
            raise ValueError("Start from your Lab 1 copy containing analysis.py.")
        report = destination / "report.json"
        if report.is_file():
            moves.append((report, destination / "archive/baseline.json"))
    elif not (destination / "pyproject.toml").is_file():
        raise ValueError("Complete the package stage before adding day-two supports.")

    conflicts = []
    for original, target in copies + moves:
        if target.exists() and (
            not target.is_file() or target.read_bytes() != original.read_bytes()
        ):
            conflicts.append(str(target.relative_to(destination)))
        for parent in target.parents:
            if parent == destination:
                break
            if parent.exists() and not parent.is_dir():
                conflicts.append(str(parent.relative_to(destination)))
    if conflicts:
        raise ValueError(
            "No files changed. Existing work conflicts with this scaffold: "
            + ", ".join(sorted(set(conflicts)))
            + ". Do not rerun a stage after editing its files; compare them manually."
        )
    for original, target in copies:
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            shutil.copy2(original, target)
    for original, target in moves:
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            shutil.copy2(original, target)
        original.unlink()
    return len(copies)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("package", "automation", "review"))
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        count = stage_project(args.stage, args.destination)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(
        f"{args.stage}: {count} support files available; existing learner files preserved."
    )
    if args.stage == "package":
        print(
            "Original script: archive/analysis.py. Complete the two functions in src/fieldcheck/core.py (Lab 2)."
        )


if __name__ == "__main__":
    main()
