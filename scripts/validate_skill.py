#!/usr/bin/env python3
"""Validate GrowthPilot AI's required files and README links."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "SKILL.md",
    "README.md",
    "references/growth-diagnosis-and-metrics.md",
    "references/acquisition-and-conversion-playbook.md",
    "references/experimentation-and-retention.md",
    "LICENSE",
]

def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)

for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        fail(f"Missing required file: {relative}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", skill, re.S)
if not match:
    fail("SKILL.md must begin with YAML frontmatter.")
frontmatter = match.group(1)
name = re.search(r"^name:\s*([^\s#]+)\s*$", frontmatter, re.M)
description = re.search(r"^description:\s*(.*?)\s*$", frontmatter, re.M)
if not name or name.group(1) != "growthpilot-ai-skill":
    fail("SKILL.md name must be growthpilot-ai-skill.")
if not description or not description.group(1).strip():
    fail("SKILL.md description must be non-empty.")
if len(description.group(1).strip()) > 1024:
    fail("SKILL.md description must be 1024 characters or fewer.")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
if not re.search(r"^#\s+.+", readme, re.M):
    fail("README.md must contain a top-level heading.")

for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme):
    if target.startswith(("http://", "https://", "mailto:", "#")):
        continue
    local_target = target.split("#", 1)[0].split("?", 1)[0]
    if local_target and not (ROOT / local_target).exists():
        fail(f"README link does not resolve: {target}")

print("GrowthPilot AI validation passed.")
