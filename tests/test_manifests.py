import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import manifests  # noqa: E402


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, data: dict) -> None:
    write(path, json.dumps(data, indent=2) + "\n")


def make_repo(root: Path, version: str = "0.1.0") -> None:
    write_json(
        root / ".claude-plugin/marketplace.json",
        {"name": "m", "plugins": [{"name": "dev", "source": "./plugins/dev", "version": version}]},
    )
    write_json(
        root / ".agents/plugins/marketplace.json",
        {"name": "m", "plugins": [{"name": "dev", "version": version}]},
    )
    write_json(root / "plugins/dev/.claude-plugin/plugin.json", {"name": "dev", "version": version})
    write_json(root / "plugins/dev/.codex-plugin/plugin.json", {"name": "dev", "version": version})
    write(
        root / "plugins/dev/skills/good/SKILL.md",
        "---\nname: good\ndescription: Does a thing. Use when asked.\n---\n\n# Good\n",
    )


class SkillChecks(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        make_repo(self.root)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def skill(self, name: str, frontmatter: str) -> None:
        write(self.root / f"plugins/dev/skills/{name}/SKILL.md", f"---\n{frontmatter}---\n\nbody\n")

    def test_valid_repo_has_no_errors(self) -> None:
        self.assertEqual(manifests.check_skills(self.root), [])

    def test_name_must_match_folder(self) -> None:
        self.skill("alpha", "name: beta\ndescription: x\n")
        self.assertTrue(any("alpha" in e and "name" in e for e in manifests.check_skills(self.root)))

    def test_only_portable_keys_allowed(self) -> None:
        self.skill("alpha", "name: alpha\ndescription: x\nallowed-tools: Bash\n")
        self.assertTrue(any("allowed-tools" in e for e in manifests.check_skills(self.root)))

    def test_description_required(self) -> None:
        self.skill("alpha", "name: alpha\n")
        self.assertTrue(any("description" in e for e in manifests.check_skills(self.root)))

    def test_unquoted_colon_in_value_is_rejected(self) -> None:
        self.skill("alpha", "name: alpha\ndescription: Commits: writes them\n")
        self.assertTrue(any("colon" in e for e in manifests.check_skills(self.root)))

    def test_quoted_colon_is_fine(self) -> None:
        self.skill("alpha", 'name: alpha\ndescription: "Commits: writes them"\n')
        self.assertEqual(manifests.check_skills(self.root), [])

    def test_missing_frontmatter(self) -> None:
        write(self.root / "plugins/dev/skills/alpha/SKILL.md", "# no frontmatter\n")
        self.assertTrue(any("frontmatter" in e for e in manifests.check_skills(self.root)))


class VersionChecks(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        make_repo(self.root)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_versions_in_sync(self) -> None:
        self.assertEqual(manifests.check_versions(self.root), [])

    def test_version_drift_is_reported(self) -> None:
        write_json(self.root / "plugins/dev/.codex-plugin/plugin.json", {"name": "dev", "version": "0.2.0"})
        errors = manifests.check_versions(self.root)
        self.assertTrue(any(".codex-plugin" in e for e in errors))

    def test_tag_must_match_version(self) -> None:
        self.assertEqual(manifests.check_versions(self.root, tag="v0.1.0"), [])
        self.assertTrue(manifests.check_versions(self.root, tag="v0.2.0"))

    def test_bump_updates_every_manifest(self) -> None:
        manifests.bump(self.root, "1.2.3")
        self.assertEqual(manifests.check_versions(self.root, tag="v1.2.3"), [])

    def add_external_plugin(self) -> None:
        for marketplace, source in (
            (".claude-plugin/marketplace.json", {"source": "git-subdir", "url": "o/ext", "path": "plugins/ext"}),
            (".agents/plugins/marketplace.json", {"source": "git-subdir", "url": "https://github.com/o/ext.git", "path": "plugins/ext"}),
        ):
            path = self.root / marketplace
            data = json.loads(path.read_text(encoding="utf-8"))
            data["plugins"].append({"name": "ext", "source": source})
            write_json(path, data)

    def test_external_plugin_keeps_its_own_version(self) -> None:
        self.add_external_plugin()
        self.assertEqual(manifests.check_versions(self.root, tag="v0.1.0"), [])
        manifests.bump(self.root, "1.2.3")
        for marketplace in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            data = json.loads((self.root / marketplace).read_text(encoding="utf-8"))
            ext = next(p for p in data["plugins"] if p["name"] == "ext")
            self.assertNotIn("version", ext, marketplace)

    def test_bump_rejects_non_semver(self) -> None:
        with self.assertRaises(ValueError):
            manifests.bump(self.root, "1.2")


if __name__ == "__main__":
    unittest.main()
