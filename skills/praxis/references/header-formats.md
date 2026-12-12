# File Header Formats & Placement Rules

## Placement Order (Critical — Never Break Directives)
Always place the Praxis header **after** any required file prologue:
1. Shebang (`#!/usr/bin/env python3`, `#!/usr/bin/env node`, `#!/bin/bash`)
2. Encoding declaration (`# -*- coding: utf-8 -*-`)
3. Language/framework directives (`"use strict";`, `"use client";`, `"use server";`, `from __future__ import annotations`, `<?php`, `<!DOCTYPE html>`, `<?xml ...?>`)
4. **Praxis File Header** (here)
5. Imports and code

## Idempotency Marker
Include `@praxis-header` or a consistent top block so re-running `/Praxis-Recon` updates the existing header instead of prepending a second one.

## Syntax by Language

### JS / TS / JSX / TSX / C / C++ / Java / Go / Rust / CSS / SCSS
```ts
/**
 * @praxis-header
 * Purpose: Handles JWT token issuance, verification, and refresh rotation.
 * Exports:
 *   - signAccessToken (L18-L34)
 *   - verifyAccessToken (L36-L52)
 */
```
*(In Go/Rust/C, use `//` line comments or `/* ... */` if preferred; in CSS/SCSS use `/* ... */`.)*

### Python
```python
"""
@praxis-header
Purpose: Handles JWT token issuance, verification, and refresh rotation.
Functions:
  - sign_access_token (L15-L30)
  - verify_access_token (L32-L48)
"""
```

### Shell (`.sh`, `.bash`, `.zsh`) & PowerShell (`.ps1`) & YAML (`.yml`, `.yaml`) & TOML
```sh
# @praxis-header
# Purpose: Bootstraps local dev environment and seeds test database.
```

### HTML / XML / Svelte / Vue / Markdown (where appropriate)
```html
<!--
@praxis-header
Purpose: Main application layout shell and metadata tags.
-->
```

### SQL
```sql
-- @praxis-header
-- Purpose: Creates users and sessions tables with cascade indexes.
```

## Files to SKIP
- **Standard JSON (`.json`)**: JSON does not allow comments. Document `.json` files in `PROJECT.md` only. (`.jsonc` / `.json5` may use `//`.)
- **Lockfiles & Generated Artifacts**: `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `Cargo.lock`, `poetry.lock`, `*.min.js`, `*.map`, `dist/`, `build/`, `.next/`.
- **Binaries & Media**: Images, fonts, PDFs, archives, compiled binaries.
- **VCS & Dependencies**: `.git/`, `node_modules/`, `.venv/`, `__pycache__/`, `target/`.
