# Advanced workflows

## API policy

The current official FictionLab documentation describes browser workflows but does not document a public scenario-management API. Use the signed-in browser. Never inspect cookies, tokens, local storage, or private network calls to manufacture an API integration. If FictionLab later publishes an official API, verify its current documentation and authentication model before using it.

## Scheduled publishing and synchronization

- Treat scheduling as a Codex follow-up or automation handoff, not as a claim that FictionLab supports scheduled publishing.
- Store no passwords or session tokens.
- At the scheduled time, reopen the exact draft, re-read its status and settings, and request action-time confirmation before publication.
- For synchronization, compare an exported normalized package with the source package and show a diff. Never auto-push changes without confirmation.

## Collaborative approval

Represent approval state in an optional `approval` object:

```json
{
  "status": "pending",
  "required_reviewers": ["name"],
  "approved_by": [],
  "notes": []
}
```

Do not publish while approval is pending. Treat names and notes as user-provided metadata, not verified identity. Require the user operating the current FictionLab account to give final publication confirmation.

## Analytics

Analyze only metrics the user provides or that are visibly available on their own FictionLab pages. Do not scrape other users or infer hidden platform metrics. Separate facts from recommendations.

Useful inputs include views, starts, completion/continuation signals, favorites, comments, rating, update date, and variant title/tags. Recommend changes as hypotheses. Never rewrite or republish based only on metrics.

## Localization

- Create one normalized package per locale.
- Preserve lore identity with stable optional `id` values; localize display names only when requested.
- Keep template tokens such as `{{user}}` unchanged.
- Revalidate title and description lengths after translation.
- Do not silently translate sensitive-content labels, proper nouns, tags, or custom instructions.
- Publish each locale as a distinct scenario unless FictionLab exposes a native locale feature in the live UI.

## Version history

Export normalized JSON before broad edits and run:

```text
version_history.py snapshot <scenario.json> <history-directory>
version_history.py list <history-directory>
version_history.py restore <snapshot.json> <output.json>
```

Restoration creates a local package only. Show its diff against the live scenario and confirm before applying it in FictionLab.

## UI regression contract

After a layout change, collect visible semantic control names into JSON:

```json
{
  "routes": ["/create-simple-scenario", "/create-scenario"],
  "full_creator": ["Scenario Name", "Description", "Backstory", "Save as Draft"],
  "settings": ["Public Scenario", "Sensitive Content (18+)"]
}
```

Run the contract checker. Missing controls are blockers; extra controls are warnings requiring mapping review.
