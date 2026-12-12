#!/usr/bin/env python3
"""
@praxis-header
Purpose: Antigravity SessionStart hook that checks for PROJECT.md and Auto-Memory
  status in the active workspace and injects a concise reminder.
Functions:
  - main (L11-L39)
"""
import json
import re
import sys
from pathlib import Path


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    ws_paths = payload.get("workspacePaths") or []
    root_str = payload.get("cwd") or (ws_paths[0] if ws_paths else "")
    if not root_str:
        print("{}")
        return

    root = Path(root_str)
    project_md = root / "PROJECT.md"
    if project_md.is_file():
        text = project_md.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<!--\s*praxis:auto-memory:(on|off)\s*-->", text, re.I)
        mem_state = m.group(1).upper() if m else "OFF"
        msg = (
            f"[Praxis] PROJECT.md found (Auto-Memory: {mem_state}). "
            "Read PROJECT.md before exploring, keep @praxis-header on new/edited files, "
            "and sync PROJECT.md when files change."
        )
        print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": msg}}]}))
        return

    print("{}")


if __name__ == "__main__":
    main()
