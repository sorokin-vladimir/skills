#!/usr/bin/env python3
"""Repo checks for skills and plugin manifests.

Usage:
  manifests.py check [--tag vX.Y.Z]   validate SKILL.md frontmatter and version sync
  manifests.py bump X.Y.Z             set one version in every manifest

Plugins listed from other repos are left out: each is versioned in its own repo.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ALLOWED_KEYS = {"name", "description"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Return top-level `key: value` pairs, or None when there is no frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return None


def is_quoted(value: str) -> bool:
    return len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'"


def skill_files(root: Path) -> list[Path]:
    return sorted(root.glob("plugins/*/skills/*/SKILL.md"))


def check_skills(root: Path) -> list[str]:
    errors: list[str] = []
    for path in skill_files(root):
        rel = path.relative_to(root)
        folder = path.parent.name
        fields = parse_frontmatter(path.read_text(encoding="utf-8"))
        if fields is None:
            errors.append(f"{rel}: missing frontmatter")
            continue
        for key in sorted(set(fields) - ALLOWED_KEYS):
            errors.append(f"{rel}: key '{key}' is not portable; use only name and description")
        name = fields.get("name", "").strip("\"'")
        if name != folder:
            errors.append(f"{rel}: name '{name}' must match folder '{folder}'")
        if not NAME_RE.match(name) or len(name) > MAX_NAME:
            errors.append(f"{rel}: name '{name}' must be kebab-case, at most {MAX_NAME} characters")
        description = fields.get("description", "")
        if not description:
            errors.append(f"{rel}: description is required")
        elif len(description.strip("\"'")) > MAX_DESCRIPTION:
            errors.append(f"{rel}: description is over {MAX_DESCRIPTION} characters")
        for key, value in fields.items():
            if ": " in value and not is_quoted(value):
                errors.append(f"{rel}: '{key}' has an unquoted colon, which breaks YAML; quote it or reword")
    return errors


def is_local(plugin: dict) -> bool:
    """Whether a marketplace entry ships from this repo. A plugin from another
    repo (git-subdir, github, url) is released there and keeps its own version."""
    source = plugin.get("source")
    return not isinstance(source, dict) or source.get("source") == "local"


def version_entries(root: Path) -> list[tuple[str, dict, Path]]:
    """Every object carrying a plugin version: (label, object, file it lives in)."""
    entries: list[tuple[str, dict, Path]] = []
    for marketplace in (root / ".claude-plugin/marketplace.json", root / ".agents/plugins/marketplace.json"):
        if marketplace.exists():
            data = json.loads(marketplace.read_text(encoding="utf-8"))
            for plugin in filter(is_local, data.get("plugins", [])):
                label = f"{marketplace.relative_to(root)} [{plugin.get('name')}]"
                entries.append((label, plugin, marketplace))
    for manifest in sorted(root.glob("plugins/*/.*-plugin/plugin.json")):
        data = json.loads(manifest.read_text(encoding="utf-8"))
        entries.append((str(manifest.relative_to(root)), data, manifest))
    return entries


def check_versions(root: Path, tag: str | None = None) -> list[str]:
    entries = version_entries(root)
    versions = {label: obj.get("version") for label, obj, _ in entries}
    expected = tag[1:] if tag and tag.startswith("v") else tag
    if expected is None:
        # Without a tag, the most common version is the reference; the rest are drift.
        common = Counter(v for v in versions.values() if v).most_common(1)
        expected = common[0][0] if common else None
    return [
        f"{label}: version {version} differs from {expected}"
        for label, version in versions.items()
        if version != expected
    ]


def bump(root: Path, version: str) -> None:
    if not SEMVER_RE.match(version):
        raise ValueError(f"not a semver version: {version}")
    files: dict[Path, dict] = {}
    for path in {path for _, _, path in version_entries(root)}:
        files[path] = json.loads(path.read_text(encoding="utf-8"))
    for path, data in files.items():
        if "plugins" in data:
            for plugin in filter(is_local, data["plugins"]):
                plugin["version"] = version
        else:
            data["version"] = version
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check")
    check.add_argument("--tag", help="release tag the versions must match, e.g. v1.2.3")
    bump_cmd = sub.add_parser("bump")
    bump_cmd.add_argument("version")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent

    if args.command == "bump":
        bump(root, args.version)
        print(f"version set to {args.version}")
        return 0

    errors = check_skills(root) + check_versions(root, args.tag)
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print(f"ok: {len(skill_files(root))} skills, versions in sync")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
