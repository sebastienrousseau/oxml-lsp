#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for check-readme.py: it must reject what it exists to reject."""

import importlib.util
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_readme", HERE / "check-readme.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

GOOD = '<h1 align="center">oxml-lsp</h1>\n' + "".join(
    f"## {h}\n\ntext\n\n" for h in check.HEADINGS
)


class CheckReadme(unittest.TestCase):
    def test_repository_readme_passes(self):
        text = (HERE.parent / "README.md").read_text(encoding="utf-8")
        self.assertEqual(check.problems(text), [])

    def test_template_shape_passes(self):
        self.assertEqual(check.problems(GOOD), [])

    def test_reordered_headings_fail(self):
        swapped = GOOD.replace("## Install\n", "## X\n")
        swapped = swapped.replace("## Requirements\n", "## Install\n")
        swapped = swapped.replace("## X\n", "## Requirements\n")
        self.assertTrue(check.problems(swapped))

    def test_extra_heading_fails(self):
        self.assertTrue(check.problems(GOOD + "## FAQ\n"))

    def test_missing_heading_fails(self):
        self.assertTrue(check.problems(GOOD.replace("## Configuration\n", "")))

    def test_unresolved_token_fails(self):
        self.assertTrue(check.problems(GOOD + "{{PROJECT_NAME}}\n"))

    def test_missing_h1_fails(self):
        self.assertTrue(check.problems(GOOD.replace("<h1", "<h2")))

    def test_token_in_code_is_ignored(self):
        self.assertEqual(check.problems(GOOD + "```text\n{{PROJECT_NAME}}\n```\n"), [])

    def test_heading_in_code_is_ignored(self):
        self.assertEqual(check.problems(GOOD + "```text\n## FAQ\n```\n"), [])


if __name__ == "__main__":
    unittest.main()
