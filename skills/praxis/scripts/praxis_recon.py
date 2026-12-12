#!/usr/bin/env python3
"""
@praxis-header
Purpose: Extracts top-level functions/classes with exact post-header line ranges
  for Python, JS/TS, Go, and Rust, and optionally inserts/updates @praxis-header.
Functions:
  - find_prologue_end (L26-L46)
  - extract_symbols_python (L49-L66)
  - extract_symbols_regex (L69-L90)
  - build_header (L93-L120)
  - strip_existing_header (L123-L143)
  - process_file (L146-L185)
  - main (L188-L207)
"""
import argparse
import ast
import json
import re
from pathlib import Path

PROLOGUE_RE = re.compile(
    r"^(#!|(#\s*-\*-.*-\*-)|[\"']use (strict|client|server)[\"'];?|from __future__ import |<\?php|<!DOCTYPE|<\?xml)"
)


def find_prologue_end(lines: list[str]) -> int:
    idx = 0
    while idx < len(lines):
        stripped = lines[idx].strip()
        if stripped == "" and idx == 0:
            idx += 1
            continue
        if PROLOGUE_RE.match(stripped):
            idx += 1
            continue
        break
    return idx


def extract_symbols_python(source: str) -> list[dict]:
    symbols = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return symbols
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            end = getattr(node, "end_lineno", node.lineno)
            symbols.append({"name": node.name, "start": node.lineno, "end": end})
    return symbols


def extract_symbols_regex(lines: list[str], ext: str) -> list[dict]:
    patterns = {
        ".js": r"^(?:export\s+(?:default\s+)?)?(?:async\s+)?function\s+([A-Za-z0-9_$]+)|^(?:export\s+)?class\s+([A-Za-z0-9_$]+)",
        ".ts": r"^(?:export\s+(?:default\s+)?)?(?:async\s+)?function\s+([A-Za-z0-9_$]+)|^(?:export\s+)?(?:abstract\s+)?class\s+([A-Za-z0-9_$]+)",
        ".go": r"^func\s+(?:\([^)]+\)\s+)?([A-Za-z0-9_]+)",
        ".rs": r"^(?:pub(?:\([^)]+\))?\s+)?(?:async\s+)?fn\s+([A-Za-z0-9_]+)|^(?:pub(?:\([^)]+\))?\s+)?struct\s+([A-Za-z0-9_]+)",
    }
    key = ".ts" if ext in (".ts", ".tsx") else ".js" if ext in (".js", ".jsx", ".mjs", ".cjs") else ext
    pat = patterns.get(key)
    if not pat:
        return []
    rx = re.compile(pat)
    symbols = []
    for i, line in enumerate(lines, start=1):
        m = rx.match(line.strip())
        if m:
            name = next((g for g in m.groups() if g), None)
            if name:
                symbols.append({"name": name, "start": i, "end": None})
    return symbols


def build_header(ext: str, purpose: str, symbols: list[dict]) -> list[str]:
    sym_lines = [
        f"  - {s['name']} (L{s['start']}-L{s['end']})" if s.get("end") else f"  - {s['name']} (L{s['start']})"
        for s in symbols
    ]
    if ext == ".py":
        body = ['"""', "@praxis-header", f"Purpose: {purpose}"]
        if sym_lines:
            body.append("Symbols:")
            body.extend(sym_lines)
        body.append('"""')
        return body
    if ext in (".sh", ".bash", ".zsh", ".ps1", ".yml", ".yaml", ".toml"):
        body = ["# @praxis-header", f"# Purpose: {purpose}"]
        if sym_lines:
            body.append("# Symbols:")
            body.extend(f"# {s.lstrip()}" for s in sym_lines)
        return body
    if ext in (".html", ".xml", ".vue", ".svelte"):
        body = ["<!--", "@praxis-header", f"Purpose: {purpose}"]
        body.extend(sym_lines)
        body.append("-->")
        return body
    body = ["/**", " * @praxis-header", f" * Purpose: {purpose}"]
    if sym_lines:
        body.append(" * Symbols:")
        body.extend(f" * {s}" for s in sym_lines)
    body.append(" */")
    return body


def strip_existing_header(lines: list[str], start: int) -> tuple[list[str], int]:
    """Remove an existing @praxis-header block starting near `start`."""
    window = "\n".join(lines[start:start + 25])
    if "@praxis-header" not in window:
        return lines, 0
    for idx in range(start, min(len(lines), start + 25)):
        if "@praxis-header" in lines[idx]:
            # Walk back to opening delimiter if present
            open_idx = idx
            if idx > start and lines[idx - 1].strip() in ('"""', "/*", "/**", "<!--"):
                open_idx = idx - 1
            # Walk forward to closing delimiter
            end_idx = idx
            while end_idx + 1 < len(lines):
                s = lines[end_idx].strip()
                if s in ('"""', "*/", "-->") or (end_idx > idx and not s.startswith(("#", "--", "*"))):
                    if s in ('"""', "*/", "-->"):
                        end_idx += 1
                    break
                end_idx += 1
            new_lines = lines[:open_idx] + lines[end_idx:]
            return new_lines, len(lines) - len(new_lines)
    return lines, 0


def process_file(path: Path, purpose: str | None, apply: bool) -> dict:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    lines = raw.splitlines()
    ext = path.suffix.lower()
    prologue_idx = find_prologue_end(lines)

    if apply:
        cleaned, _ = strip_existing_header(lines, prologue_idx)
        temp_header = build_header(ext, purpose or "TODO: describe file purpose.", [])
        # First pass to get exact line offset with symbols
        tentative = cleaned[:prologue_idx] + temp_header + cleaned[prologue_idx:]
        syms = extract_symbols_python("\n".join(tentative)) if ext == ".py" else extract_symbols_regex(tentative, ext)
        final_header = build_header(ext, purpose or "TODO: describe file purpose.", syms)
        # Re-adjust if symbol list changed header line count
        delta = len(final_header) - len(temp_header)
        if delta != 0:
            for s in syms:
                s["start"] += delta
                if s.get("end") is not None:
                    s["end"] += delta
            final_header = build_header(ext, purpose or "TODO: describe file purpose.", syms)
        result_lines = cleaned[:prologue_idx] + final_header + cleaned[prologue_idx:]
        path.write_text("\n".join(result_lines) + "\n", encoding="utf-8")
        return {"file": str(path), "applied": True, "symbols": syms}

    syms = extract_symbols_python(raw) if ext == ".py" else extract_symbols_regex(lines, ext)
    return {"file": str(path), "applied": False, "prologueEndLine": prologue_idx, "symbols": syms}


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract symbols and/or apply @praxis-header.")
    parser.add_argument("file", help="Target source file")
    parser.add_argument("--purpose", default=None, help="Purpose description for the header")
    parser.add_argument("--apply", action="store_true", help="Write @praxis-header to the file")
    args = parser.parse_args()
    res = process_file(Path(args.file), args.purpose, args.apply)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
