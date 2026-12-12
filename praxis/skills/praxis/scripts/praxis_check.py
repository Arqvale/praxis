#!/usr/bin/env python3
"""
@praxis-header
Purpose: Audits a repository for Praxis hygiene: PROJECT.md sync, @praxis-header presence,
  bloated catch-all files, and Auto-Memory status.
Functions:
  - load_ignore_patterns (L24-L44)
  - is_ignored (L47-L60)
  - parse_project_md (L63-L86)
  - audit_repo (L89-L148)
  - main (L151-L170)
"""
import argparse
import fnmatch
import json
import os
import re
from pathlib import Path

DEFAULT_IGNORES = {
    ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
    "__pycache__", "target", ".pytest_cache", ".mypy_cache", ".DS_Store",
}

COMMENTABLE_EXTS = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs",
    ".go", ".rs", ".java", ".c", ".cpp", ".h", ".hpp",
    ".sh", ".bash", ".zsh", ".ps1", ".css", ".scss", ".sql",
    ".html", ".xml", ".vue", ".svelte",
}

CATCHALL_NAMES = {"utils", "util", "helpers", "helper", "common", "misc", "shared"}


def load_ignore_patterns(root: Path) -> list[str]:
    patterns: list[str] = []
    for name in (".praxisignore", ".gitignore"):
        p = root / name
        if p.is_file():
            for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    patterns.append(line.rstrip("/"))
    return patterns


def is_ignored(rel_path: str, parts: tuple[str, ...], patterns: list[str]) -> bool:
    if any(part in DEFAULT_IGNORES for part in parts):
        return True
    for pat in patterns:
        if fnmatch.fnmatch(rel_path, pat) or any(fnmatch.fnmatch(p, pat) for p in parts):
            return True
    return False


def parse_project_md(project_md: Path) -> dict:
    text = project_md.read_text(encoding="utf-8", errors="ignore")
    mem_match = re.search(r"<!--\s*praxis:auto-memory:(on|off)\s*-->", text, re.I)
    auto_memory = mem_match.group(1).upper() if mem_match else "UNKNOWN"

    # Extract file paths from markdown table rows or backticked paths in File Registry
    registered = set()
    for m in re.finditer(r"^\|\s*`([^`]+)`\s*\|", text, re.M):
        registered.add(m.group(1).strip().lstrip("./"))

    possible_prefs = re.findall(r"^\s*-\s*\[possible\].*$", text, re.M)
    explicit_prefs = re.findall(r"^\s*-\s*\[explicit\].*$", text, re.M)
    return {
        "autoMemory": auto_memory,
        "registeredFiles": sorted(registered),
        "possibleCount": len(possible_prefs),
        "explicitCount": len(explicit_prefs),
    }


def audit_repo(root: Path) -> dict:
    patterns = load_ignore_patterns(root)
    project_md = root / "PROJECT.md"
    has_project_md = project_md.is_file()
    meta = parse_project_md(project_md) if has_project_md else {
        "autoMemory": "NONE",
        "registeredFiles": [],
        "possibleCount": 0,
        "explicitCount": 0,
    }
    registered_set = set(meta["registeredFiles"])

    missing_headers = []
    bloated_files = []
    actual_files = []

    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = Path(dirpath).relative_to(root)
        dirnames[:] = [
            d for d in dirnames
            if not is_ignored((rel_dir / d).as_posix(), (rel_dir / d).parts, patterns)
        ]
        for fname in filenames:
            fpath = Path(dirpath) / fname
            rel = fpath.relative_to(root).as_posix()
            if is_ignored(rel, fpath.relative_to(root).parts, patterns):
                continue
            actual_files.append(rel)

            if fpath.suffix.lower() in COMMENTABLE_EXTS:
                try:
                    lines = fpath.read_text(encoding="utf-8", errors="ignore").splitlines()
                except OSError:
                    continue
                head = "\n".join(lines[:20])
                if "@praxis-header" not in head:
                    missing_headers.append(rel)
                if fpath.stem.lower() in CATCHALL_NAMES and len(lines) > 250:
                    bloated_files.append({"file": rel, "lines": len(lines)})

    actual_set = set(actual_files)
    unregistered = sorted(
        f for f in actual_set - registered_set
        if f != "PROJECT.md" and not f.startswith(".")
    ) if has_project_md else []
    stale = sorted(f for f in registered_set - actual_set) if has_project_md else []

    return {
        "hasProjectMd": has_project_md,
        "totalFiles": len(actual_files),
        "autoMemory": meta["autoMemory"],
        "explicitPreferences": meta["explicitCount"],
        "possiblePreferences": meta["possibleCount"],
        "unregisteredInProjectMd": unregistered,
        "staleInProjectMd": stale,
        "missingHeaders": missing_headers,
        "bloatedCatchAllFiles": bloated_files,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit repository for Praxis compliance.")
    parser.add_argument("root", nargs="?", default=".", help="Repository root path")
    args = parser.parse_args()
    report = audit_repo(Path(args.root).resolve())
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
