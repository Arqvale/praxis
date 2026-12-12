---
name: praxis-refactor
description: >-
  Analyzes project folder/file structure, proposes logical layout improvements,
  and—only after explicit user approval—moves/renames files and updates all
  internal code references, imports, configs, and PROJECT.md. Triggered by
  /Praxis-Refactor or requests to reorganize project structure.
---

# /Praxis-Refactor — Safe Structural Refactoring

Reorganize a project's files and folders cleanly **without breaking imports, configs, or references**.

## Phase 1: Audit & Proposal (Read-Only — Do NOT Edit Yet)

1. **Read `PROJECT.md`** (if present) and list all tracked/source files (ignoring `.git`, `node_modules`, `dist`, `build`, `.venv`, `__pycache__`).
2. **Identify Structural Issues**:
   - Misplaced files (e.g., UI components in `utils/`, business logic in `routes/`).
   - Overloaded catch-all files (`helpers.ts`, `common.py`) that should be split by domain.
   - Inconsistent naming (`camelCase` mixed with `kebab-case` or `snake_case`).
   - Deep/confusing nesting or orphan files.
3. **Present the Proposal to the User**:
   - Show a clear **Current -> Proposed** mapping table (moves, renames, splits).
   - Explain *why* each change improves clarity.
   - List affected areas (imports, config files, tests, `PROJECT.md`).
   - **HARD STOP**: Ask the user for explicit approval (or adjustments) before touching any file. Never start refactoring unapproved.

## Phase 2: Execute Refactor (Only After User Approval)

1. **Git Safety Check**:
   - Run `git status --short` (if inside a git repo). If there are uncommitted changes, warn the user and recommend committing or stashing (`git stash`) before moving files so the refactor can be cleanly reverted. Proceed only if the working tree is clean or the user confirms.
2. **Move / Rename Files**: Prefer `git mv` when inside a git repo to preserve history; otherwise move/create & remove cleanly.
2. **Update Every Reference Across the Entire Repo**:
   Search the workspace (`rg` / grep) for every old filename, module path, and alias before and after moving:
   - Relative & alias imports/exports (`import ... from`, `require(...)`, `from ... import`, `mod`, `use`, `#include`).
   - Dynamic imports, lazy routes, and string path references.
   - Config & build files (`tsconfig.json`, `package.json` exports/bin/main, `vite.config.*`, `pyproject.toml`, `Dockerfile`, CI workflows).
   - Test files and mock paths (`jest.mock`, `vi.mock`, `unittest.mock.patch`).
   - Markdown links and `PROJECT.md`.
3. **Update `PROJECT.md`**: Reflect the new directory tree and file registry.
4. **Verify**: Run available typecheck, linter, and test suite to confirm zero broken imports. Report exact results to the user.
