#!/usr/bin/env python3
"""Cut a release: bump every manifest, write CHANGELOG.md, make a signed commit and tag, push.

Usage:
  release.py [VERSION] [--push] [--dry-run]

Without VERSION, git-cliff computes it from the Conventional Commits since the
last tag. Asks before committing and, without --push, before pushing.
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


def next_version(root: Path, git: Git, explicit: str | None) -> str:
    current = current_version(root)
    if explicit:
        version = explicit.removeprefix("v")
    else:
        version = git(["git", "cliff", "--bumped-version"]).removeprefix("v")
        if version == current:
            raise ReleaseError(f"nothing to release: no feat or fix commits since v{current}")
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
    push: bool,
    dry_run: bool,
    ask: Callable[[str], str] = input,
    out: Callable[[str], None] = print,
) -> None:
    tag = f"v{version}"
    if dry_run:
        out(f"would release {tag}: bump manifests, write {CHANGELOG}, signed commit and tag"
            + (", push" if push else ""))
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
    out(f"Committed and tagged {tag}")

    if push or ask(f"Push main and {tag}? [y/N] ").strip().lower() == "y":
        git(["git", "push"])
        git(["git", "push", "origin", tag])
        out(f"Pushed. The release workflow publishes {tag}: gh run list --workflow release --limit 1")
    else:
        out(f"Not pushed. When ready: git push && git push origin {tag}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("version", nargs="?", help="X.Y.Z; computed from commits when left out")
    parser.add_argument("--push", action="store_true", help="push without asking")
    parser.add_argument("--dry-run", action="store_true", help="run the checks and show the version, change nothing")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    git = real_git(root)

    try:
        errors = preflight(root, git, has_cliff=shutil.which("git-cliff") is not None)
        if errors:
            raise ReleaseError("\n".join(errors))
        version = next_version(root, git, args.version)
        print(f"Releasing v{version} (current v{current_version(root)})")
        run(root, git, version, push=args.push, dry_run=args.dry_run)
    except ReleaseError as error:
        print(f"release: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
