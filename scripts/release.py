#!/usr/bin/env python3
"""Cut a release: bump every manifest, write CHANGELOG.md, make a signed commit and tag.

Usage:
  release.py <major|minor|patch|X.Y.Z> [--dry-run]

Asks before committing. Does not push: it prints the push command.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import manifests

Git = Callable[[list[str]], str]
CHANGELOG = "CHANGELOG.md"


class ReleaseError(Exception):
    pass


def real_git(root: Path) -> Git:
    def run(args: list[str]) -> str:
        result = subprocess.run(args, cwd=root, capture_output=True, text=True)
        if result.returncode != 0:
            raise ReleaseError(f"`{' '.join(args)}` failed:\n{result.stderr.strip()}")
        return result.stdout.strip()

    return run


def current_version(root: Path) -> str:
    versions = {obj.get("version") for _, obj, _ in manifests.version_entries(root)}
    if len(versions) != 1:
        raise ReleaseError(f"manifests disagree on the version: {sorted(map(str, versions))}")
    return versions.pop()


def parse(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def preflight(root: Path, git: Git, has_cliff: bool) -> list[str]:
    """Everything that must hold before the release touches a file."""
    errors: list[str] = []
    branch = git(["git", "branch", "--show-current"])
    if branch != "main":
        errors.append(f"releases are cut from main, not '{branch}'")
    if git(["git", "status", "--porcelain"]):
        errors.append("the working tree has uncommitted changes")
    git(["git", "fetch", "--quiet"])
    if git(["git", "rev-parse", "HEAD"]) != git(["git", "rev-parse", "@{u}"]):
        errors.append("main is not in sync with origin: pull or push first")
    if not has_cliff:
        errors.append("git-cliff is not installed: brew install git-cliff")
    errors.extend(manifests.check_versions(root))
    return errors


def next_version(root: Path, git: Git, bump: str) -> str:
    """The version to release: the current one bumped, or an explicit X.Y.Z."""
    current = current_version(root)
    if bump in ("major", "minor", "patch"):
        major, minor, patch = parse(current)
        version = {
            "major": f"{major + 1}.0.0",
            "minor": f"{major}.{minor + 1}.0",
            "patch": f"{major}.{minor}.{patch + 1}",
        }[bump]
    else:
        version = bump.removeprefix("v")
    if not manifests.SEMVER_RE.match(version):
        raise ReleaseError(f"not a semver version: {version}")
    if parse(version) <= parse(current):
        raise ReleaseError(f"v{version} must be greater than the current v{current}")
    if git(["git", "tag", "--list", f"v{version}"]):
        raise ReleaseError(f"tag v{version} already exists")
    return version


def release_files(root: Path) -> list[str]:
    paths = {str(path.relative_to(root)) for _, _, path in manifests.version_entries(root)}
    return [CHANGELOG, *sorted(paths)]


def changelog_section(root: Path) -> str:
    """The newest version's section of CHANGELOG.md."""
    path = root / CHANGELOG
    if not path.exists():
        return ""
    sections = path.read_text(encoding="utf-8").split("\n## ")
    return "## " + sections[1].strip() if len(sections) > 1 else ""


def restore(root: Path, git: Git) -> None:
    files = release_files(root)
    changelog_tracked = bool(git(["git", "ls-files", CHANGELOG]))
    git(["git", "checkout", "--", *(files if changelog_tracked else files[1:])])
    if not changelog_tracked:
        git(["git", "clean", "-f", "--", CHANGELOG])


def run(
    root: Path,
    git: Git,
    version: str,
    dry_run: bool,
    ask: Callable[[str], str] = input,
    out: Callable[[str], None] = print,
) -> None:
    tag = f"v{version}"
    if dry_run:
        out(f"would release {tag}: bump manifests, write {CHANGELOG}, signed commit and tag")
        return

    manifests.bump(root, version)
    git(["git", "cliff", "--tag", tag, "-o", CHANGELOG])
    out(git(["git", "diff", "--stat"]))
    out(changelog_section(root))

    if ask(f"Commit and tag {tag}? [y/N] ").strip().lower() != "y":
        restore(root, git)
        out("Cancelled; manifests and changelog restored")
        return

    git(["git", "add", *release_files(root)])
    git(["git", "commit", "-S", "-m", f"chore: Release {tag}"])
    errors = manifests.check_versions(root, tag)
    if errors:
        raise ReleaseError("\n".join(errors))
    git(["git", "tag", "-s", tag, "-m", f"Release {tag}"])
    out(f"Tagged {tag}. Review the commit and tag, then run: git push origin main --follow-tags")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("bump", help="major, minor, patch, or an explicit X.Y.Z")
    parser.add_argument("--dry-run", action="store_true", help="run the checks and show the version, change nothing")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    git = real_git(root)

    try:
        errors = preflight(root, git, has_cliff=shutil.which("git-cliff") is not None)
        if errors:
            raise ReleaseError("\n".join(errors))
        version = next_version(root, git, args.bump)
        print(f"Releasing v{version} (current v{current_version(root)})")
        run(root, git, version, dry_run=args.dry_run)
    except ReleaseError as error:
        print(f"release: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
