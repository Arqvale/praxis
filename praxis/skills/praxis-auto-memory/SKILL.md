---
name: praxis-auto-memory
description: >-
  Toggles or sets Auto-Memory mode in PROJECT.md to automatically record
  explicit and possible user preferences (UI/design taste, architecture,
  tooling, style rules) in a dedicated memory block. Triggered by
  /Praxis-Auto-Memory.
---

# /Praxis-Auto-Memory — User Preference Memory Mode

Control whether the AI agent automatically records user preferences into the dedicated memory block of `PROJECT.md`.

## Command Modes

- `/Praxis-Auto-Memory` (no arguments): Toggle current state (`OFF -> ON` or `ON -> OFF`).
- `/Praxis-Auto-Memory on`: Enable Auto-Memory.
- `/Praxis-Auto-Memory off`: Disable Auto-Memory.
- `/Praxis-Auto-Memory status`: Report current state and list recorded preferences without changing anything.
- `/Praxis-Auto-Memory review`: List all `[possible]` entries in `PROJECT.md` and ask the user which ones to promote to `[explicit]`, edit, or delete so inferred noise doesn't accumulate.

## Setup & State Storage

1. Check if `PROJECT.md` exists in the project root:
   - If it **exists**, locate the `> **Auto-Memory:**` line (or `<!-- praxis:auto-memory:... -->` marker) and the `## User Preferences & Memory (Auto-Memory)` section. If the section is missing, append it using [project-template.md](../praxis/references/project-template.md).
   - If `PROJECT.md` **does not exist**, create a minimal `PROJECT.md` from [project-template.md](../praxis/references/project-template.md) with the requested `Auto-Memory` state, and suggest running `/Praxis-Scan` to populate the rest of the guide.
2. Update the state line cleanly:
   - When ON: `> **Auto-Memory:** ON <!-- praxis:auto-memory:on -->`
   - When OFF: `> **Auto-Memory:** OFF <!-- praxis:auto-memory:off -->`

## How Recording Works (When `Auto-Memory` is `ON`)

Whenever the user gives feedback, states a preference, or corrects the agent's approach:

1. **Classify the Preference**:
   - `[explicit]`: Direct instruction (e.g., *"I don't like this design, make it minimal Apple/iOS style"*, *"Always use Zod for validation"*).
   - `[possible]`: Inferred from repeated corrections, rejections, or pattern choices (e.g., user repeatedly asks to simplify abstractions or switch from classes to functions).
2. **Write to the Dedicated Block Only**:
   - Append under `<!-- praxis:memory:start --> ... <!-- praxis:memory:end -->` in `PROJECT.md`, grouped or prefixed clearly:
     `- [explicit] [UI/Design] Prefer clean, minimal Apple/iOS-inspired aesthetics.`
     `- [possible] [Code Style] Prefers flat functions over deep class hierarchies.`
3. **Hygiene & Conflict Resolution**:
   - **Never** log one-off task requests (*"fix the button on line 42"*).
   - If a new preference supersedes an older one, **update or replace** the old entry instead of keeping contradictory rules.
   - Remove the placeholder `_No user preferences recorded yet._` once the first entry is added.
