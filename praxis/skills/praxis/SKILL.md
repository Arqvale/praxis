---
name: praxis
description: >-
  Enforces clean, logical project structure, top-of-file descriptions, a
  token-saving PROJECT.md AI guide, and persistent user-preference memory.
  Use when organizing a codebase, creating new files, updating PROJECT.md,
  or following Praxis project hygiene standards.
---

# Praxis — Clean Architecture & Project Guide

Praxis keeps repositories clean, self-documenting, and token-efficient for AI agents.

## Core Pillars

1. **Logical Structure**: Group files by domain/feature or clear architectural layer. Avoid catch-all dumpsters (`utils.ts`, `helpers.py`, `misc/`). Keep names specific to what the module owns.
2. **File Header Descriptions**: Every source file starts with a concise header explaining its purpose, role in the system, and key exports/functions. See [header-formats.md](references/header-formats.md) for language-specific syntax and directive-safe placement.
3. **`PROJECT.md` AI Guide**: A single root-level guide summarizing the project's purpose, architecture, directory map, per-file roles, and user preferences so agents do not burn tokens re-exploring the repo. See [project-template.md](references/project-template.md).
4. **User Preferences & Auto-Memory**: A dedicated section in `PROJECT.md` that captures explicit and possible user preferences (UI style, stack, patterns to avoid) when Auto-Memory is enabled.

## Available Commands

- `/Praxis-Scan` — Inspect all project files sequentially and generate/update `PROJECT.md` (preserving existing User Preferences & Memory). Supports `.praxisignore` and sharding for large repos.
- `/Praxis-Recon` — Inspect all source files sequentially and add/update `@praxis-header` descriptions (with exact `Lstart-Lend` line ranges).
- `/Praxis-Refactor` — Analyze project structure, propose layout improvements, wait for explicit user approval (and check `git status`), then move/rename files and update all internal code imports, configs, and `PROJECT.md`.
- `/Praxis-Auto-Memory` — Toggle Auto-Memory (`ON` / `OFF` / `status` / `review`) in `PROJECT.md` to record and curate explicit and `[possible]` user preferences.
- `/Praxis-Check` — Fast audit for `PROJECT.md` sync, missing `@praxis-header` blocks, bloated catch-all files, and memory review backlog.

## Ongoing Maintenance Rules

- **Before coding**: Read `PROJECT.md` if present. Respect all rules in `User Preferences & Memory`.
- **On file create/edit**: Add or update the file header, and sync `PROJECT.md` if the file is new, moved, renamed, deleted, or changed role.
- **When Auto-Memory is ON**: Whenever the user expresses a preference or correction (e.g., *"Use Apple/iOS-style minimal UI"*, *"Don't use Redux"*), log it under `User Preferences & Memory` in `PROJECT.md`.
