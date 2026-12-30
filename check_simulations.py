"""Run each model's tests in isolation and verify its CSV entrypoint."""
import csv
import io
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run(args, directory):
    result = subprocess.run(
        [sys.executable, *args], cwd=directory, capture_output=True,
        text=True, timeout=60, check=False,
    )
    if result.returncode:
        raise RuntimeError(f"{directory.relative_to(ROOT)}: {result.stdout}\n{result.stderr}")
    return result.stdout


def validate_csv(output):
    rows = list(csv.reader(io.StringIO(output), strict=True))
    if len(rows) < 2 or not rows[0] or any(not field.strip() for field in rows[0]):
        raise ValueError("CSV must contain a nonempty header and at least one row")
    width = len(rows[0])
    if len(set(rows[0])) != width or any(len(row) != width for row in rows):
        raise ValueError("CSV must have unique headers and consistent row widths")


def main():
    directories = sorted({p.parent for p in ROOT.glob("*/simulations/*/simulation.py")})
    tests = {p.parent for p in ROOT.glob("*/simulations/*/test_simulation.py")}
    if not directories or set(directories) != tests:
        raise RuntimeError("Each standalone simulation must have a companion test file")
    for path in directories:
        run(["-m", "unittest", "-v"], path)
        validate_csv(run(["simulation.py"], path))
        print(f"PASS {path.relative_to(ROOT)}")
    if (ROOT / "chemistry" / "test_kb.py").is_file():
        run(["-m", "unittest", "-v"], ROOT / "chemistry")
        print("PASS chemistry knowledge-base tests")
    print(f"All {len(directories)} standalone simulations passed.")


if __name__ == "__main__":
    main()
