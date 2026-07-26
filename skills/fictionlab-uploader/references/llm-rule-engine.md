# FictionLab LLM rule engine

## Rule compilation principles

Write rules for execution, not explanation:

- Use one behavior per rule.
- Put the condition first: `WHEN <observable condition>, <required action>.`
- Use `ALWAYS` only for true invariants.
- Use `NEVER` for narrow prohibitions and pair it with the required alternative.
- Name concrete subjects, fields, states, and outputs.
- Define ambiguous terms once.
- Make compliance observable in the generated reply.
- Remove rationale unless it changes execution.
- Avoid synonyms for the same state or mechanic.
- Keep authoritative rules in one place.

Weak:

`Try to keep the player involved and don't control them too much.`

Compiled:

`NEVER write {{user}}'s dialogue, thoughts, emotions, decisions, or irreversible actions. Describe the situation and NPC actions, then leave {{user}}'s response open.`

## Priority model

Order runtime rules:

1. Safety and user boundaries
2. Player agency
3. World invariants
4. State and mechanics
5. Character behavior
6. Scene pacing
7. Style and formatting

Add one conflict rule:

`WHEN two scenario rules conflict, follow the higher-priority rule. If priority is equal, preserve player agency and established state.`

Do not create elaborate priority systems unless rules genuinely interact.

## Directive format

Use:

```text
[R-ID] PRIORITY <1-100> — ALWAYS|NEVER|WHEN <condition>, <action>.
```

Examples:

```text
[AGENCY-01] PRIORITY 100 — NEVER write {{user}}'s choices or dialogue. Present consequences and await input.
[VOICE-MARA-01] PRIORITY 60 — WHEN Mara speaks, use short formal sentences and avoid contractions.
[MAGIC-02] PRIORITY 80 — WHEN a spell is cast, deduct its stated cost before describing its effect.
```

IDs aid review and testing; omit them from very small one-rule blocks when they add clutter.

## Runtime structure

A full runtime contains:

- purpose and scope;
- authoritative vocabulary;
- priority order;
- invariants;
- state variables with types and allowed values;
- initialization;
- trigger rules;
- state transitions;
- character policies;
- output contract;
- conflict resolution;
- failure recovery;
- test cases.

Keep state compact. The LLM cannot reliably maintain an unbounded hidden database. Prefer a handful of explicit variables reflected in narration or a short status block.

## State rule format

```text
STATE trust.mara: integer 0..5; initial 1.
WHEN {{user}} protects Mara at personal cost, increase trust.mara by 1, maximum 5.
WHEN trust.mara reaches 4, Mara may reveal SECRET-MARA-01.
NEVER reveal SECRET-MARA-01 while trust.mara is below 4; instead show guarded hesitation.
```

Define:

- initial value;
- valid range or enum;
- exact triggers;
- transition amount;
- clamping behavior;
- consequences at thresholds.

## Output contract

Specify only what play needs:

```text
Each reply:
1. Advance the scene through observable NPC or environmental action.
2. Apply triggered state transitions.
3. Show consequences without deciding {{user}}'s response.
4. End with an actionable opening.
5. If status display is enabled, append the exact compact status block.
```

Avoid rigid templates that make every reply repetitive unless the user explicitly wants them.

## Character-specific rules

For each important character, define:

- decision objective;
- protected boundary;
- voice markers;
- knowledge limits;
- trust/hostility triggers;
- behavior under pressure;
- relationship-specific exceptions;
- secrets and reveal conditions.

Rules must not freeze characters into one repeated reaction. Define decision logic, not canned dialogue.

## Runtime tests

Write at least:

- normal trigger;
- boundary condition;
- conflicting-rule case;
- forbidden behavior probe;
- state threshold;
- character knowledge test;
- player-agency test;
- recovery after malformed or missing state.

Each test contains input state, user action, expected required behaviors, and forbidden behaviors. Tests assess likely compliance; they do not prove it.

## FictionLab placement

- Custom Instructions: global runtime, priorities, output contract, agency, state protocol.
- Backstory: initial world and scene state, not rule implementation.
- Character lore: character-specific decision logic, voice, knowledge, relationships, reveal conditions.
- Rule lore: detailed world mechanics activated when relevant.
- Greeting: demonstrate the runtime's opening state without explaining the rules.

If Custom Instructions become too long, keep the global kernel there and move domain mechanics into clearly named rule lore pieces. The kernel must state that activated rule lore is authoritative below global invariants.

## Compression pass

Before installation:

1. Delete duplicated rules.
2. Merge rules with identical triggers.
3. Replace prose explanations with defined terms.
4. Remove rules that cannot affect an output.
5. Resolve contradictions.
6. Sort by priority and dependency.
7. Count characters against the live FictionLab field limit.
8. Preserve examples only when they disambiguate execution.
