#!/usr/bin/env python3
import json
import sys
from pathlib import Path

from validate_scenario import validate


def main():
    if len(sys.argv) != 2:
        print("Usage: qa_report.py <scenario.json>", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 1
    if not isinstance(data, dict):
        print("ERROR: scenario root must be an object")
        return 1
    errors, warnings = validate(data)
    lore = data.get("lore", [])
    report = {
        "status": "blocked" if errors else ("review" if warnings else "ready"),
        "action": data.get("action", "draft"),
        "title": {
            "value": data.get("title"),
            "characters": len(data.get("title", "")),
            "limit": 35,
        },
        "description": {
            "characters": len(data.get("description", "")),
            "range": [50, 250],
        },
        "backstory": {
            "characters": len(data.get("backstory", "")),
            "minimum": 150,
        },
        "tags": len(data.get("tags", [])),
        "greetings": len(data.get("greetings", [])),
        "lore": {
            "total": len(lore),
            "characters": sum(
                1
                for item in lore
                if isinstance(item, dict) and item.get("type", "").casefold() == "character"
            ),
        },
        "cover_image": bool(data.get("cover_image")),
        "undecided_settings": sorted(
            key for key, value in data.get("settings", {}).items() if value is None
        ),
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
