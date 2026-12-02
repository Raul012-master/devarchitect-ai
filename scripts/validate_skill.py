#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "devarchitect-ai" / "SKILL.md"

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)

if not SKILL.is_file():
    fail(f"Missing {SKILL.relative_to(ROOT)}")

content = SKILL.read_text(encoding="utf-8")
if not content.startswith("---\n"):
    fail("SKILL.md must begin with YAML frontmatter")

parts = content.split("---", 2)
if len(parts) < 3:
    fail("Could not parse frontmatter delimiters")

frontmatter = parts[1]
for field in ("name", "description"):
    if not re.search(rf"(?m)^{field}:\s*\S", frontmatter):
        fail(f"Missing or empty frontmatter field: {field}")

name = re.search(r"(?m)^name:\s*(\S+)\s*$", frontmatter).group(1)
if name != "devarchitect-ai":
    fail("Skill name must match the directory name: devarchitect-ai")

if len(frontmatter) > 2000:
    fail("Frontmatter is unusually long; review host limits")

required_dirs = [
    ROOT / "skills" / "devarchitect-ai" / "references",
    ROOT / "skills" / "devarchitect-ai" / "templates",
    ROOT / "evals",
]
for directory in required_dirs:
    if not directory.is_dir():
        fail(f"Missing directory: {directory.relative_to(ROOT)}")

print("PASS: basic DevArchitect AI package structure and frontmatter checks")
print("NOTE: this validator does not test agent behavior or host compatibility")
