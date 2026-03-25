#!/usr/bin/env python3
"""
Apply CMW branding renames across the cmw-kb-skills repo (text files only).

- comindware-kb-skills -> cmw-kb-skills
- comindware-kb -> cmw-kb (skill folder name, YAML name, MCP keys, paths)
- Comindware / comindware -> CMW / cmw in prose, but NEVER inside kb.comindware.ru URLs.

Usage (from repository root):
  python scripts/apply_cmw_rename.py [--dry-run]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".json",
    ".yml",
    ".yaml",
    ".toml",
    ".cfg",
    ".ini",
    ".gitignore",
}
TEXT_NAMES = {"Dockerfile", "Makefile", "LICENSE"}
SKIP_DIR_NAMES = {".git", "__pycache__", ".venv", "node_modules", ".mypy_cache"}

# Full ingestion / KB URLs on the real hostname (must not be altered).
FULL_KB_URL = re.compile(r"https://kb\.comindware\.ru[\w./\-?=&%]*", re.IGNORECASE)
# Bare host mentions, e.g. "official kb.comindware.ru LLM"
BARE_KB_HOST = re.compile(r"\bkb\.comindware\.ru\b", re.IGNORECASE)


def is_probably_text(path: Path) -> bool:
    if path.suffix.lower() in TEXT_SUFFIXES:
        return True
    if path.name in TEXT_NAMES:
        return True
    if path.name == "config" and path.parent.name == ".git":
        return True
    return False


def mask_kb_hosts(text: str) -> tuple[str, dict[str, str]]:
    placeholders: dict[str, str] = {}
    counter = 0

    def repl_full(m: re.Match[str]) -> str:
        nonlocal counter
        key = f"__KBURL_{counter}__"
        counter += 1
        placeholders[key] = m.group(0)
        return key

    def repl_bare(m: re.Match[str]) -> str:
        nonlocal counter
        key = f"__KBURL_{counter}__"
        counter += 1
        placeholders[key] = m.group(0)
        return key

    out = FULL_KB_URL.sub(repl_full, text)
    out = BARE_KB_HOST.sub(repl_bare, out)
    return out, placeholders


def unmask(text: str, placeholders: dict[str, str]) -> str:
    out = text
    for key, val in placeholders.items():
        out = out.replace(key, val)
    return out


def transform(text: str) -> str:
    masked, ph = mask_kb_hosts(text)
    out = masked
    out = out.replace("comindware-kb-skills", "cmw-kb-skills")
    out = out.replace("comindware-kb", "cmw-kb")
    out = re.sub(r"Comindware Platform", "CMW Platform", out)
    out = re.sub(r"Comindware KB", "CMW KB", out)
    out = re.sub(r"\bComindware\b", "CMW", out)
    out = re.sub(r"\bcomindware\b", "cmw", out)
    return unmask(out, ph)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print paths that would change, do not write",
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=None,
        help="Repository root (default: parent of scripts/)",
    )
    args = parser.parse_args()
    script_dir = Path(__file__).resolve().parent
    root = Path(args.root).resolve() if args.root else script_dir.parent

    changed: list[Path] = []
    for path in sorted(root.rglob("*")):
        if path.is_dir():
            continue
        try:
            rel = path.relative_to(root)
        except ValueError:
            continue
        if rel.parts and rel.parts[0] == ".git" and rel.name != "config":
            continue
        if any(p in SKIP_DIR_NAMES for p in rel.parts):
            continue
        if path.name == Path(__file__).name:
            continue
        if not is_probably_text(path):
            continue
        try:
            raw = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            try:
                raw = path.read_text(encoding="utf-8-sig")
            except (OSError, UnicodeDecodeError):
                continue
        new = transform(raw)
        if new == raw:
            continue
        if args.dry_run:
            print(f"would update: {rel}")
        else:
            path.write_text(new, encoding="utf-8", newline="\n")
            print(f"updated: {rel}")
        changed.append(rel)

    if not changed:
        print("No files needed updates.", file=sys.stderr)
        return 0
    print(f"Done. {len(changed)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
