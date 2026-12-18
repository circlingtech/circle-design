#!/usr/bin/env python3
"""Install the Circle Design skill into an Agent Skills directory.

Examples:
  python3 scripts/install_skill.py --project /path/to/project
  python3 scripts/install_skill.py --global
  python3 scripts/install_skill.py --target /path/to/.agents/skills/circle-design --force
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "circle-design"
ITEMS = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "references",
    "templates",
    "assets",
    "scripts",
    "examples",
    "tests",
    "playbooks",
    "checklists",
    "prompts",
    ".github",
]
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", ".pytest_cache")


def resolve_target(args: argparse.Namespace) -> Path:
    choices = sum(bool(value) for value in [args.project, args.global_install, args.target])
    if choices != 1:
        raise SystemExit("Choose exactly one of --project PATH, --global, or --target PATH")
    if args.project:
        return (Path(args.project).expanduser().resolve() / ".agents" / "skills" / SKILL_NAME)
    if args.global_install:
        return Path.home() / ".agents" / "skills" / SKILL_NAME
    return Path(args.target).expanduser().resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", metavar="PATH", help="Install into PATH/.agents/skills/circle-design")
    parser.add_argument("--global", dest="global_install", action="store_true", help="Install into ~/.agents/skills/circle-design")
    parser.add_argument("--target", metavar="PATH", help="Install into an exact target directory")
    parser.add_argument("--force", action="store_true", help="Replace an existing installation")
    parser.add_argument("--dry-run", action="store_true", help="Print the installation plan without copying")
    args = parser.parse_args()
    target = resolve_target(args)

    print(f"Source: {ROOT}")
    print(f"Target: {target}")
    if args.dry_run:
        print("Dry run; no files copied.")
        return 0

    if target.exists():
        if not args.force:
            raise SystemExit(f"Target already exists: {target}. Use --force to replace it.")
        shutil.rmtree(target)
    target.mkdir(parents=True, exist_ok=True)

    for item in ITEMS:
        source = ROOT / item
        if not source.exists():
            raise SystemExit(f"Missing source item: {source}")
        destination = target / item
        if source.is_dir():
            shutil.copytree(source, destination, ignore=IGNORE)
        else:
            shutil.copy2(source, destination)

    required = [target / "SKILL.md", target / "references", target / "templates", target / "assets" / "catalog" / "libraries.jsonl"]
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        raise SystemExit("Installation incomplete; missing: " + ", ".join(missing))

    print(f"Installed {SKILL_NAME} with {sum(1 for _ in (target / 'assets/catalog/libraries.jsonl').open())} catalog entries.")
    print(f"Validate with: python3 {target / 'scripts' / 'validate_skill.py'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
