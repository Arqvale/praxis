# `PROJECT.md` Template

Use this structure when generating or updating `PROJECT.md`. Keep descriptions dense, factual, and optimized for fast AI onboarding.

```markdown
# <Project Name> — AI Agent Guide

> **Auto-Memory:** OFF <!-- praxis:auto-memory:off -->
> **Last Scanned:** YYYY-MM-DD

## 1. Project Overview
- **Purpose:** <1-3 sentences explaining what the project does and who it is for>
- **Tech Stack:** <Languages, frameworks, databases, key libraries>
- **Entry Points:** <Main executable, server entry, app root, CLI entry>

## 2. Quick Commands
- **Install:** `<cmd>`
- **Dev:** `<cmd>`
- **Build:** `<cmd>`
- **Test:** `<cmd>`
- **Lint / Typecheck:** `<cmd>`

## 3. Architecture & Data Flow
<Concise explanation of how modules interact, request/data flow, state management, and key boundaries.>

## 4. Directory Structure
```text
project-root/
├── src/
│   ├── ...
└── ...
```

## 5. File Registry
| File | Role & Responsibility | Key Exports / Symbols |
| :--- | :--- | :--- |
| `src/index.ts` | Application bootstrap and server startup | `startServer` |

## 6. Conventions & Constraints
- <Naming conventions, error handling pattern, API conventions, etc.>

---

## 7. User Preferences & Memory (Auto-Memory)
<!-- praxis:memory:start -->
<!-- Records explicit and possible user preferences when Auto-Memory is ON. -->
<!-- Tags: [explicit] = user stated directly | [possible] = inferred from feedback/corrections -->

- _No user preferences recorded yet._
<!-- praxis:memory:end -->
```
