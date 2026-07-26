# Custom lore types

Use custom lore types to group context whose behavior differs from built-in Character or other visible types.

Good candidates include Location, Faction, Rule, Quest, Item, Ability, Species, Timeline Event, Relationship, and Runtime Module.

Prefer a small taxonomy. Create a new type only when its cards share a distinct purpose or activation pattern.

## Normalized model

```json
{
  "custom_lore_types": [
    {
      "name": "Faction",
      "purpose": "Political groups with goals, resources, methods, and relationships."
    }
  ],
  "lore": [
    {
      "type": "Faction",
      "name": "The Glass Concord",
      "summary": "Activates when the Concord or its political influence matters.",
      "content": "Detailed faction context.",
      "priority": 3
    }
  ]
}
```

`purpose` guides writing and QA; do not assume FictionLab exposes a purpose field. Fill only controls visible after choosing `Custom type`.

## Quality checks

- Type names are unique case-insensitively.
- Every declared custom type has at least one card or an explicit reason to remain empty.
- Every imported card maps to one visible section.
- Type names describe a category; card names identify a specific entity.
- Global rules remain in Custom Instructions; use Rule or Runtime Module for detailed activated mechanics.
- Character behavior stays in Character unless the user intentionally designed another character taxonomy.
