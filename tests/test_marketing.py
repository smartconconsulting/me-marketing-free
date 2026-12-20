"""Offline regression suite. Run from an extracted product or a checkout."""
import ast
import json
import math
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SKILL = BASE / "skills" / "me-marketing-free"
ENTRY = SKILL / "SKILL.md"
SCRIPT = SKILL / "scripts" / "funnel.py"
GUIDES = {"positioning", "outreach", "offers", "international", "conversion", "measurement"}
REFERENCES = GUIDES | {"principles", "persuasion", "attention"}
REFS = SKILL / "references"


def run(*args):
    with tempfile.TemporaryDirectory() as folder:
        return subprocess.run([sys.executable, "-I", "-B", str(SCRIPT), *args],
                              capture_output=True, encoding="utf-8", cwd=folder, timeout=6)


def data(*args):
    result = run(*args)
    if result.returncode or result.stderr:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def files():
    return [f for f in BASE.rglob("*") if f.is_file()
            and not set(f.relative_to(BASE).parts) & {".git", "__pycache__", ".agents", "node_modules", ".venv"}
            and f.name not in {".DS_Store", "skills-lock.json"}]


class Funnel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full = data("leads=100", "replies=12", "meetings=5", "sales=2")

    def reject(self, *args):
        r = run(*args)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertIn("error", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_step(self):
        self.assertEqual([round(x["step"]["percent"], 2) for x in self.full["steps"]],
                         [12, 41.67, 40])

    def test_overall(self):
        self.assertEqual(self.full["overall"]["percent"], 2)
        self.assertEqual([x["overall"]["percent"] for x in self.full["steps"]], [12, 5, 2])

    def test_loss_conservation(self):
        self.assertEqual([x["lost"] for x in self.full["steps"]], [88, 7, 3])
        self.assertEqual(sum(x["lost"] for x in self.full["steps"]) + 2, self.full["initial"])

    def test_labels(self):
        x = self.full["steps"][1]
        self.assertEqual((x["from"], x["to"], x["entered"], x["advanced"]),
                         ("replies", "meetings", 12, 5))

    def test_interval_reference(self):
        a, b = data("a=10", "b=5")["overall"]["wilson_95"]
        self.assertAlmostEqual(a, 23.6593, places=3)
        self.assertAlmostEqual(b, 76.3407, places=3)

    def test_interval_bounds(self):
        for n in (0, 1, 9, 10):
            x = data("a=10", "b=" + str(n))["overall"]
            lo, hi = x["wilson_95"]
            self.assertTrue(0 <= lo <= x["percent"] <= hi <= 100)

    def test_zero_base(self):
        self.assertEqual(data("a=0", "b=0")["overall"], {"percent": None, "wilson_95": None})

    def test_zero_later(self):
        r = data("a=6", "b=0", "c=0")["steps"][-1]
        self.assertIsNone(r["step"]["percent"])
        self.assertEqual(r["overall"]["percent"], 0)

    def test_unicode(self):
        r = data("görüşme=8", "satış=4")
        self.assertEqual(r["steps"][0]["to"], "satış")
        self.assertEqual(r["overall"]["percent"], 50)

    def test_maximum(self):
        r = data("a=999999999999999", "b=123")
        self.assertTrue(all(math.isfinite(x) for x in r["overall"]["wilson_95"]))

    def test_counts_required(self):
        self.reject()
        self.reject("a=10")

    def test_increasing(self):
        self.reject("a=10", "b=5", "c=6")

    def test_negative(self):
        self.reject("a=1", "b=-1")

    def test_non_integer(self):
        for value in ("1.2", "1e2", " ", "NaN", "1=1", ""):
            with self.subTest(value=value):
                self.reject("a=8", "b=" + value)

    def test_count_limit(self):
        self.reject("a=1" + "0" * 15, "b=0")

    def test_duplicate(self):
        self.reject("Trial=4", "trial=2")

    def test_canonical_duplicate(self):
        self.reject("é=3", "e\u0301=1")

    def test_malformed_labels(self):
        for label in ("", "a b", "../x", "a" * 65, "$x"):
            with self.subTest(label=label):
                self.reject("a=8", label + "=1")


class Package(unittest.TestCase):
    def test_exclusive_entry(self):
        self.assertEqual(list((BASE / "skills").rglob("SKILL.md")), [ENTRY])

    def test_frontmatter(self):
        text = ENTRY.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        meta, body = text[4:].split("\n---\n", 1)
        self.assertIn("name: " + SKILL.name + "\n", meta)
        self.assertRegex(SKILL.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(SKILL.name), 64)
        self.assertIn('version: "1.1.0-dev"', meta)
        desc = re.search(r'^description: "(.+)"$', meta, re.M).group(1)
        self.assertTrue(1 <= len(desc) <= 1024)
        self.assertLess(len(body.splitlines()), 100)

    def test_interface(self):
        ui = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$" + SKILL.name, ui)
        self.assertIn("allow_implicit_invocation: true", ui)
        self.assertNotIn("dependencies:", ui)

    def test_self_contained(self):
        expected = {"SKILL.md", "agents/openai.yaml", "scripts/funnel.py"}
        expected |= {"references/" + n + ".md" for n in REFERENCES}
        self.assertEqual({p.relative_to(SKILL).as_posix() for p in files() if SKILL in p.parents}, expected)

    def test_routing(self):
        refs = re.findall(r"\]\(references/([a-z]+)\.md\)", ENTRY.read_text(encoding="utf-8"))
        self.assertCountEqual(refs, REFERENCES)

    def test_persuasion_checks(self):
        t = (REFS / "persuasion.md").read_text(encoding="utf-8")
        checks = ["Reciprocity", "Commitment and consistency", "Social proof",
                  "Liking", "Authority", "Scarcity"]
        headings = re.findall(r"^## (.+)$", t, re.M)
        self.assertEqual(headings[:6], checks)
        self.assertIn("Robert B. Cialdini", t)
        self.assertIn("978-0-06-189990-4", t)
        for name in ("offers", "outreach", "conversion"):
            with self.subTest(guide=name):
                self.assertIn("](persuasion.md)", (REFS / (name + ".md")).read_text(encoding="utf-8"))

    def test_pre_suasion_is_accessible(self):
        entry = ENTRY.read_text(encoding="utf-8")
        self.assertIn("Pre-Suasion", entry.split("---", 2)[1])
        for name in ("outreach", "positioning", "conversion", "measurement", "persuasion"):
            with self.subTest(guide=name):
                self.assertIn("](attention.md)", (REFS / (name + ".md")).read_text(encoding="utf-8"))
        for name in ("README.md", "README.tr.md"):
            self.assertIn("](skills/me-marketing-free/references/attention.md)",
                          (BASE / name).read_text(encoding="utf-8"))

    def test_pre_suasion_scope(self):
        guide = (REFS / "attention.md").read_text(encoding="utf-8")
        self.assertIn("978-1-5011-0981-2", guide)
        self.assertIn("unity as a seventh principle", guide.lower())
        self.assertIn("](persuasion.md)", guide)
        self.assertIn("](measurement.md)", guide)
        rows = [row.split("|")[1].strip() for row in guide.splitlines() if row.startswith("| ")]
        self.assertIn("Test an unaided first impression", rows)
        self.assertIn("Demonstrate a feature", rows)
        self.assertIn("Invite a contribution", rows)

    def test_documented_version(self):
        version = re.search(r'^  version: "(.+)"$', ENTRY.read_text(encoding="utf-8"), re.M).group(1)
        for name in ("README.md", "README.tr.md"):
            t = (BASE / name).read_text(encoding="utf-8")
            self.assertIn("v" + version + " ·", t)
            self.assertIn("](skills/me-marketing-free/references/persuasion.md)", t)
        self.assertIn("## " + version + " ·", (BASE / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_guides(self):
        for name in GUIDES:
            t = (REFS / (name + ".md")).read_text(encoding="utf-8")
            sections = re.split(r"^## (.+)$", t, flags=re.M)
            self.assertEqual(sections[1::2], ["When to use", "Required information",
                             "Decision framework", "Fictional example", "Common mistakes",
                             "Recommended output", "Limitations"])
            self.assertTrue(all(len(x.strip()) > 40 for x in sections[2::2]), name)
            self.assertIn("3. ", sections[6])

    def test_principles(self):
        t = (REFS / "principles.md").read_text(encoding="utf-8")
        rows = re.findall(r"^(\d+)\. \*\*(.+?)\*\* (.+)$", t, re.M)
        self.assertEqual([int(i) for i, _, _ in rows], list(range(1, 16)))
        self.assertEqual(len({label for _, label, _ in rows}), 15)

    def test_internal_questions(self):
        t = ENTRY.read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^\d\. (.+\?)$", t, re.M),
                         ["Who are you?", "What do you offer?", "What is in it for me?",
                          "Why should I trust you?", "What should I do next?"])

    def test_links(self):
        for f in files():
            if f.suffix != ".md":
                continue
            t = f.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", t):
                if link.startswith("https://") and SKILL not in f.parents:
                    continue
                root = SKILL if SKILL in f.parents else BASE
                target = (f.parent / link).resolve()
                self.assertTrue(root in target.parents and target.is_file(), (f, link))

    def test_examples(self):
        examples = list((BASE / "examples").glob("*.md"))
        self.assertEqual(len(examples), 6)
        for f in examples:
            self.assertIn("Fictional brief", f.read_text(encoding="utf-8"))
            self.assertIn("examples/" + f.name, (BASE / "README.md").read_text(encoding="utf-8"))

    def test_documents(self):
        for f in ("LICENSE", "README.md", "README.tr.md", "CONTRIBUTING.md", "SECURITY.md",
                  "CHANGELOG.md", "docs/installation.md", "docs/faq.md", "docs/usage.md",
                  "tests/scenarios.md"):
            self.assertGreater((BASE / f).stat().st_size, 160)

    def test_script_dependencies(self):
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        imports = {item.name for n in ast.walk(tree) if isinstance(n, ast.Import) for item in n.names}
        self.assertLessEqual(imports, {"argparse", "math", "json", "re", "unicodedata"})
        self.assertFalse(any(isinstance(n, ast.ImportFrom) for n in ast.walk(tree)))

    def test_portable(self):
        for f in files():
            t = f.read_text(encoding="utf-8")
            self.assertNotRegex(t, r"(?:/Us[e]rs/|/ho[m]e/|/priva[t]e/tmp/|[A-Z]:\\Users\\)")
            self.assertNotRegex(t, r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
            self.assertNotRegex(t, r"(?i)(?:BEGIN (?:RSA )?PRIVATE KEY|gh[p]_[A-Za-z0-9]{30,})")

    def test_no_hidden_dependencies(self):
        for f in files():
            if SKILL in f.parents:
                self.assertNotRegex(f.read_text(encoding="utf-8"), r"(?i)https?://|smartcon[-/]|\.codex/|\.agents/|AGENTS\.md")
                mentions = re.findall(r"\$([a-z][\w-]*)", f.read_text(encoding="utf-8"))
                self.assertLessEqual(set(mentions), {SKILL.name})

    def test_distribution(self):
        for f in files():
            self.assertFalse(f.is_symlink())
            self.assertTrue(f in {BASE / ".gitignore", BASE / "LICENSE"} or f.suffix in {".md", ".py", ".svg", ".yaml"}, f)
            self.assertNotIn(b"\x00", f.read_bytes())
            self.assertLess(f.stat().st_size, 100000)
        self.assertFalse(any(p.is_symlink() for p in SKILL.rglob("*")))

    def test_static_svg(self):
        for name in ("logo", "banner"):
            root = ET.parse(BASE / "assets" / (name + ".svg")).getroot()
            self.assertIn("viewBox", root.attrib)
            for elem in root.iter():
                self.assertIn(elem.tag.split("}")[-1], {"svg", "title", "g", "path", "rect", "text"})
                for attr, val in elem.attrib.items():
                    self.assertFalse(attr.startswith("on") or "href" in attr or "url(" in val)


if __name__ == "__main__":
    unittest.main()
