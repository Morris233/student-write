from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "student-write"
LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")


class ReferenceLinkTests(unittest.TestCase):
    def test_local_documentation_links(self):
        docs = list(ROOT.glob("*.md"))
        for folder in (SKILL, ROOT / "examples", ROOT / "evals", ROOT / ".github"):
            docs.extend(folder.rglob("*.md"))
        for source in docs:
            if source.name == "StudentWrite_Codex_Prompt.md":
                continue
            body = source.read_text(encoding="utf-8")
            self.assertTrue(body.strip(), source.name)
            for href in LINK.findall(body):
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(source=source.relative_to(ROOT), link=href):
                    target = (source.parent / unquote(url.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT))
                    if source.is_relative_to(SKILL):
                        self.assertTrue(target.is_relative_to(SKILL))
                    self.assertTrue(target.exists(), f"{source.name} → {href}")

    def test_all_skill_references_are_routed_from_the_entrypoint(self):
        body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        paths = {path for path in LINK.findall(body) if path.startswith("references/")}
        references = {path.relative_to(SKILL).as_posix()
                      for path in (SKILL / "references").glob("*.md")}
        self.assertGreaterEqual(len(references), 7)
        self.assertEqual(paths, references)
