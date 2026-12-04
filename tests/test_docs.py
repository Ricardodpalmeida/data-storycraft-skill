"""Developer-only regression checks; behavioral grading stays separate."""
import importlib.util
import json
from decimal import Decimal
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_docs", ROOT / "scripts/check_docs.py")
docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(docs)


class DocumentationTests(unittest.TestCase):
    def test_current_documentation(self):
        self.assertEqual(docs.check(), [])

    def test_frontmatter_boundaries_fields_and_duplicates(self):
        valid = "---\nname: data-storycraft\nlicense: MIT-0\ndescription: Explanatory visuals.\n---\n# Skill\n"
        self.assertEqual(docs.frontmatter_errors(valid), [])
        for invalid in [valid.replace("---", "----", 1),
                        valid.replace("license: MIT-0\n", ""),
                        valid.replace("license: MIT-0", "license: MIT-0\nlicense: MIT-0"),
                        valid.replace("Explanatory visuals.", "A field: invalid YAML scalar")]:
            with self.subTest(invalid=invalid):
                self.assertTrue(docs.frontmatter_errors(invalid))

    def test_description_requires_nonempty_nonboolean_scalar(self):
        template = "---\nname: data-storycraft\nlicense: MIT-0\ndescription: {}\n---\n"
        for value in ["", " ", "   ", "false", "true", "FALSE", "True", " true "]:
            with self.subTest(value=value):
                self.assertTrue(docs.frontmatter_errors(template.format(value)))
        self.assertEqual(docs.frontmatter_errors(template.format("False alarms and trends.")), [])

    def test_relative_links_fragments_and_fenced_examples(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            root = Path(folder)
            (root / "target.md").write_text("# A heading\n", encoding="utf-8")
            page = root / "README.md"
            page.write_text('[ok](target.md#a-heading)\n<img src="target.md">\n'
                            '[remote](https://example.org/no-probe)\n'
                            '```md\n[example](missing.md)\n```\n', encoding="utf-8")
            self.assertEqual(docs.link_errors(page, root), [])
            page.write_text('[bad](target.md#absent) [bad](missing.md)', encoding="utf-8")
            self.assertEqual(len(docs.link_errors(page, root)), 2)

    def test_new_case_inventory_and_calculation_oracles(self):
        cases = json.loads((ROOT / "evals/heldout/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            self.assertIsInstance(case["load_skill"], bool)
            self.assertTrue(case["prompt"].strip())
            self.assertTrue(case["outcomes"])
        self.assertGreaterEqual(sum(not case["load_skill"] for case in cases), 2)
        # Verify the authored numeric oracle, not any model's performance.
        cost = next(case for case in cases if case["id"] == "cost-reconciliation-pt")
        savings = (Decimal("4.80") - Decimal("3.90")) * 800000
        gap = Decimal("900000") - savings
        relative_drop = (Decimal(82) - 79) / 82 * 100
        self.assertIn(f"€{savings:,.0f}", cost["outcomes"][0])
        self.assertIn(f"€{gap:,.0f}", cost["outcomes"][0])
        self.assertIn(f"{relative_drop:.2f}%", cost["outcomes"][1])

    def test_plotting_starter_is_valid_python(self):
        text = (ROOT / docs.SKILL / "reference/plotting.md").read_text(encoding="utf-8")
        code = re.search(r"```python\n(.*?)```", text, re.S).group(1)
        compile(code, "plotting.md", "exec")
        # Syntax checks do not claim a rendered visual inspection.

    def test_real_package_workflow_excludes_developer_pollution(self):
        # Run the public CLI in a disposable copy, leaving no archive in the tree.
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            root = Path(folder)
            shutil.copytree(ROOT / "skill", root / "skill")
            (root / "scripts").mkdir()
            shutil.copy2(ROOT / "scripts/package.sh", root / "scripts/package.sh")
            skill = root / docs.SKILL
            for name in [".venv/pyvenv.cfg", "__pycache__/cached.pyc",
                         "tests/test_dev.py", "requirements-dev.txt", "scratch.log"]:
                path = skill / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("synthetic developer artifact", encoding="utf-8")
            subprocess.run(["bash", str(root / "scripts/package.sh")], check=True,
                           capture_output=True, text=True)
            with zipfile.ZipFile(root / "dist/data-storycraft.zip") as archive:
                self.assertIsNone(archive.testzip())
                expected = {"data-storycraft/SKILL.md", "data-storycraft/README.md",
                            "data-storycraft/LICENSE.txt"}
                expected.update("data-storycraft/reference/" + p.name
                                for p in (skill / "reference").glob("*.md"))
                self.assertEqual(set(archive.namelist()), expected)
                self.assertEqual(archive.read("data-storycraft/SKILL.md"),
                                 (skill / "SKILL.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
