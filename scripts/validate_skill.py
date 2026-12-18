#!/usr/bin/env python3
"""Validate the Circle Design skill package without external dependencies.

Run from anywhere:  python3 scripts/validate_skill.py
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
MD_FILES = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)

PATH_TOKEN = re.compile(
    r"^(?:SKILL\.md|README\.md|LICENSE|CONTRIBUTING\.md|CHANGELOG\.md|"
    r"(?:references|templates|assets|scripts|examples|tests|playbooks|checklists|prompts|\.github)/[A-Za-z0-9._/\-]+)$"
)
CODE_SPAN = re.compile(r"`([^`\n]+)`")
MD_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FRONTMATTER_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def parse_frontmatter(text: str) -> dict[str, Any]:
    if not text.startswith("---\n"):
        fail("SKILL.md: missing YAML frontmatter")
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md: unterminated YAML frontmatter")
        return {}
    block = text[4:end].splitlines()
    data: dict[str, Any] = {}
    current_map: str | None = None
    for raw in block:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("  ") and current_map:
            key, _, value = raw.strip().partition(":")
            data.setdefault(current_map, {})[key.strip()] = value.strip().strip('"\'')
            continue
        key, _, value = raw.partition(":")
        key = key.strip()
        value = value.strip()
        if not value:
            data[key] = {}
            current_map = key
        else:
            data[key] = value.strip('"\'')
            current_map = None
    return data


def validate_frontmatter() -> None:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    data = parse_frontmatter(text)
    name = str(data.get("name", ""))
    description = str(data.get("description", ""))
    if not name:
        fail("SKILL.md: frontmatter missing name")
    elif not FRONTMATTER_NAME.match(name) or len(name) > 64:
        fail(f"SKILL.md: invalid name {name!r}")
    if not description or len(description) > 1024:
        fail("SKILL.md: description must be non-empty and at most 1024 characters")
    if "Use" not in description and "use" not in description:
        warn("SKILL.md: description should say when to use the skill")
    if not data.get("license"):
        fail("SKILL.md: frontmatter missing license")
    if not data.get("compatibility"):
        fail("SKILL.md: frontmatter missing compatibility")
    metadata = data.get("metadata") or {}
    if not isinstance(metadata, dict) or not metadata.get("version"):
        fail("SKILL.md: metadata.version is required")
    if not isinstance(metadata, dict) or not metadata.get("catalog_version"):
        fail("SKILL.md: metadata.catalog_version is required")
    if ROOT.name != name:
        warn(f"Skill directory is {ROOT.name!r}, frontmatter name is {name!r}; install it under {name}/")
    if len(text.splitlines()) > 500:
        fail("SKILL.md: body exceeds the 500-line recommendation")


ROOT_FILES = {"SKILL.md", "README.md", "LICENSE", "CONTRIBUTING.md", "CHANGELOG.md"}
TOP_LEVEL_DIRS = ("references/", "templates/", "assets/", "scripts/", "examples/", "tests/", "playbooks/", "checklists/", "prompts/", ".github/")


def resolve_path(token: str, source: Path) -> Path | None:
    token = token.strip()
    if not PATH_TOKEN.match(token):
        return None
    if token in ROOT_FILES:
        return ROOT / token
    if token.startswith(TOP_LEVEL_DIRS):
        return ROOT / token
    if token.startswith(("./", "../")):
        return (source.parent / token).resolve()
    return source.parent / token


def validate_paths() -> None:
    required = [
        "SKILL.md", "README.md", "LICENSE", "CONTRIBUTING.md", "CHANGELOG.md",
        "references", "templates", "assets", "scripts", "examples",
        "playbooks", "checklists", "prompts",
        "references/full-flow.md", "references/deep-index.md", "references/appendix-patterns.md",
        "references/appendix-glossary.md", "references/appendix-anti-patterns.md",
        "references/appendix-questions.md",
        "assets/catalog/libraries.jsonl", "assets/catalog/catalog-manifest.json",
        "scripts/query_catalog.py", "scripts/validate_skill.py",
        "scripts/generate_deep_dives.py",
    ]
    for item in required:
        if not (ROOT / item).exists():
            fail(f"Missing required skill path: {item}")
    if (ROOT / "skills").exists():
        fail("Legacy skills/ directory still exists; resources must sit at the skill root")

    for source in MD_FILES:
        text = source.read_text(encoding="utf-8")
        in_fence = False
        for line_number, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence and line.count("`") % 2:
                fail(f"{rel(source)}:{line_number}: unterminated inline code span")
        for match in CODE_SPAN.finditer(text):
            target = resolve_path(match.group(1), source)
            if target is None:
                continue
            if not target.exists():
                line = text.count("\n", 0, match.start()) + 1
                fail(f"{rel(source)}:{line}: unresolved path token {match.group(1)!r}")
        for match in MD_LINK.finditer(text):
            link = match.group(1).strip()
            if not link or link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link = link.split("#", 1)[0]
            target = resolve_path(link, source)
            if target is None:
                target = source.parent / link
            if not target.exists():
                line = text.count("\n", 0, match.start()) + 1
                fail(f"{rel(source)}:{line}: broken Markdown link {match.group(1)!r}")
        if "test-run/" in text:
            fail(f"{rel(source)}: stale test-run/ reference")


def validate_deep_dive_quality() -> None:
    boilerplate = (
        "write one sentence explaining why this brief needs it",
        "name the information it fails to encode",
        "Record the evidence that this decision was made deliberately.",
        "What evidence would answer it?",
        "Dummy",
    )
    for source in MD_FILES:
        text = source.read_text(encoding="utf-8")
        for phrase in boilerplate:
            if phrase in text:
                fail(f"{rel(source)}: placeholder boilerplate {phrase!r} remains in generated content")

    specs = {
        "references/appendix-patterns.md": (540, 500),
        "references/appendix-anti-patterns.md": (540, 500),
        "references/appendix-questions.md": (540, 500),
        "references/appendix-glossary.md": (0, 300),
    }
    numbered = re.compile(r"^\d+\. ")
    for item, (min_entries, min_unique) in specs.items():
        path = ROOT / item
        if not path.exists():
            fail(f"Missing deep-dive appendix: {item}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        entries = sum(1 for line in lines if numbered.match(line))
        if entries < min_entries:
            fail(f"{item}: expected at least {min_entries} numbered entries, found {entries}")
        unique = {
            line.strip()
            for line in lines
            if line.strip() and not line.startswith("#") and not line.startswith("|")
        }
        if len(unique) < min_unique:
            fail(f"{item}: only {len(unique)} distinct content lines; generated prose looks padded")

    expected_guides = (
        [f"references/domains/{d}.md" for d in (
            "saas-dashboard", "documentation-site", "ecommerce-storefront", "fintech-dashboard",
            "health-portal", "editorial-magazine", "portfolio-studio", "education-platform",
            "nonprofit-campaign", "hospitality-booking", "government-services", "media-streaming",
            "community-social",
        )]
        + [f"references/stacks/{s}.md" for s in (
            "react", "nextjs", "vue", "svelte", "vanilla", "tailwind", "web-components", "astro",
        )]
        + [f"references/components/{c}.md" for c in (
            "dialog", "form", "data-table", "navigation", "tabs", "select", "toast", "tooltip",
            "command-palette", "navigation-drawer", "date-picker", "accordion",
        )]
        + [f"playbooks/{p}.md" for p in (
            "landing-page", "dashboard", "documentation-site", "checkout", "design-system", "redesign-pass",
        )]
        + [f"checklists/{c}.md" for c in ("pre-flight", "accessibility", "visual-craft", "production")]
        + [f"prompts/{p}.md" for p in (
            "research-prompts", "concept-prompts", "critique-prompts",
            "implementation-prompts", "refactor-prompts", "handoff-prompts",
        )]
    )
    for item in expected_guides:
        if not (ROOT / item).exists():
            fail(f"Missing deep-dive guide: {item}")


TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".py", ".html", ".css", ".yml", ".yaml", ".txt", ".gitignore"}
TEXT_NAMES = {"LICENSE"}


def count_skill_lines() -> int:
    total = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix not in TEXT_SUFFIXES and path.name not in TEXT_NAMES:
            continue
        try:
            total += len(path.read_text(encoding="utf-8").splitlines())
        except UnicodeDecodeError:
            continue
    return total


def validate_size(line_count: int) -> None:
    if line_count < 15000:
        fail(f"Skill is only {line_count} lines; this branch requires at least 15,000 lines of substantive content")


def validate_full_flow() -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    flow = (ROOT / "references" / "full-flow.md").read_text(encoding="utf-8")
    plan = (ROOT / "templates" / "design-plan.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    if "references/full-flow.md" not in skill:
        fail("SKILL.md: must reference references/full-flow.md as the mandatory flow")
    if "full flow" not in skill.lower():
        fail("SKILL.md: must describe the full flow as mandatory")
    if "references/full-flow.md" not in readme:
        fail("README.md: must link references/full-flow.md")

    for token in (
        "scripts/query_catalog.py",
        "references/deep-index.md",
        "references/domains/",
        "references/stacks/",
        "references/components/",
        "checklists/pre-flight.md",
        "checklists/production.md",
        "prompts/handoff-prompts.md",
        "templates/design-plan.md",
        "3-5",
        "G2",
        "G5",
    ):
        if token not in flow:
            fail(f"references/full-flow.md: missing required flow token {token!r}")

    for token in ("Catalog query", "Shortlist", "Chosen"):
        if token not in plan:
            fail(f"templates/design-plan.md: missing required catalog section {token!r}")

    # The plan template must force a recorded catalog decision before Build.
    if "query_catalog.py" not in plan:
        fail("templates/design-plan.md: must name scripts/query_catalog.py in the catalog query line")


def validate_guidance_invariants() -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    color = (ROOT / "references" / "color.md").read_text(encoding="utf-8")
    motion = (ROOT / "references" / "motion.md").read_text(encoding="utf-8")
    stacks = (ROOT / "references" / "stacks.md").read_text(encoding="utf-8")
    components = (ROOT / "references" / "components.md").read_text(encoding="utf-8")
    layout = (ROOT / "references" / "layout.md").read_text(encoding="utf-8")
    critique = (ROOT / "references" / "critique.md").read_text(encoding="utf-8")

    if "320px" not in skill:
        fail("SKILL.md: quality floor must specify the 320px reflow target")
    if "320px" not in layout or "320px" not in critique:
        fail("references/layout.md and references/critique.md must include the 320px test width")
    if "linear sRGB" not in color or "lighter" not in color:
        fail("references/color.md: contrast formula must explain linear sRGB and lighter/darker ordering")
    if "--n-9" not in color:
        fail("references/color.md: --n-9 must be defined for the dark theme example")
    if "animation: none" not in motion or "animation-timeline: auto" not in motion:
        fail("references/motion.md: reduced-motion block must disable animations and scroll timelines")
    if "not Baseline" not in stacks and "PostCSS Custom Media" not in stacks:
        fail("references/stacks.md: @custom-media example needs a browser-support/build caveat")
    if "title as fallback" in components or "title` as fallback" in components:
        fail("references/components.md: title is not an accessible tooltip fallback")
    if "ARIА" in components:  # Cyrillic A homoglyph
        fail("references/components.md: Cyrillic homoglyph in ARIA")


def oklch_to_linear_srgb(lightness: float, chroma: float, hue: float) -> tuple[float, float, float]:
    def raw(c: float) -> tuple[float, float, float]:
        angle = math.radians(hue)
        a = c * math.cos(angle)
        b = c * math.sin(angle)
        l_ = lightness + 0.3963377774 * a + 0.2158037573 * b
        m_ = lightness - 0.1055613458 * a - 0.0638541728 * b
        s_ = lightness - 0.0894841775 * a - 1.2914855480 * b
        l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
        return (
            4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
        )

    def in_gamut(rgb: tuple[float, float, float]) -> bool:
        return all(-0.0001 <= channel <= 1.0001 for channel in rgb)

    low, high = 0.0, chroma
    for _ in range(60):
        mid = (low + high) / 2
        if in_gamut(raw(mid)):
            low = mid
        else:
            high = mid
    return tuple(min(1.0, max(0.0, channel)) for channel in raw(low))


def parse_oklch(value: str) -> tuple[float, float, float]:
    match = re.fullmatch(r"oklch\(\s*([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)(?:deg)?\s*\)", value.strip())
    if not match:
        raise ValueError(f"Unsupported color format: {value!r}")
    return float(match.group(1)), float(match.group(2)), float(match.group(3))


def relative_luminance(color: str) -> float:
    rgb = oklch_to_linear_srgb(*parse_oklch(color))
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def contrast_ratio(foreground: str, background: str) -> float:
    a, b = relative_luminance(foreground), relative_luminance(background)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def validate_contrast_pairs() -> None:
    path = ROOT / "assets" / "contrast-pairs.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for pair in data["pairs"]:
        ratio = contrast_ratio(pair["foreground"], pair["background"])
        if ratio + 0.01 < pair["min_ratio"]:
            fail(f"Contrast regression: {pair['name']} is {ratio:.2f}:1, expected >= {pair['min_ratio']}:1")


def validate_visual_manifest_fixture() -> None:
    schema = json.loads((ROOT / "assets" / "schemas" / "visual-manifest.schema.json").read_text(encoding="utf-8"))
    data = json.loads((ROOT / "tests" / "fixtures" / "visual-manifest.json").read_text(encoding="utf-8"))
    for key in schema["required"]:
        if key not in data:
            fail(f"Visual manifest fixture missing {key}")
    if data.get("baseUrl") != "https://circledesign-lib.pages.dev":
        fail("Visual manifest fixture baseUrl is not the pinned host")
    item_schema = schema["properties"]["items"]["items"]
    modes = set(item_schema["properties"]["tags"]["properties"]["mode"]["enum"])
    for item in data.get("items", []):
        for key in item_schema["required"]:
            if key not in item:
                fail(f"Visual manifest item {item.get('id', '?')} missing {key}")
        if item.get("tags", {}).get("mode") not in modes:
            fail(f"Visual manifest item {item.get('id', '?')} has invalid mode")
        if not re.fullmatch(r"[A-Za-z0-9._/-]+\.webp", item.get("file", "")):
            fail(f"Visual manifest item {item.get('id', '?')} has unsafe file path")
    try:
        dt.date.fromisoformat(data.get("updatedAt", ""))
    except ValueError:
        fail("Visual manifest fixture updatedAt is not an ISO date")


def validate_catalog() -> None:
    manifest_path = ROOT / "assets" / "catalog" / "catalog-manifest.json"
    catalog_path = ROOT / "assets" / "catalog" / "libraries.jsonl"
    schema = json.loads((ROOT / "assets" / "schemas" / "catalog-entry.schema.json").read_text(encoding="utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    digest = hashlib.sha256(catalog_path.read_bytes()).hexdigest()
    if digest != manifest.get("sha256"):
        fail("Catalog SHA-256 does not match catalog-manifest.json")
    required = set(schema["required"])
    allowed = set(schema["properties"])
    entries: list[dict[str, Any]] = []
    seen: set[str] = set()
    for line_number, line in enumerate(catalog_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as exc:
            fail(f"Catalog line {line_number}: invalid JSON ({exc})")
            continue
        entries.append(entry)
        missing = required - set(entry)
        extra = set(entry) - allowed
        if missing:
            fail(f"Catalog line {line_number}: missing keys {sorted(missing)}")
        if extra:
            fail(f"Catalog line {line_number}: unexpected keys {sorted(extra)}")
        entry_id = entry.get("id", "")
        if entry_id in seen:
            fail(f"Catalog line {line_number}: duplicate id {entry_id}")
        seen.add(entry_id)
        if entry.get("source") not in {"github", "npm"}:
            fail(f"Catalog line {line_number}: invalid source")
        if entry.get("tier") not in {"flagship", "established", "community"}:
            fail(f"Catalog line {line_number}: invalid tier")
        if not isinstance(entry.get("popularity"), (int, float)):
            fail(f"Catalog line {line_number}: popularity must be numeric")
        if not isinstance(entry.get("component_tags"), list) or not isinstance(entry.get("ecosystems"), list):
            fail(f"Catalog line {line_number}: tags must be arrays")
        try:
            dt.date.fromisoformat(entry.get("verified_at", ""))
        except ValueError:
            fail(f"Catalog line {line_number}: verified_at is not an ISO date")
        parsed = urlparse(str(entry.get("url", "")))
        if parsed.scheme != "https" or parsed.netloc not in {"github.com", "www.npmjs.com"}:
            fail(f"Catalog line {line_number}: unexpected URL host {parsed.netloc}")
    if len(entries) != manifest.get("entry_count"):
        fail(f"Catalog has {len(entries)} entries, manifest says {manifest.get('entry_count')}")
    if len(entries) < 1000:
        fail(f"Catalog must contain at least 1,000 entries; found {len(entries)}")
    if manifest.get("github_count", 0) + manifest.get("npm_count", 0) != len(entries):
        fail("Catalog manifest source counts do not sum to entry_count")


def validate_examples() -> None:
    html = ROOT / "examples" / "platen" / "index.html"
    css = ROOT / "examples" / "platen" / "styles.css"
    if not html.exists() or not css.exists():
        fail("Worked example must include examples/platen/index.html and styles.css")
        return
    html_text = html.read_text(encoding="utf-8")
    css_text = css.read_text(encoding="utf-8")
    if 'href="styles.css"' not in html_text:
        fail("examples/platen/index.html must link styles.css")
    if "prefers-reduced-motion" not in css_text:
        fail("examples/platen/styles.css must include a reduced-motion block")
    if ":focus-visible" not in css_text:
        fail("examples/platen/styles.css must include visible focus styles")
    if "320px" not in css_text:
        fail("examples/platen/styles.css must include a 320px layout guard")
    if re.search(r"https?://", html_text):
        fail("examples/platen/index.html should be self-contained with no external assets")


def main() -> int:
    line_count = count_skill_lines()
    validate_frontmatter()
    validate_paths()
    validate_deep_dive_quality()
    validate_full_flow()
    validate_guidance_invariants()
    validate_contrast_pairs()
    validate_visual_manifest_fixture()
    validate_catalog()
    validate_examples()
    validate_size(line_count)

    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"\nValidation failed with {len(errors)} error(s).")
        return 1
    print(
        f"Validation passed: {line_count} lines, {len(MD_FILES)} Markdown files, "
        "1,000+ catalog entries, contrast pairs, examples, deep-dive quality, and skill layout."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
