# Scenario package schema

Use this normalized shape for JSON imports and as the semantic model for Markdown imports.

```json
{
  "title": "Required; 35 characters maximum",
  "description": "Required to publish; 50-250 characters",
  "language": "English",
  "tags": ["up to", "five"],
  "backstory": "Required to publish; minimum 150 characters",
  "greetings": ["Optional opening message"],
  "custom_instructions": "Optional",
  "cover_image": "Optional local path; required to publish",
  "custom_lore_types": [
    {
      "name": "Faction",
      "purpose": "Groups with goals, resources, methods, and relationships"
    }
  ],
  "lore": [
    {
      "type": "Character",
      "name": "Required",
      "summary": "Optional activation summary",
      "content": "Required detailed context",
      "priority": 3,
      "image": "Optional local path"
    }
  ],
  "settings": {
    "force_character": null,
    "separate_user_character": null,
    "sensitive_content": null,
    "public_scenario": null,
    "allow_story_customization": null,
    "hide_scenario_prompts": null,
    "allow_commenting": null
  },
  "action": "draft",
  "target": {
    "mode": "create",
    "existing_title": null
  },
  "locale": "en-GB",
  "approval": {
    "status": "pending",
    "required_reviewers": [],
    "approved_by": [],
    "notes": []
  }
}
```

Rules:

- `action` is `draft` or `publish`.
- `target.mode` is `create`, `update`, or `resume`.
- Use `null` for undecided settings. Never convert `null` to a page default without showing that default to the user.
- `force_character` is a character lore name or `null`; the other settings are booleans or `null`.
- Lore priority is an integer from 1 through 5.
- Custom lore-type names must be unique case-insensitively. `purpose` is authoring metadata and is not uploaded unless the live form has a matching field.
- Markdown imports use headings matching the bundled template. Repeated `## Lore: Type — Name` sections become ordered lore entries.
- Unknown fields are preserved in the preflight as unmapped notes; do not silently discard them.

Preset JSON may appear under `preset.settings`. Merge settings in this order:

1. preset settings;
2. scenario settings;
3. explicit instructions in the current conversation.

Later sources win. Always show the resolved result.
