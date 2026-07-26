#!/usr/bin/env python3
import json
import sys
from pathlib import Path

SETTING_KEYS = {
    "force_character",
    "separate_user_character",
    "sensitive_content",
    "public_scenario",
    "allow_story_customization",
    "hide_scenario_prompts",
    "allow_commenting",
}


def validate(data):
    errors = []
    warnings = []

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        errors.append("title is required")
    elif len(title) > 35:
        errors.append(f"title exceeds 35 characters ({len(title)})")

    description = data.get("description", "")
    if not isinstance(description, str):
        errors.append("description must be a string")
    elif description and not 50 <= len(description) <= 250:
        errors.append(f"description must be 50-250 characters ({len(description)})")
    elif not description:
        warnings.append("description is missing; publishing will be unavailable")

    backstory = data.get("backstory", "")
    if not isinstance(backstory, str):
        errors.append("backstory must be a string")
    elif backstory and len(backstory) < 150:
        errors.append(f"backstory must be at least 150 characters ({len(backstory)})")
    elif not backstory:
        warnings.append("backstory is missing; publishing will be unavailable")

    tags = data.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
        errors.append("tags must be an array of strings")
    elif len(tags) > 5:
        errors.append(f"tags has more than 5 entries ({len(tags)})")

    action = data.get("action", "draft")
    if action not in {"draft", "publish"}:
        errors.append("action must be draft or publish")
    if action == "publish" and not data.get("cover_image"):
        errors.append("cover_image is required for publish")

    settings = data.get("settings", {})
    if not isinstance(settings, dict):
        errors.append("settings must be an object")
    else:
        for key, value in settings.items():
            if key not in SETTING_KEYS:
                warnings.append(f"unknown setting: {key}")
            if key == "force_character":
                if value is not None and not isinstance(value, str):
                    errors.append("setting force_character must be a character name or null")
            elif value is not None and not isinstance(value, bool):
                errors.append(f"setting {key} must be true, false, or null")

    lore = data.get("lore", [])
    custom_types = data.get("custom_lore_types", [])
    custom_type_names = []
    if not isinstance(custom_types, list):
        errors.append("custom_lore_types must be an array")
        custom_types = []
    else:
        for index, item in enumerate(custom_types, 1):
            prefix = f"custom_lore_types[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{prefix} must be an object")
                continue
            name = item.get("name")
            if not isinstance(name, str) or not name.strip():
                errors.append(f"{prefix}.name is required")
            else:
                custom_type_names.append(name.casefold())
            purpose = item.get("purpose")
            if purpose is not None and not isinstance(purpose, str):
                errors.append(f"{prefix}.purpose must be a string")
        if len(custom_type_names) != len(set(custom_type_names)):
            errors.append("custom lore type names must be unique case-insensitively")
    if not isinstance(lore, list):
        errors.append("lore must be an array")
    else:
        identities = []
        for index, item in enumerate(lore, 1):
            prefix = f"lore[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{prefix} must be an object")
                continue
            for key in ("type", "name", "content"):
                if not isinstance(item.get(key), str) or not item[key].strip():
                    errors.append(f"{prefix}.{key} is required")
            priority = item.get("priority", 3)
            if not isinstance(priority, int) or not 1 <= priority <= 5:
                errors.append(f"{prefix}.priority must be an integer from 1 to 5")
            if isinstance(item.get("type"), str) and isinstance(item.get("name"), str):
                identities.append((item["type"].casefold(), item["name"].casefold()))
        if len(identities) != len(set(identities)):
            errors.append("lore type/name pairs must be unique")
        used_types = {
            item.get("type", "").casefold()
            for item in lore
            if isinstance(item, dict) and isinstance(item.get("type"), str)
        }
        for index, item in enumerate(custom_types, 1):
            if (
                isinstance(item, dict)
                and isinstance(item.get("name"), str)
                and item["name"].casefold() not in used_types
            ):
                warnings.append(f"custom_lore_types[{index}] has no lore pieces")
        forced = settings.get("force_character") if isinstance(settings, dict) else None
        character_names = {
            item.get("name", "").casefold()
            for item in lore
            if isinstance(item, dict) and item.get("type", "").casefold() == "character"
        }
        if forced and forced.casefold() not in character_names:
            errors.append("force_character must match an existing Character lore name")

    greetings = data.get("greetings", [])
    if not isinstance(greetings, list) or not all(isinstance(item, str) for item in greetings):
        errors.append("greetings must be an array of strings")

    separate_user = settings.get("separate_user_character") if isinstance(settings, dict) else None
    combined_story = " ".join(
        value for value in [backstory, *greetings] if isinstance(value, str)
    )
    if separate_user is True and "{{user}}" not in combined_story:
        warnings.append("Separate User Character is enabled but {{user}} is not used")

    target = data.get("target", {"mode": "create"})
    if not isinstance(target, dict) or target.get("mode", "create") not in {
        "create",
        "update",
        "resume",
    }:
        errors.append("target.mode must be create, update, or resume")
    elif target.get("mode") in {"update", "resume"} and not target.get("existing_title"):
        errors.append("target.existing_title is required for update or resume")

    return errors, warnings


def main():
    if len(sys.argv) != 2:
        print("Usage: validate_scenario.py <scenario.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 1
    if not isinstance(data, dict):
        print("ERROR: scenario root must be an object")
        return 1
    errors, warnings = validate(data)
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(
        f"SUMMARY: {len(data.get('lore', []))} lore pieces; "
        f"{len(data.get('tags', []))} tags; action={data.get('action', 'draft')}"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
