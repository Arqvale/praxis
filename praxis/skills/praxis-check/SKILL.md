---
name: praxis-check
description: >-
  Audits repository health against Praxis standards: detects files missing from
  PROJECT.md, stale entries for deleted files, missing @praxis-header blocks,
  bloated catch-all files, and Auto-Memory review backlog. Triggered by
  /Praxis-Check.
---

# /Praxis-Check — Project Hygiene & Sync Audit

Run a fast, deterministic audit of the repository without modifying files unless the user asks to fix the findings.

## Execution Steps

1. **Run the Audit Script** (from the workspace root):
   ```bash
   python "<praxis-plugin-dir>/skills/praxis/scripts/praxis_check.py" .
   ```
   *(If Python is unavailable, perform the same checks manually by comparing the workspace tree against `PROJECT.md` and inspecting the top 20 lines of each source file.)*

2. **Present a Concise Report**:
   - **`PROJECT.md` Sync**:
     - Missing `PROJECT.md`? Suggest `/Praxis-Scan`.
     - `unregisteredInProjectMd`: New files not yet listed in `PROJECT.md`.
     - `staleInProjectMd`: Files listed in `PROJECT.md` that no longer exist.
   - **File Headers (`missingHeaders`)**: Source files lacking `@praxis-header`. Suggest `/Praxis-Recon` to add them.
   - **Bloated Catch-Alls (`bloatedCatchAllFiles`)**: Files like `utils.*` / `helpers.*` / `common.*` over 250 lines. Suggest `/Praxis-Refactor`.
   - **Auto-Memory Status**: Report `ON`/`OFF` and counts of `[explicit]` vs `[possible]` preferences. If `possiblePreferences >= 5`, suggest `/Praxis-Auto-Memory review`.

3. **Offer Next Action**: Ask if the user wants to auto-fix `PROJECT.md` sync, run `/Praxis-Recon`, or review memory.
