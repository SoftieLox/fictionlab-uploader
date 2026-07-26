# FictionLab Uploader

A Codex plugin by SoftieLox for designing, validating, reviewing, and publishing complete FictionLab scenarios.

## Highlights

- Scenario, character, location, faction, and lore-card design
- Concise custom instructions and stateful LLM rule runtimes
- Scenario and runtime validation with fixture-based tests
- QA reports, diffs, version snapshots, and UI-contract checks
- Authenticated browser workflows with explicit confirmation before external writes
- Player-agency safeguards for dialogue, actions, reactions, injuries, and outcomes

## Install

Add the public marketplace:

```text
codex plugin marketplace add softielox/fictionlab-uploader
```

Then install the plugin:

```text
codex plugin add fictionlab-uploader@softielox
```

Restart Codex and begin a new task after installation.

## Safety

The plugin defaults to private drafts, never handles passwords or browser tokens, and requires confirmation before saves, generation, deletion, or publication.

## Author

SoftieLox
