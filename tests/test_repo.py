# ABOUTME: Convention tests over the repository's own files: README, LICENSE, AGENTS.md and code headers.
# ABOUTME: Standard library only, so the declared Test command runs on any checkout with Python 3.

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CODE_SUFFIXES = {
    ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx",
    ".sh", ".go", ".rs", ".java", ".kt", ".cypher", ".sql",
}
SKIP_DIRS = {"node_modules", "__pycache__", "venv", "dist", "build", "target"}
COMMAND_LINE = re.compile(r"^(Test command|E2E command|Pre-report check): `[^`]+`$")


def code_files():
    """Yield every source file in the checkout, skipping hidden and generated trees."""
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if any(part.startswith(".") or part in SKIP_DIRS for part in rel.parts[:-1]):
            continue
        if path.is_file() and path.suffix in CODE_SUFFIXES:
            yield path


def header_lines(path):
    """Return the first two lines after an optional shebang."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines and lines[0].startswith("#!"):
        lines = lines[1:]
    return lines[:2]


class ReadmeTest(unittest.TestCase):
    def test_title_names_the_repo(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "# herb-properties-graph")

    def test_describes_the_graph(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for word in ("property", "compound", "region"):
            self.assertIn(word, text.lower())


class LicenseTest(unittest.TestCase):
    def test_is_apache_2(self):
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", text)
        self.assertIn("Version 2.0, January 2004", text)


class AgentsMdTest(unittest.TestCase):
    def setUp(self):
        self.lines = [
            line for line in (ROOT / "AGENTS.md").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

    def test_declares_a_test_command(self):
        self.assertTrue(any(line.startswith("Test command: `") for line in self.lines))

    def test_holds_only_declared_command_lines(self):
        for line in self.lines:
            self.assertRegex(line, COMMAND_LINE)


class CodeHeaderTest(unittest.TestCase):
    def test_every_code_file_opens_with_two_aboutme_lines(self):
        files = list(code_files())
        self.assertIn(Path(__file__).resolve(), [f.resolve() for f in files])
        for path in files:
            with self.subTest(path=str(path.relative_to(ROOT))):
                lines = header_lines(path)
                self.assertEqual(len(lines), 2)
                for line in lines:
                    self.assertIn("ABOUTME: ", line)


if __name__ == "__main__":
    unittest.main()
