#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def strings(value):
    return {item.casefold() for item in value if isinstance(item, str)}


def main():
    if len(sys.argv) != 2:
        print("Usage: check_ui_contract.py <observed-controls.json>", file=sys.stderr)
        return 2
    root = Path(__file__).resolve().parent.parent
    expected = json.loads((root / "references" / "ui-contract.json").read_text(encoding="utf-8"))
    observed = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if not isinstance(observed, dict):
        print("ERROR: observed root must be an object")
        return 1
    missing = {}
    extra = {}
    for section, required in expected.items():
        wanted = strings(required)
        found = strings(observed.get(section, []))
        if wanted - found:
            missing[section] = sorted(wanted - found)
        if found - wanted:
            extra[section] = sorted(found - wanted)
    print(json.dumps({"missing": missing, "extra": extra}, indent=2))
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
