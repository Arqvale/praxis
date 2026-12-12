# Praxis Project Hygiene & Memory Rules

1. **Read `PROJECT.md` First**: If `PROJECT.md` exists in the project root, read it before exploring the codebase to save tokens and follow established conventions.
2. **File Headers**: Every newly created or significantly modified source file MUST have a concise `@praxis-header` comment at the top (after any shebang, encoding, or `"use strict"`/`"use client"` pragma) explaining what the file does and its role. Skip formats that disallow comments (e.g. standard `.json`, lockfiles, binaries) and files matched by `.praxisignore`.
3. **Keep `PROJECT.md` in Sync**: Whenever you create, delete, rename, move, or materially change the role of a file, update `PROJECT.md` (directory structure and file registry) in the same task. If `PROJECT.md` does not exist yet on a non-trivial project, suggest running `/Praxis-Scan`.
4. **Logical Structure**: Place new files in domain/feature-appropriate directories. Never dump unrelated helpers into generic catch-all files.
5. **Auto-Memory**: Check the `Auto-Memory` status in `PROJECT.md`. When `ON`, record explicit and possible/inferred user preferences (design taste, stack choices, coding style, rejected patterns) into the `User Preferences & Memory` block of `PROJECT.md`. Update or replace contradicting entries; ignore one-off task instructions.
