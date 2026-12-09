import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import manifests  # noqa: E402
import release  # noqa: E402
from test_manifests import make_repo  # noqa: E402


class FakeGit:
    """Answers git and git-cliff calls from a table and records every call."""

    def __init__(self, **overrides: str) -> None:
        self.answers = {
            "git branch --show-current": "main",
            "git status --porcelain": "",
            "git fetch --quiet": "",
            "git rev-parse HEAD": "abc",
            "git rev-parse @{u}": "abc",
            "git cliff --bumped-version": "v0.2.0",
            "git tag --list v0.2.0": "",
        }
        self.answers.update(overrides)
        self.calls: list[str] = []

    def __call__(self, args: list[str]) -> str:
        cmd = " ".join(args)
        self.calls.append(cmd)
        for prefix, answer in self.answers.items():
            if cmd == prefix or cmd.startswith(prefix + " "):
                return answer
        return ""


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        make_repo(self.root, version="0.1.0")
        self.has_cliff = True

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def preflight(self, git: FakeGit) -> list[str]:
        return release.preflight(self.root, git, has_cliff=self.has_cliff)


class Preflight(Base):
    def test_clean_main_in_sync_passes(self) -> None:
        self.assertEqual(self.preflight(FakeGit()), [])

    def test_other_branch_fails(self) -> None:
        errors = self.preflight(FakeGit(**{"git branch --show-current": "feat/x"}))
        self.assertTrue(any("main" in e for e in errors))

    def test_dirty_tree_fails(self) -> None:
        errors = self.preflight(FakeGit(**{"git status --porcelain": " M README.md"}))
        self.assertTrue(any("uncommitted" in e for e in errors))

    def test_out_of_sync_with_origin_fails(self) -> None:
        errors = self.preflight(FakeGit(**{"git rev-parse @{u}": "def"}))
        self.assertTrue(any("origin" in e for e in errors))

    def test_missing_git_cliff_fails(self) -> None:
        self.has_cliff = False
        self.assertTrue(any("git-cliff" in e for e in self.preflight(FakeGit())))

    def test_manifest_drift_fails(self) -> None:
        manifests.bump(self.root, "0.1.0")
        (self.root / "plugins/dev/.codex-plugin/plugin.json").write_text('{"name": "dev", "version": "9.9.9"}\n')
        self.assertTrue(any("9.9.9" in e for e in self.preflight(FakeGit())))


class NextVersion(Base):
    def test_computed_from_commits(self) -> None:
        self.assertEqual(release.next_version(self.root, FakeGit(), None), "0.2.0")

    def test_explicit_version_wins(self) -> None:
        git = FakeGit(**{"git tag --list v1.0.0": ""})
        self.assertEqual(release.next_version(self.root, git, "1.0.0"), "1.0.0")
        self.assertNotIn("git cliff --bumped-version", git.calls)

    def test_explicit_version_accepts_v_prefix(self) -> None:
        self.assertEqual(release.next_version(self.root, FakeGit(), "v0.2.0"), "0.2.0")

    def test_non_semver_rejected(self) -> None:
        with self.assertRaises(release.ReleaseError):
            release.next_version(self.root, FakeGit(), "0.2")

    def test_nothing_to_release(self) -> None:
        git = FakeGit(**{"git cliff --bumped-version": "v0.1.0"})
        with self.assertRaisesRegex(release.ReleaseError, "nothing to release"):
            release.next_version(self.root, git, None)

    def test_version_must_grow(self) -> None:
        with self.assertRaisesRegex(release.ReleaseError, "greater"):
            release.next_version(self.root, FakeGit(), "0.0.9")

    def test_existing_tag_rejected(self) -> None:
        git = FakeGit(**{"git tag --list v0.2.0": "v0.2.0"})
        with self.assertRaisesRegex(release.ReleaseError, "exists"):
            release.next_version(self.root, git, None)


class Run(Base):
    def run_release(self, git: FakeGit, answers: list[str], push: bool = False, dry_run: bool = False) -> None:
        replies = iter(answers)
        release.run(
            self.root,
            git,
            version="0.2.0",
            push=push,
            dry_run=dry_run,
            ask=lambda _prompt: next(replies),
            out=lambda _text: None,
        )

    def test_full_release_commits_tags_and_pushes(self) -> None:
        git = FakeGit()
        self.run_release(git, answers=["y", "y"])
        self.assertEqual(manifests.check_versions(self.root, tag="v0.2.0"), [])
        self.assertIn("git cliff --tag v0.2.0 -o CHANGELOG.md", git.calls)
        commit = next(c for c in git.calls if c.startswith("git commit"))
        self.assertIn("-S", commit)
        self.assertIn("chore: Release v0.2.0", commit)
        self.assertIn("git tag -s v0.2.0 -m Release v0.2.0", git.calls)
        self.assertEqual(git.calls[-2:], ["git push", "git push origin v0.2.0"])

    def test_staging_names_changelog_and_every_manifest(self) -> None:
        git = FakeGit()
        self.run_release(git, answers=["y", "n"])
        add = next(c for c in git.calls if c.startswith("git add"))
        for path in ("CHANGELOG.md", ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json",
                     "plugins/dev/.claude-plugin/plugin.json", "plugins/dev/.codex-plugin/plugin.json"):
            self.assertIn(path, add)

    def test_declined_push_leaves_commit_and_tag_local(self) -> None:
        git = FakeGit()
        self.run_release(git, answers=["y", "n"])
        self.assertIn("git tag -s v0.2.0 -m Release v0.2.0", git.calls)
        self.assertFalse(any(c.startswith("git push") for c in git.calls))

    def test_push_flag_skips_the_push_question(self) -> None:
        git = FakeGit()
        self.run_release(git, answers=["y"], push=True)
        self.assertIn("git push origin v0.2.0", git.calls)

    def test_declined_commit_restores_files(self) -> None:
        git = FakeGit()
        self.run_release(git, answers=["n"])
        self.assertFalse(any(c.startswith("git commit") for c in git.calls))
        self.assertTrue(any(c.startswith("git checkout --") for c in git.calls))
        self.assertTrue(any(c.startswith("git clean") and "CHANGELOG.md" in c for c in git.calls))

    def test_dry_run_changes_nothing(self) -> None:
        git = FakeGit()
        self.run_release(git, answers=[], dry_run=True)
        self.assertEqual(manifests.check_versions(self.root, tag="v0.1.0"), [])
        mutating = ("git cliff --tag", "git add", "git commit", "git tag -s", "git push")
        self.assertFalse(any(c.startswith(mutating) for c in git.calls))


if __name__ == "__main__":
    unittest.main()
