"""Structure tests for the Astral Planner skill repository (standard library only)."""

import json
import os
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "skills" / "astral-planner"
LINK = re.compile(r"\[[^\]]*\]\(([^)\s#]+)(?:#[^)]*)?\)")
# Local machine paths. Add private names for a pre-push sweep with ASTRAL_PRIVATE_TERMS=a,b.
LOCAL_PATHS = (
    re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]:[\/][^\s\"'`]+"),
    re.compile(r"(?:/Users/|/home/)[^\s/\"'`]+"),
)
EXTRA_PRIVATE = tuple(t.strip().lower() for t in os.environ.get("ASTRAL_PRIVATE_TERMS", "").split(",") if t.strip())
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert match, "SKILL.md needs YAML frontmatter"
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def tracked_text_files():
    skip = {".git", "__pycache__", ".venv"}
    for path in REPO.rglob("*"):
        if path.is_file() and not skip & set(path.parts):
            yield path


class SkillFormat(unittest.TestCase):
    def test_frontmatter(self):
        fields = frontmatter(read(SKILL / "SKILL.md"))
        self.assertEqual({"name", "description"}, set(fields))
        self.assertEqual(SKILL.name, fields["name"])
        self.assertRegex(fields["name"], NAME.pattern + r"\Z")
        self.assertLessEqual(len(fields["name"]), 64)
        description = fields["description"]
        self.assertTrue(description)
        self.assertLessEqual(len(description), 1024)
        self.assertNotRegex(description, r"[<>]")
        self.assertNotIn(": ", description, "quote the description if it needs a colon")

    def test_body_length(self):
        self.assertLess(len(read(SKILL / "SKILL.md").splitlines()), 500)

    def test_openai_yaml(self):
        text = read(SKILL / "agents" / "openai.yaml")
        short = re.search(r'short_description: "([^"]+)"', text).group(1)
        self.assertTrue(25 <= len(short) <= 64, len(short))
        prompt = re.search(r'default_prompt: "([^"]+)"', text).group(1)
        self.assertIn("$astral-planner", prompt)

    def test_every_step_ends_with_done_when(self):
        body = read(SKILL / "SKILL.md")
        steps = re.split(r"^## \d\. ", body, flags=re.M)[1:]
        self.assertEqual(6, len(steps))
        for step in steps:
            with self.subTest(step=step.splitlines()[0]):
                self.assertTrue("**Done when**" in step or "Repeat until" in step)

    def test_templates_carry_a_fill_comment(self):
        for path in (SKILL / "assets" / "templates").glob("*.md"):
            with self.subTest(template=path.name):
                self.assertIn("<!-- Fill:", read(path))

    def test_proof_of_concept_is_wired_in(self):
        body = read(SKILL / "SKILL.md")
        self.assertIn("docs/proof-of-concept/", body)
        for name in ("poc-index.md", "poc-brief.md", "proof-of-concept.md"):
            self.assertIn(name, body)
        self.assertIn("docs/proof-of-concept/", read(SKILL / "assets/templates/AGENTS.md"))

    def test_public_component_zero_trace_is_wired_in(self):
        body = read(SKILL / "SKILL.md")
        self.assertIn("planned-public", body)
        self.assertIn("info/exclude", body)
        self.assertIn("zero-trace", body)
        self.assertIn("info/exclude", read(SKILL / "references/skills.md"))
        self.assertIn("info/exclude", read(SKILL / "assets/templates/workspace.md"))
        self.assertIn("Visibility", read(SKILL / "assets/templates/AGENTS.md"))


class Links(unittest.TestCase):
    def markdown_files(self):
        # Templates link to paths in the destination workspace, so they are skipped.
        skill = [p for p in SKILL.rglob("*.md") if "templates" not in p.parts]
        return skill + [REPO / "README.md"]

    def test_relative_links_resolve(self):
        for path in self.markdown_files():
            for target in LINK.findall(re.sub(r"```.*?```", "", read(path), flags=re.S)):
                if re.match(r"[a-z]+:", target):
                    continue
                with self.subTest(file=path.relative_to(REPO), target=target):
                    self.assertTrue((path.parent / target).exists())

    def test_every_resource_is_linked_from_skill_md(self):
        body = read(SKILL / "SKILL.md")
        for folder in ("references", "assets/templates"):
            for path in (SKILL / folder).glob("*.md"):
                with self.subTest(resource=path.name):
                    self.assertIn(f"{folder}/{path.name}", body)


class Hygiene(unittest.TestCase):
    def test_no_local_paths_or_archives(self):
        for path in tracked_text_files():
            self.assertNotEqual(".zip", path.suffix, path)
            if path.suffix in {".md", ".json", ".yaml", ".yml", ".py"} and path != Path(__file__).resolve():
                text = read(path)
                for pattern in LOCAL_PATHS:
                    with self.subTest(file=path.relative_to(REPO), pattern=pattern.pattern):
                        self.assertIsNone(pattern.search(text))
                for term in EXTRA_PRIVATE:
                    with self.subTest(file=path.relative_to(REPO), term=term):
                        self.assertNotIn(term, text.lower())

    def test_no_dist_folder_and_no_em_dashes(self):
        self.assertFalse((REPO / "dist").exists())
        for path in SKILL.rglob("*.md"):
            with self.subTest(file=path.relative_to(REPO)):
                self.assertNotIn("\u2014", read(path))

    def test_templates_use_single_brace_placeholders(self):
        for path in (SKILL / "assets" / "templates").glob("*.md"):
            with self.subTest(template=path.name):
                self.assertNotIn("{{", read(path))

    def test_lf_line_endings(self):
        for path in tracked_text_files():
            if path.suffix in {".md", ".json", ".yaml", ".yml", ".py"}:
                with self.subTest(file=path.relative_to(REPO)):
                    self.assertNotIn(b"\r\n", path.read_bytes())


class Manifests(unittest.TestCase):
    def test_plugin_and_marketplace(self):
        plugin = json.loads(read(REPO / ".claude-plugin" / "plugin.json"))
        market = json.loads(read(REPO / ".claude-plugin" / "marketplace.json"))
        self.assertEqual("astral-planner", plugin["name"])
        self.assertEqual("MIT", plugin["license"])
        entry = market["plugins"][0]
        self.assertEqual("./", entry["source"])
        self.assertTrue((REPO / "skills" / entry["name"] / "SKILL.md").is_file())
        self.assertEqual(plugin["name"], entry["name"])
        self.assertNotIn("version", entry)
        self.assertTrue((REPO / "LICENSE").is_file())


if __name__ == "__main__":
    unittest.main()
