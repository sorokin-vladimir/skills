#!/usr/bin/env python3
"""Keep reference files shared by several skills in one place.

Usage:
  shared.py sync     copy every shared file into the skills that link it
  shared.py check    fail when a copy is missing, edited or no longer linked

The source is plugins/<plugin>/shared/<file>. A skill gets a copy in its own
references/ folder when its SKILL.md links references/<file>: a skill installed
on its own has no access to files outside its folder.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def copies(root: Path) -> list[tuple[Path, Path, bool]]:
    """Every (source, place for a copy, whether the skill links it)."""
    found: list[tuple[Path, Path, bool]] = []
    for source in sorted(root.glob("plugins/*/shared/*")):
        plugin = source.parent.parent
        for skill in sorted(plugin.glob("skills/*/SKILL.md")):
            linked = f"references/{source.name}" in skill.read_text(encoding="utf-8")
            found.append((source, skill.parent / "references" / source.name, linked))
    return found


def sync(root: Path) -> list[Path]:
    """Write the copies that are missing or differ and return their paths."""
    written: list[Path] = []
    for source, copy, linked in copies(root):
        if not linked or (copy.exists() and copy.read_bytes() == source.read_bytes()):
            continue
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(source.read_bytes())
        written.append(copy)
    return written


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for source, copy, linked in copies(root):
        rel = copy.relative_to(root)
        if linked and not copy.exists():
            errors.append(f"{rel}: missing; run `mise run shared`")
        elif linked and copy.read_bytes() != source.read_bytes():
            errors.append(f"{rel}: differs from {source.relative_to(root)}; edit that file and run `mise run shared`")
        elif not linked and copy.exists():
            errors.append(f"{rel}: SKILL.md does not link it; delete the copy or add the link")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["sync", "check"])
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent

    if args.command == "sync":
        for path in sync(root):
            print(f"updated {path.relative_to(root)}")
        return 0

    errors = check(root)
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("ok: shared files in sync")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
