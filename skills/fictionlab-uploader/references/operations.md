# Operational workflows

## Dry run

1. Validate and normalize the source.
2. Confirm transmission before filling because browser form entry sends content to FictionLab.
3. Fill every authorized text and setting field.
4. For local images, verify paths and identify target controls without choosing files.
5. Do not click Generate, Upload, Save, Publish, or lore-card Save.
6. Return the requirements-panel status, unmapped fields, consistency warnings, and intended settings.

## Layout recovery

When a known locator fails:

1. Read a fresh visible page snapshot.
2. Identify the control by current label, placeholder, role, stable attribute, and surrounding section.
3. Compare the live field to the normalized scenario model.
4. If the mapping is unambiguous, continue with the live control.
5. If a field disappeared, split, changed meaning, or has a new requirement, stop and explain the mismatch.
6. Never guess a Publish/Save control or setting from screen position alone.

## Export

Export only fields visible in the scenario editor. Use the bundled schema for JSON or the bundled template for Markdown. Mark unreadable or unavailable fields as `null`; do not infer them. Include the source scenario URL and export timestamp in an `export_metadata` object for JSON or a final `Export Metadata` section for Markdown.

## Update diff

Compare normalized current and proposed packages. Group changes into main details, greetings/instructions, lore additions/updates/removals, images, settings, and action. Treat lore identity as `type + name`. Show removals explicitly and require confirmation before deleting lore or clearing populated fields.

## Guided error repair

For a rejected field:

1. Capture the exact visible error and live constraint.
2. Map it to one source field.
3. Offer the smallest compliant correction.
4. Show old and proposed values or lengths.
5. Apply only after approval.
6. Revalidate once; do not loop submissions.

## Checkpoints

For batches over 5 lore pieces, offer draft checkpoints. One confirmation may authorize a stated sequence such as “save after every 5 cards” while scenario identity, visibility, and transmitted content remain unchanged. Stop if a checkpoint fails.

## Upload log

Record metadata only:

```json
{
  "timestamp": "ISO-8601",
  "scenario_title": "Title",
  "scenario_url": null,
  "mode": "create|update|resume|dry-run",
  "action": "draft|publish|none",
  "completed_fields": [],
  "lore_completed": 0,
  "lore_total": 0,
  "result": "success|stopped|failed",
  "error": null
}
```

Save a persistent log only when the user asks. Otherwise report it in chat.
