#!/usr/bin/env python3
"""Validate the DevArchitect AI Skill package and evaluation files."""

from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "devarchitect-ai"
SKILL = SKILL_DIR / "SKILL.md"


def fail(message):
    print("FAIL: " + message)
    sys.exit(1)


def read_text(path):
    try:
        return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeError) as error:
        fail("Cannot read {}: {}".format(path.relative_to(ROOT), error))


if not SKILL.is_file():
    fail("Missing skills/devarchitect-ai/SKILL.md")

content = read_text(SKILL)

if not content.startswith("---\n"):
    fail("SKILL.md must begin with YAML frontmatter")

parts = content.split("---", 2)
if len(parts) != 3:
    fail("Could not parse frontmatter delimiters")

frontmatter = parts[1]

for field in ("name", "description"):
    if not re.search(r"(?m)^{}\s*:\s*\S".format(field), frontmatter):
        fail("Missing or empty frontmatter field: " + field)

name_match = re.search(r"(?m)^name:\s*(\S+)\s*$", frontmatter)
if not name_match or name_match.group(1) != SKILL_DIR.name:
    fail("Skill name must match its directory name: " + SKILL_DIR.name)

if len(frontmatter) > 2000:
    fail("Frontmatter is unusually long; review host limits")

required_files = [
    ROOT / "README.md",
    ROOT / "CHANGELOG.md",
    ROOT / "LICENSE",
    ROOT / "docs" / "compatibility.md",
    ROOT / "evals" / "test-cases.json",
    ROOT / "evals" / "evaluation-rubric.md",
]

for path in required_files:
    if not path.is_file():
        fail("Missing required file: " + str(path.relative_to(ROOT)))

required_dirs = [
    SKILL_DIR / "references",
    SKILL_DIR / "templates",
    ROOT / "evals",
]

for directory in required_dirs:
    if not directory.is_dir():
        fail("Missing directory: " + str(directory.relative_to(ROOT)))

# Verify every reference/template Markdown path explicitly mentioned in SKILL.md.
referenced_paths = set(
    re.findall(r"`((?:references|templates)/[^`]+\.md)`", content)
)

if not referenced_paths:
    fail("No reference or template paths found in SKILL.md")

for relative_path in sorted(referenced_paths):
    target = SKILL_DIR / relative_path
    if not target.is_file():
        fail("Broken Skill reference: " + relative_path)

# Validate all JSON evaluation files.
json_files = sorted((ROOT / "evals").glob("*.json"))

if not json_files:
    fail("No JSON evaluation files found in evals/")

for path in json_files:
    try:
        json.loads(read_text(path))
    except json.JSONDecodeError as error:
        fail(
            "Invalid JSON in {} at line {}, column {}: {}".format(
                path.relative_to(ROOT),
                error.lineno,
                error.colno,
                error.msg,
            )
        )

print("PASS: Skill frontmatter and package structure")
print("PASS: {} referenced Markdown files".format(len(referenced_paths)))
print("PASS: {} JSON evaluation files".format(len(json_files)))
print("NOTE: This validator does not test agent behavior or host compatibility.")
