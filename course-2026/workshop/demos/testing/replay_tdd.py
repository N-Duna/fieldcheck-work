"""Replay an intentional red/green/refactor sequence in temporary directories."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STAGES = {
    "red": """def mean_seconds(seconds):
    if not seconds:
        return 0.0
    return sum(seconds) / len(seconds)
""",
    "green": """def mean_seconds(seconds):
    if not seconds:
        raise ValueError("No job times")
    return sum(seconds) / len(seconds)
""",
    "refactor": """def mean_seconds(seconds):
    if not seconds:
        raise ValueError("No job times")
    total_s = sum(seconds)
    return total_s / len(seconds)
""",
}


def main():
    for stage, source in STAGES.items():
        with tempfile.TemporaryDirectory(prefix=f"runtime-{stage}-") as folder:
            target = Path(folder)
            (target / "runtime_report.py").write_text(source)
            shutil.copy2(Path(__file__).with_name("test_runtime.py"), target)
            print(f"\nSTAGE: {stage}", flush=True)
            result = subprocess.run(
                [sys.executable, "-m", "pytest", "test_runtime.py", "-q"], cwd=target
            )
            expected = 1 if stage == "red" else 0
            if result.returncode != expected:
                raise RuntimeError(
                    f"{stage}: unexpected pytest exit {result.returncode}"
                )
    print("\nReplay verified: expected red, then green, then refactor.")


if __name__ == "__main__":
    main()
