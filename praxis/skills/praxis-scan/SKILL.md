---
name: praxis-scan
description: >-
  Sequentially scans all project files and generates or updates a comprehensive,
  token-efficient PROJECT.md guide for AI agents (overview, architecture,
  directory map, per-file roles, conventions), while preserving any existing
  User Preferences & Memory block. Triggered by /Praxis-Scan.
---

# /Praxis-Scan — Deep Project Scan & `PROJECT.md` Generator

Scan the codebase sequentially and build a comprehensive `PROJECT.md` so future AI sessions understand the entire project immediately without wasting tokens.

## Reference Template

Read [project-template.md](../praxis/references/project-template.md) and follow its exact structure.

## Execution Steps

1. **Check Existing `PROJECT.md` (CRITICAL — Preserve Memory)**:
   - If `PROJECT.md` already exists, read it first.
   - Extract and preserve:
     - The current `Auto-Memory` state (`ON` or `OFF` / `<!-- praxis:auto-memory:... -->`).
     - The entire `<!-- praxis:memory:start --> ... <!-- praxis:memory:end -->` block verbatim.
   - **Never** overwrite or discard recorded user preferences during a scan.
2. **Discover Project Files**:
   - List all files excluding `.git/`, `node_modules/`, `dist/`, `build/`, `.venv/`, `__pycache__/`, `target/`, lockfiles, binaries, and anything matched by `.gitignore` or `.praxisignore` (see [praxisignore-template.txt](../praxis/references/praxisignore-template.txt) if the user wants one created).
   - Inspect config & manifest files first (`package.json`, `pyproject.toml`, `Cargo.toml`, `tsconfig.json`, `docker-compose.yml`, etc.) to identify stack and commands.
3. **Scan Source Files Sequentially**:
   - Read through source files in logical order (entry points -> core/domain -> routes/UI -> utils/tests).
   - Note each file's exact role, key exports/classes/functions, and how modules connect.
4. **Anti-Bloat Sharding (Large Repos > 60–80 Source Files)**:
   - Keep the root `PROJECT.md` fast to read! If the File Registry would exceed ~80 rows, keep only the **Module / Package Map** in root `PROJECT.md` and write detailed per-file registries into `<module>/PROJECT.md` (or `.praxis/modules/<module>.md`) linked from root `PROJECT.md`.
4. **Write / Update `PROJECT.md`**:
   - Fill every section from [project-template.md](../praxis/references/project-template.md):
     1. Project Overview (purpose, stack, entry points)
     2. Quick Commands (install, dev, build, test, lint)
     3. Architecture & Data Flow
     4. Annotated Directory Structure
     5. Complete File Registry (`File | Role & Responsibility | Key Exports / Symbols`)
     6. Conventions & Constraints
     7. Preserved `Auto-Memory` status & `User Preferences & Memory` block
5. **Report**: Summarize what was scanned, confirm `PROJECT.md` was written/updated, and note whether `Auto-Memory` is currently `ON` or `OFF`.
