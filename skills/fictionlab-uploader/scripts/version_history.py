#!/usr/bin/env python3
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


def valid_json(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("scenario root must be an object")
    return data


def snapshot(source, history):
    data = valid_json(source)
    history.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True).encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()[:12]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    target = history / f"{stamp}-{digest}.json"
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(target)


def list_versions(history):
    for path in sorted(history.glob("*.json"), reverse=True):
        print(path)


def restore(source, output):
    valid_json(source)
    if output.exists():
        raise FileExistsError(f"refusing to overwrite: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, output)
    print(output)


def main():
    try:
        command = sys.argv[1]
        if command == "snapshot" and len(sys.argv) == 4:
            snapshot(Path(sys.argv[2]), Path(sys.argv[3]))
        elif command == "list" and len(sys.argv) == 3:
            list_versions(Path(sys.argv[2]))
        elif command == "restore" and len(sys.argv) == 4:
            restore(Path(sys.argv[2]), Path(sys.argv[3]))
        else:
            raise ValueError(
                "Usage: version_history.py snapshot <scenario.json> <history-dir> | "
                "list <history-dir> | restore <snapshot.json> <output.json>"
            )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
