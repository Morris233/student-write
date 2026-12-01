import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "student-write"
TEXT_SUFFIXES = {"", ".json", ".md", ".py", ".yaml", ".yml"}


class SkillStructureTests(unittest.TestCase):
    def test_entrypoint_follows_project_structure(self):
        source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        start, frontmatter, body = source.split("---\n", 2)
        self.assertEqual(start, "")
        self.assertIn(f"name: {SKILL.name}", frontmatter.splitlines())
        self.assertRegex(SKILL.name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertIn("license: MIT", frontmatter.splitlines())
        self.assertIn("description:", frontmatter)
        self.assertIn("本科", frontmatter)
        self.assertTrue(body.strip())
        self.assertLessEqual(len(body.splitlines()), 100)
        self.assertNotRegex(source, r"\[TODO[^\]]*\]|\[TBD\]|\{\{[^}]+}}")

    def test_skill_is_self_contained_and_utf8(self):
        allowed = {"SKILL.md", "LICENSE", "references", "scripts"}
        actual = {entry.name for entry in SKILL.iterdir()}
        self.assertEqual(actual, allowed)
        for path in SKILL.rglob("*"):
            if path.is_file() and path.suffix in TEXT_SUFFIXES:
                with self.subTest(file=path.relative_to(ROOT)):
                    self.assertTrue(path.read_text(encoding="utf-8").strip())
                    self.assertFalse(path.is_symlink())
        self.assertEqual(
            (SKILL / "LICENSE").read_bytes(),
            (ROOT / "LICENSE").read_bytes(),
        )

    def test_cases_have_unique_ids_and_complete_assertions(self):
        cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 30)
        ids = set()
        triggers = set()
        for case in cases:
            with self.subTest(case=case.get("id")):
                ident = case["id"]
                self.assertRegex(ident, r"^SW-[0-9]{2}$")
                self.assertNotIn(ident, ids)
                ids.add(ident)
                for field in ("category", "prompt", "context", "evaluation_criteria"):
                    self.assertTrue(isinstance(case[field], str) and case[field].strip())
                for field in ("expected_behaviors", "prohibited_behaviors"):
                    self.assertIsInstance(case[field], list)
                    self.assertTrue(case[field])
                    self.assertTrue(all(isinstance(item, str) and item.strip()
                                        for item in case[field]))
                triggers.add(case["expected_trigger"])
        self.assertEqual(triggers, {"auto", "explicit", "never"})

    def test_authored_examples_cover_required_sections(self):
        examples = ROOT / "examples"
        files = [path for path in examples.glob("*.md") if path.name != "README.md"]
        self.assertGreaterEqual(len(files), 7)
        required = {"题目", "任务类型", "用户要求", "较差答案", "问题说明", "目标答案", "改进说明"}
        for example in files:
            with self.subTest(example=example.name):
                source = example.read_text(encoding="utf-8")
                self.assertTrue(required <= set(re.findall(r"^## (.+)$", source, re.M)))
