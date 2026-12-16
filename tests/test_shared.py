import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import shared  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.plugin = self.root / "plugins/dev"
        self.write("shared/interview.md", "rules\n")
        self.write("skills/clarify/SKILL.md", "Read [the rules](references/interview.md).\n")
        self.write("skills/commit/SKILL.md", "Nothing shared here.\n")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        path = self.plugin / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def copy_of(self, skill: str) -> Path:
        return self.plugin / "skills" / skill / "references/interview.md"


class Sync(Base):
    def test_copies_into_a_skill_that_links_the_file(self) -> None:
        shared.sync(self.root)
        self.assertEqual(self.copy_of("clarify").read_text(encoding="utf-8"), "rules\n")

    def test_leaves_other_skills_alone(self) -> None:
        shared.sync(self.root)
        self.assertFalse(self.copy_of("commit").exists())

    def test_replaces_an_outdated_copy(self) -> None:
        self.write("skills/clarify/references/interview.md", "old\n")
        shared.sync(self.root)
        self.assertEqual(self.copy_of("clarify").read_text(encoding="utf-8"), "rules\n")


class Check(Base):
    def test_passes_after_sync(self) -> None:
        shared.sync(self.root)
        self.assertEqual(shared.check(self.root), [])

    def test_reports_a_missing_copy(self) -> None:
        errors = shared.check(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("skills/clarify/references/interview.md", errors[0])

    def test_reports_an_edited_copy(self) -> None:
        shared.sync(self.root)
        self.write("skills/clarify/references/interview.md", "edited by hand\n")
        self.assertEqual(len(shared.check(self.root)), 1)

    def test_reports_a_copy_the_skill_no_longer_links(self) -> None:
        self.write("skills/commit/references/interview.md", "rules\n")
        shared.sync(self.root)
        errors = shared.check(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("skills/commit/references/interview.md", errors[0])


if __name__ == "__main__":
    unittest.main()
