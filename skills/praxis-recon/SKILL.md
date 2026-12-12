---
name: praxis-recon
description: >-
  Sequentially inspects source files in the project and adds or updates a
  concise top-of-file header explaining the file's purpose, key functions, and
  optional function start/end line ranges. Triggered by /Praxis-Recon (or
  /Prexis-Recon) or requests to document file headers across a codebase.
---

# /Praxis-Recon — Sequential File Header Documentation

Inspect every source file in the project one by one and ensure it has an accurate, concise top-of-file description.

## Rules & Safeguards

Before editing any file, read [header-formats.md](../praxis/references/header-formats.md) for exact comment syntax, prologue/directive safety, and excluded file types.

1. **Skip Non-Commentable & Noise Files**:
   - Never add comments to standard `.json` files.
   - Skip `.git/`, `node_modules/`, `dist/`, `build/`, `.venv/`, `__pycache__/`, `target/`, lockfiles, minified assets, binary/media files, and anything matched by `.praxisignore`.
2. **Protect File Prologues**:
   - Always place the header **after** shebangs (`#!/...`), encoding lines (`# -*- coding: utf-8 -*-`), `"use strict";`, `"use client";`, `from __future__ import ...`, `<?php`, `<!DOCTYPE html>`, or `<?xml ...?>`.
3. **Idempotent Updates**:
   - Use the `@praxis-header` marker so re-running `/Praxis-Recon` updates the existing header instead of adding a duplicate.
4. **Accurate Line Numbers (`Lstart-Lend`)**:
   - Inserting or resizing a header at the top of a file shifts all line numbers below it.
   - **Never guess line numbers.** Prefer running the deterministic helper script (which computes exact post-header line numbers):
     ```bash
     python "<praxis-plugin-dir>/skills/praxis/scripts/praxis_recon.py" "<file>" --purpose "<concise purpose>" --apply
     ```
     Or, if editing manually, insert/update the header first, then re-read the saved file and patch the `Lstart-Lend` ranges.

## Execution Steps

1. **Enumerate Files**: List all source files in the workspace (excluding ignored/binary/JSON files).
2. **Process Sequentially**: For each file:
   - Read the file to understand its responsibility, exports, and key functions/classes.
   - Draft a concise `@praxis-header` (1-2 sentence `Purpose:` + list of key functions/exports with `Lstart-Lend` if helpful or requested).
   - Write/update the header in the correct comment syntax after any prologue directives.
   - Verify line ranges match the final saved file.
3. **Sync `PROJECT.md`**: If `PROJECT.md` exists and any file's documented role changed, update its entry in `PROJECT.md`.
4. **Summary**: Report how many files were documented/updated and which files were skipped (and why).
