#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail if README.md drifts from the repository README template.

The template (README-TEMPLATE.md in sebastienrousseau/standards) fixes
the level-2 headings and their order, and forbids an unresolved
{{VARIABLE}} in a published README. Both decay silently in review, so
CI checks them. Code is skipped: a token or heading inside a code
block is an example, not a gap.

Usage: check-readme.py [PATH]   (default: README.md at the repo root)
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECT = "oxml-lsp"
HEADINGS = [
    "Contents",
    "Install",
    "Requirements",
    "Quick Start",
    f"The {PROJECT} ecosystem",
    "Capabilities at a glance",
    "Ecosystem comparison",
    "Benchmarks",
    "Features",
    "Configuration",
    "Examples",
    f"When not to use {PROJECT}",
    "Development",
    "Security",
    "Documentation",
    "Stability guarantees",
    "License",
]
FENCED = re.compile(r"(?ms)^```.*?^```")
INLINE = re.compile(r"`[^`\n]*`")
TOKEN = re.compile(r"\{\{[A-Z0-9_]+\}\}")


def problems(text: str) -> list[str]:
    """Every way `text` departs from the template, or [] when it matches."""
    prose = INLINE.sub("", FENCED.sub("", text))
    found = []
    actual = re.findall(r"(?m)^## (.+?)\s*$", prose)
    if actual != HEADINGS:
        found.append(f"level-2 headings are {actual}, expected {HEADINGS}")
    for token in sorted(set(TOKEN.findall(prose))):
        found.append(f"unresolved template variable {token}")
    if f'<h1 align="center">{PROJECT}</h1>' not in text:
        found.append("centered project h1 missing")
    return found


def main() -> int:
    path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "README.md"
    issues = problems(path.read_text(encoding="utf-8"))
    for issue in issues:
        print(f"{path.name}: {issue}", file=sys.stderr)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
