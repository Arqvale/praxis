# Praxis — AI Agent Project Hygiene & Memory Plugin

Praxis keeps codebases clean, logically structured, self-documenting, and token-efficient for AI agents.

## What's Included

- **`hooks.json` & `hooks/session_start.py`** — `SessionStart` hook that detects `PROJECT.md` and `Auto-Memory` status on startup and injects a reminder.
- **`rules/AGENTS.md`** — Always-on rule that keeps `PROJECT.md` synced when files are created/modified/deleted, enforces top-of-file `@praxis-header` comments, respects `.praxisignore`, and records user preferences when Auto-Memory is ON.
- **`skills/praxis/`** — Core skill, templates (`project-template.md`, `header-formats.md`, `praxisignore-template.txt`), and deterministic Python helpers (`praxis_check.py`, `praxis_recon.py`).
- **`skills/praxis-scan/`** (`/Praxis-Scan`) — Scans all project files sequentially and generates a comprehensive `PROJECT.md` guide (preserving existing User Memory, supporting `.praxisignore` and sharding for large repos).
- **`skills/praxis-recon/`** (`/Praxis-Recon`) — Scans source files sequentially and adds/updates `@praxis-header` descriptions with exact `Lstart-Lend` line ranges.
- **`skills/praxis-refactor/`** (`/Praxis-Refactor`) — Audits project structure, proposes a refactor plan, waits for explicit user approval (with `git status` safety check), then moves/renames files and updates all imports, configs, and `PROJECT.md`.
- **`skills/praxis-auto-memory/`** (`/Praxis-Auto-Memory`) — Toggles `ON`/`OFF` (or `status`/`review`) automatic recording of explicit and `[possible]` user preferences into the dedicated memory block of `PROJECT.md`.
- **`skills/praxis-check/`** (`/Praxis-Check`) — Fast hygiene audit for `PROJECT.md` sync, missing `@praxis-header` blocks, bloated catch-all files, and memory review backlog.

## Installation (Antigravity)

- **Global (all projects):** Copy or symlink this folder to `~/.gemini/config/plugins/praxis/`
- **Per-project:** Copy or symlink this folder to `<your-project>/.agents/plugins/praxis/`
