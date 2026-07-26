#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

ID_PATTERN = re.compile(r"^[A-Z][A-Z0-9-]{1,39}$")


def main():
    if len(sys.argv) != 2:
        print("Usage: validate_runtime.py <runtime.json>", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 1
    errors, warnings = [], []
    if not isinstance(data, dict):
        print("ERROR: runtime root must be an object")
        return 1

    rules = data.get("rules", [])
    if not isinstance(rules, list) or not rules:
        errors.append("rules must be a non-empty array")
        rules = []
    seen = set()
    priorities = {}
    for index, rule in enumerate(rules, 1):
        prefix = f"rules[{index}]"
        if not isinstance(rule, dict):
            errors.append(f"{prefix} must be an object")
            continue
        rule_id = rule.get("id")
        if not isinstance(rule_id, str) or not ID_PATTERN.match(rule_id):
            errors.append(f"{prefix}.id must be uppercase hyphen-case")
        elif rule_id in seen:
            errors.append(f"duplicate rule id: {rule_id}")
        else:
            seen.add(rule_id)
        priority = rule.get("priority")
        if not isinstance(priority, int) or not 1 <= priority <= 100:
            errors.append(f"{prefix}.priority must be an integer from 1 to 100")
        else:
            priorities.setdefault(priority, []).append(rule_id)
        for field in ("scope", "trigger", "action"):
            if not isinstance(rule.get(field), str) or not rule[field].strip():
                errors.append(f"{prefix}.{field} is required")
        action = rule.get("action", "")
        if isinstance(action, str) and len(action) > 500:
            warnings.append(f"{prefix}.action is long ({len(action)} characters); compress it")

    state_names = set()
    for index, item in enumerate(data.get("state", []), 1):
        if not isinstance(item, dict) or not isinstance(item.get("name"), str):
            errors.append(f"state[{index}].name is required")
            continue
        if item["name"] in state_names:
            errors.append(f"duplicate state name: {item['name']}")
        state_names.add(item["name"])
        if item.get("type") == "integer":
            values = (item.get("minimum"), item.get("maximum"), item.get("initial"))
            if not all(isinstance(value, int) for value in values):
                errors.append(f"state[{index}] integer bounds and initial are required")
            elif not values[0] <= values[2] <= values[1]:
                errors.append(f"state[{index}] initial must be within bounds")

    tests = data.get("tests", [])
    if not isinstance(tests, list) or not tests:
        warnings.append("runtime has no tests")
    else:
        for index, test in enumerate(tests, 1):
            if not isinstance(test, dict):
                errors.append(f"tests[{index}] must be an object")
                continue
            for field in ("name", "input", "required", "forbidden"):
                if field not in test:
                    errors.append(f"tests[{index}].{field} is required")

    if not data.get("conflict_resolution"):
        warnings.append("conflict_resolution is missing")
    if len(rules) > 30:
        warnings.append(f"runtime has {len(rules)} rules; consider a smaller global kernel")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"SUMMARY: {len(rules)} rules; {len(state_names)} state variables; {len(tests)} tests")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
