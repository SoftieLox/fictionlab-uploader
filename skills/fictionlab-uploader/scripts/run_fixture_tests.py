#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    validator = root / "validate_scenario.py"
    cases = [
        ("valid-minimal.json", 0),
        ("valid-custom-lore-type.json", 0),
        ("invalid-duplicate-lore.json", 1),
    ]
    failures = []
    for name, expected in cases:
        result = subprocess.run(
            [sys.executable, str(validator), str(root / "fixtures" / name)],
            capture_output=True,
            text=True,
            check=False,
        )
        print(f"{name}: exit={result.returncode}")
        if result.returncode != expected:
            failures.append(name)
            print(result.stdout)
            print(result.stderr)
    if failures:
        print("FAILED: " + ", ".join(failures))
        return 1
    print(f"PASS: {len(cases)} fixtures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
