#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: root must be an object")
    return data


def lore_map(items):
    result = {}
    for item in items or []:
        if isinstance(item, dict):
            result[(item.get("type"), item.get("name"))] = item
    return result


def main():
    if len(sys.argv) != 3:
        print("Usage: diff_scenario.py <current.json> <proposed.json>", file=sys.stderr)
        return 2
    try:
        current, proposed = load(sys.argv[1]), load(sys.argv[2])
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 1

    changed = []
    for key in (
        "title",
        "description",
        "language",
        "tags",
        "backstory",
        "greetings",
        "custom_instructions",
        "cover_image",
        "settings",
        "action",
    ):
        if current.get(key) != proposed.get(key):
            changed.append({"field": key, "before": current.get(key), "after": proposed.get(key)})

    old_lore, new_lore = lore_map(current.get("lore")), lore_map(proposed.get("lore"))
    lore = {
        "added": [list(key) for key in new_lore.keys() - old_lore.keys()],
        "removed": [list(key) for key in old_lore.keys() - new_lore.keys()],
        "updated": [
            list(key)
            for key in old_lore.keys() & new_lore.keys()
            if old_lore[key] != new_lore[key]
        ],
    }
    print(json.dumps({"changed_fields": changed, "lore": lore}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
