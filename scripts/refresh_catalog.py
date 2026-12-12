#!/usr/bin/env python3
"""Refresh the bundled implementation catalog from public metadata sources.

Sources:
  * GitHub Search API, via `gh api` when available or GITHUB_TOKEN over HTTPS.
  * npm registry search endpoint.

This script is a maintenance tool. It does not need to run during normal skill
use; the generated catalog is committed so agents can work offline.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "catalog" / "libraries.jsonl"
MANIFEST = ROOT / "assets" / "catalog" / "catalog-manifest.json"

GH_QUERIES = [
    "topic:ui-components stars:>50 archived:false",
    "topic:component-library stars:>50 archived:false",
    "topic:design-system stars:>50 archived:false",
    "topic:react-components stars:>50 archived:false",
    "topic:vue-components stars:>50 archived:false",
    "topic:svelte-components stars:>50 archived:false",
    "topic:web-components stars:>50 archived:false",
    "topic:ui-library stars:>50 archived:false",
    "topic:css-framework stars:>50 archived:false",
    "topic:ui-kit stars:>50 archived:false",
    "topic:icons stars:>100 archived:false",
    "topic:charts stars:>100 archived:false",
    "topic:data-visualization stars:>100 archived:false",
    "topic:tailwindcss stars:>200 archived:false",
]

NPM_QUERIES = [
    ("ui component library", "ui-library"),
    ("react component library", "react-components"),
    ("date picker", "date-picker"),
    ("data table", "data-table"),
    ("chart library", "charts"),
    ("icon library", "icons"),
    ("toast notification", "toast"),
    ("command palette", "command-palette"),
    ("rich text editor", "rich-text-editor"),
    ("form component", "form"),
    ("modal dialog", "dialog"),
    ("carousel slider", "carousel"),
    ("tabs component", "tabs"),
    ("select autocomplete", "select"),
    ("file upload", "file-upload"),
    ("color picker", "color-picker"),
    ("virtual list", "virtual-list"),
    ("drag and drop", "drag-and-drop"),
    ("code editor", "code-editor"),
    ("skeleton loader", "skeleton"),
    ("stepper wizard", "stepper"),
    ("tree view", "tree-view"),
    ("video player", "video-player"),
    ("markdown editor", "markdown-editor"),
    ("calendar scheduler", "calendar"),
    ("animation library", "animation"),
    ("tooltip popover", "tooltip"),
    ("pagination", "pagination"),
    ("rating", "rating"),
]

EXCLUDE = re.compile(
    r"\b(awesome|curated|cheat ?sheet|cheatsheet|agent skills?|claude|codex|copilot|cursor|factory droid|qoder|prompt|resources|collection|list of|showcase|boilerplate|starter|starter project|starter template|portfolio|design-md|skills?|roadmap|interview|questions|tutorial|course|book|notes|overview|linter|diagram types|self-contained html|mermaid slop|learning|proxy|electron|official one|crud app|mern|expressjs|mongoose|nodejs|cms|middleware|crm|seo|nestjs|backend|server|api for|device|expo|react-native|native module|decision tree|selectors)\b",
    re.I,
)
RELEVANT_DESC = re.compile(
    r"\b(library|libraries|component|components|framework|kit|toolkit|ui|css|icon|icons|chart|charts|widget|widgets|primitive|primitives|design system|design-system|style|styles|theme|themes|control|controls|dataviz|visualization|button|input|table|form|modal|dialog|menu|picker|calendar|editor|slider|tooltip|toast|tabs|select|layout|grid|carousel|animation|typography|color|dropdown|popover|drawer|sheet|stepper|pagination|breadcrumb|avatar|badge|progress|skeleton|rating|upload|gallery|player|map|tree|command|palette|markdown|rich text|signature|spreadsheet|heatmap|gantt)\b",
    re.I,
)
UI_WORDS = re.compile(
    r"\b(ui|component|library|kit|design system|framework|button|input|table|chart|icon|form|modal|dialog|menu|picker|calendar|editor|slider|tooltip|toast|tabs|select|layout|grid|carousel|animation|theme|style|css|react|vue|svelte|angular|web component|widget|control|dashboard|dataviz|visualization|typography|color|date|time|dropdown|popover|drawer|sheet|stepper|pagination|breadcrumb|avatar|badge|progress|skeleton|rating|upload|gallery|player|map|tree|command|palette|markdown|rich text|signature|spreadsheet|heatmap|gantt)\b",
    re.I,
)
NPM_UI = re.compile(
    r"\b(component|components|library|ui|widget|kit|framework|button|input|table|chart|icon|form|modal|dialog|menu|picker|calendar|editor|slider|tooltip|toast|tabs|select|layout|grid|carousel|animation|theme|style|css|react|vue|svelte|angular|web component|control|dashboard|dataviz|visualization|typography|color|date|time|dropdown|popover|drawer|sheet|stepper|pagination|breadcrumb|avatar|badge|progress|skeleton|rating|upload|gallery|player|map|tree|command|palette|markdown|rich text|signature|spreadsheet|heatmap|gantt)\b",
    re.I,
)
WEB_LANGS = {"TypeScript", "JavaScript", "CSS", "HTML", "Vue", "Svelte", "SCSS", "Less", "Stylus", "Astro", "MDX", "TSX"}
TOPIC_WHITELIST = {
    "ui-components", "component-library", "design-system", "react-components", "vue-components",
    "svelte-components", "web-components", "ui-library", "css-framework", "ui-kit", "icons",
    "charts", "data-visualization", "tailwindcss", "frontend", "react", "vue", "svelte", "angular",
    "css", "html", "web-components", "design", "ui", "components", "library", "framework",
}

TAG_RULES = [
    (r"accordion|disclosure|collapse", "accordion"), (r"autocomplete|typeahead", "autocomplete"),
    (r"avatar", "avatar"), (r"badge|chip|tag", "badge"), (r"breadcrumb", "breadcrumb"),
    (r"button|btn", "button"), (r"calendar|scheduler|gantt", "calendar"),
    (r"carousel|slider|swiper", "carousel"), (r"chart|graph|heatmap|dataviz|visualization", "chart"),
    (r"checkbox", "checkbox"), (r"color picker|color-picker|palette", "color-picker"),
    (r"combobox", "combobox"), (r"command palette|cmdk|command menu", "command-palette"),
    (r"context menu|right click", "context-menu"), (r"data grid|datagrid|data table|table|spreadsheet", "data-table"),
    (r"date picker|datepicker|date-picker", "date-picker"), (r"dialog|modal", "dialog"),
    (r"drawer|sheet", "drawer"), (r"dropdown|select menu", "dropdown"), (r"upload|dropzone", "file-upload"),
    (r"form|input|field|validation", "form"), (r"icon|svg", "icon"), (r"gallery|lightbox", "image-gallery"),
    (r"kanban", "kanban"), (r"map|geospatial", "map"), (r"markdown", "markdown-editor"),
    (r"menu", "menu"), (r"navigation|navbar|sidebar", "navigation"), (r"pagination|pager", "pagination"),
    (r"popover", "popover"), (r"progress|loading bar", "progress"), (r"radio", "radio"),
    (r"rating|star", "rating"), (r"rich text|wysiwyg|editor", "rich-text-editor"),
    (r"select|multiselect", "select"), (r"skeleton|placeholder loading", "skeleton"),
    (r"slider|range input", "slider"), (r"spinner|loader", "spinner"), (r"stepper|wizard", "stepper"),
    (r"switch|toggle", "switch"), (r"tabs|tabbed", "tabs"), (r"timeline", "timeline"),
    (r"toast|notification|snackbar", "toast"), (r"tooltip", "tooltip"), (r"tree view|treeview", "tree-view"),
    (r"video|player", "video-player"), (r"virtual|windowing|large list", "virtual-list"),
    (r"animation|motion|transition|parallax", "animation"), (r"drag and drop|dnd|draggable", "drag-and-drop"),
    (r"code editor|monaco|codemirror|ace editor", "code-editor"), (r"signature", "signature-pad"),
    (r"time picker|timepicker", "time-picker"), (r"heatmap", "heatmap"), (r"gantt", "gantt"),
    (r"spreadsheet", "spreadsheet"), (r"dashboard|admin", "dashboard"),
    (r"landing|hero|marketing|pricing", "landing-page"), (r"docs|documentation|markdown|article", "documentation"),
    (r"3d|three\.js|webgl", "3d"),
]
MODE_RULES = [
    (r"dashboard|admin|table|form|editor|data|select|date|picker|chart|grid|operate", "operate"),
    (r"landing|hero|marketing|pricing|testimonial|persuade", "persuade"),
    (r"docs|documentation|markdown|article|read|typography", "read"),
    (r"3d|animation|motion|gallery|showcase|experience|transition", "experience"),
]


def clean(value: str | None) -> str:
    return re.sub(r"\s+", " ", value or "").strip()[:240]


def derive_tags(text: str, extra: str | None = None) -> list[str]:
    tags: list[str] = []
    for pattern, tag in TAG_RULES:
        if re.search(pattern, text, re.I) and tag not in tags:
            tags.append(tag)
    if extra and extra not in tags:
        tags.append(extra)
    return tags[:8]


def derive_modes(text: str, tags: list[str]) -> list[str]:
    combined = text + " " + " ".join(tags)
    return [mode for pattern, mode in MODE_RULES if re.search(pattern, combined, re.I)] or ["operate"]


def derive_ecosystems(text: str, topics: list[str], language: str) -> list[str]:
    haystack = (text + " " + " ".join(topics) + " " + language).lower()
    mapping = [
        ("react-native", "react-native"), ("react", "react"), ("nextjs", "next"), ("next.js", "next"),
        ("vue", "vue"), ("nuxt", "vue"), ("svelte", "svelte"), ("angular", "angular"),
        ("solid", "solid"), ("preact", "react"), ("web-components", "web-components"),
        ("custom-elements", "web-components"), ("lit", "web-components"), ("tailwind", "tailwind"),
        ("bootstrap", "bootstrap"), ("css", "css"), ("scss", "css"), ("sass", "css"),
        ("vanilla", "vanilla"), ("javascript", "vanilla"), ("typescript", "vanilla"),
    ]
    result: list[str] = []
    for needle, label in mapping:
        if needle in haystack and label not in result:
            result.append(label)
    return result or ["vanilla"]


def derive_categories(text: str, topics: list[str], tags: list[str]) -> list[str]:
    haystack = (text + " " + " ".join(topics)).lower()
    rules = [
        (r"design system|design-system|design tokens", "design-system"),
        (r"component library|component-library|ui library|ui-library|ui kit|ui-kit|widget", "component-library"),
        (r"css framework|css-framework|utility-first|atomic css", "css-framework"),
        (r"\bicon|svg icon|icon set|icon pack", "icons"),
        (r"chart|graph|dataviz|data visualization|visualization|heatmap|gantt", "charts"),
        (r"table|datagrid|data grid|spreadsheet", "tables"),
        (r"form|input|select|checkbox|radio|switch|validation", "forms"),
        (r"date|calendar|time picker|scheduler", "date-time"),
        (r"modal|dialog|drawer|popover|sheet|tooltip|toast|notification", "overlays"),
        (r"menu|navigation|breadcrumb|tabs|pagination|command palette", "navigation"),
        (r"carousel|gallery|video|player|media|image", "media"),
        (r"animation|motion|transition|parallax", "motion"),
        (r"editor|markdown|wysiwyg|rich text", "editors"),
        (r"layout|grid|flexbox|container", "layout"),
        (r"accessib|aria|wai-aria", "accessibility"),
        (r"theme|dark mode|color scheme", "theming"),
    ]
    result = [category for pattern, category in rules if re.search(pattern, haystack)]
    return result or ["ui"]


def tier(stars: int = 0, downloads: int = 0) -> str:
    if stars >= 2000 or downloads >= 100000:
        return "flagship"
    if stars >= 500 or downloads >= 10000:
        return "established"
    return "community"


def github_search(query: str, page: int) -> list[dict[str, Any]]:
    params = {"q": query, "sort": "stars", "order": "desc", "per_page": "100", "page": str(page)}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(params)
        request = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "User-Agent": "circle-design-catalog/2.0"})
        with urllib.request.urlopen(request, timeout=45) as response:
            return json.load(response).get("items", [])
    if shutil.which("gh"):
        command = ["gh", "api", "-X", "GET", "search/repositories"]
        for key, value in params.items():
            command += ["-f", f"{key}={value}"]
        command += ["--jq", ".items[] | @json"]
        output = subprocess.check_output(command, text=True)
        return [json.loads(line) for line in output.splitlines() if line.strip()]
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "circle-design-catalog/2.0"})
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.load(response).get("items", [])


def npm_search(text: str) -> list[dict[str, Any]]:
    params = {"text": text, "size": 250, "popularity": 1, "quality": 1, "maintenance": 1}
    url = "https://registry.npmjs.org/-/v1/search?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "circle-design-catalog/2.0"})
    last_error: Exception | None = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return json.load(response).get("objects", [])
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code == 429:
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except Exception as exc:  # transient network error
            last_error = exc
            time.sleep(2 * (attempt + 1))
    raise last_error or RuntimeError("npm search failed")


def github_entries(today: str) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for query in GH_QUERIES:
        for page in (1, 2):
            try:
                items = github_search(query, page)
            except Exception as exc:
                print(f"GitHub search failed ({query}, page {page}): {exc}", file=sys.stderr)
                continue
            for repo in items:
                name = repo.get("full_name", "")
                description = clean(repo.get("description"))
                if not name or not description or repo.get("archived") or repo.get("fork"):
                    continue
                topics = [str(topic) for topic in (repo.get("topics") or [])]
                language = repo.get("language") or ""
                text = " ".join([name, description, " ".join(topics), language])
                if EXCLUDE.search(text) or not UI_WORDS.search(text):
                    continue
                if not TOPIC_WHITELIST.intersection({topic.lower() for topic in topics}):
                    continue
                if language not in WEB_LANGS or not RELEVANT_DESC.search(description):
                    continue
                stars = int(repo.get("stargazers_count") or 0)
                pushed = (repo.get("pushed_at") or "")[:10]
                if stars < 100 or (pushed and pushed < "2022-01-01"):
                    continue
                tags = derive_tags(text)
                entry_id = "github:" + name
                result[entry_id] = {
                    "id": entry_id,
                    "name": name,
                    "display_name": repo.get("name") or name.split("/")[-1],
                    "description": description,
                    "url": repo.get("html_url"),
                    "homepage": repo.get("homepage") or "",
                    "source": "github",
                    "ecosystems": derive_ecosystems(text, topics, language),
                    "categories": derive_categories(text, topics, tags),
                    "component_tags": tags,
                    "mode_hints": derive_modes(text, tags),
                    "license": (repo.get("license") or {}).get("spdx_id") or "unknown",
                    "stars": stars,
                    "weekly_downloads": 0,
                    "topics": topics[:12],
                    "keywords": [],
                    "language": language,
                    "updated_at": pushed,
                    "tier": tier(stars=stars),
                    "popularity": round(math.log10(stars + 1) * 100, 2),
                    "verified_at": today,
                }
            time.sleep(0.1)
    return result


def npm_entries(today: str) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    seen: set[str] = set()
    for index, (text, tag) in enumerate(NPM_QUERIES):
        try:
            objects = npm_search(text)
        except Exception as exc:
            print(f"npm search failed ({text}): {exc}", file=sys.stderr)
            continue
        candidates = []
        for obj in objects:
            package = obj.get("package") or {}
            name = package.get("name", "")
            description = clean(package.get("description"))
            if not name or not description:
                continue
            weekly = int((obj.get("downloads") or {}).get("weekly") or 0)
            combined = " ".join([name, description, " ".join(map(str, package.get("keywords") or []))])
            if EXCLUDE.search(combined) or not UI_WORDS.search(combined):
                continue
            if weekly < 1000 or not NPM_UI.search(name + " " + description):
                continue
            if (obj.get("flags") or {}).get("insecure"):
                continue
            candidates.append((weekly, obj, package, name, description))
        candidates.sort(key=lambda item: -item[0])
        for weekly, obj, package, name, description in candidates[:45]:
            if name in seen:
                continue
            seen.add(name)
            keywords = package.get("keywords") or []
            if isinstance(keywords, str):
                keywords = [keywords]
            links = package.get("links") or {}
            entry_id = "npm:" + name
            haystack = " ".join([name, description, " ".join(map(str, keywords)), tag])
            tags = derive_tags(haystack, tag)
            result[entry_id] = {
                "id": entry_id,
                "name": name,
                "display_name": name.split("/")[-1],
                "description": description,
                "url": links.get("npm") or "https://www.npmjs.com/package/" + urllib.parse.quote(name, safe="@"),
                "homepage": links.get("homepage") or "",
                "source": "npm",
                "ecosystems": derive_ecosystems(haystack, [str(k) for k in keywords], ""),
                "categories": derive_categories(haystack, [str(k) for k in keywords], tags),
                "component_tags": tags,
                "mode_hints": derive_modes(haystack, tags),
                "license": package.get("license") or "unknown",
                "stars": 0,
                "weekly_downloads": weekly,
                "topics": [],
                "keywords": [str(keyword)[:40] for keyword in keywords[:12]],
                "language": "JavaScript/TypeScript",
                "updated_at": (obj.get("updated") or package.get("date") or "")[:10],
                "tier": tier(downloads=weekly),
                "popularity": round(math.log10(weekly + 1) * 20, 2),
                "verified_at": today,
            }
        if index < len(NPM_QUERIES) - 1:
            time.sleep(2.0)
    return result


def main() -> int:
    today = datetime.now(timezone.utc).date().isoformat()
    entries = {**github_entries(today), **npm_entries(today)}
    ordered = sorted(entries.values(), key=lambda entry: (-entry["popularity"], entry["id"]))
    if len(ordered) < 1000:
        print(f"Refusing to write a catalog with only {len(ordered)} entries", file=sys.stderr)
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as handle:
        for entry in ordered:
            handle.write(json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n")
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    manifest = {
        "schema_version": 1,
        "generated_at": today,
        "entry_count": len(ordered),
        "github_count": sum(1 for entry in ordered if entry["source"] == "github"),
        "npm_count": sum(1 for entry in ordered if entry["source"] == "npm"),
        "catalog_file": "assets/catalog/libraries.jsonl",
        "sha256": digest,
        "query_tool": "scripts/query_catalog.py",
        "sources": [
            "GitHub Search API: topic-filtered public repositories with 100+ stars, updated since 2022",
            "npm registry search: frontend packages with 1,000+ weekly downloads",
        ],
        "filters": [
            "Excluded archived/forked repositories, awesome lists, agent skills, courses, starter apps, backend-only packages, and native-only APIs",
            "Required a web language and a UI/library/component term in the repository description",
            "Required a UI/component term in the npm package name or description",
        ],
        "signals": ["stars", "weekly downloads", "license", "last update", "ecosystem", "component tags", "surface-mode hints"],
        "license_note": "Catalog metadata is factual, not legal advice. Verify the upstream license before adopting a dependency.",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {len(ordered)} entries to {OUT.relative_to(ROOT)}")
    print(f"SHA-256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
