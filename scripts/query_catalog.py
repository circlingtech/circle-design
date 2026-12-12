#!/usr/bin/env python3
"""Query the bundled Circle Design implementation catalog.

The catalog is intentionally offline and progressive: an agent should query it,
shortlist a few entries, and inspect the chosen library's documentation or source.
Never load all 1,000+ entries into context.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "assets" / "catalog" / "libraries.jsonl"
MANIFEST = ROOT / "assets" / "catalog" / "catalog-manifest.json"


def load_entries() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    with CATALOG.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise SystemExit(f"Invalid JSON on {CATALOG}:{line_number}: {exc}") from exc
    return entries


def haystack(entry: dict[str, Any]) -> str:
    parts = [
        entry.get("name", ""),
        entry.get("display_name", ""),
        entry.get("description", ""),
        " ".join(entry.get("ecosystems", [])),
        " ".join(entry.get("categories", [])),
        " ".join(entry.get("component_tags", [])),
        " ".join(entry.get("mode_hints", [])),
        " ".join(entry.get("topics", [])),
        " ".join(entry.get("keywords", [])),
        entry.get("license", ""),
        entry.get("language", ""),
    ]
    return " ".join(str(part) for part in parts).lower()


def score(entry: dict[str, Any], query: str) -> float:
    if not query:
        return float(entry.get("popularity", 0))
    text = haystack(entry)
    name = (entry.get("name", "") + " " + entry.get("display_name", "")).lower()
    desc = entry.get("description", "").lower()
    phrase = query.lower().strip()
    terms = [term for term in phrase.replace("-", " ").split() if term]
    value = float(entry.get("popularity", 0))
    if phrase and phrase in name:
        value += 80
    elif phrase and phrase in desc:
        value += 45
    elif phrase and phrase in text:
        value += 20
    for term in terms:
        if term in name:
            value += 12
        if term in desc:
            value += 5
        if term in text:
            value += 2
    return value


def matches(entry: dict[str, Any], args: argparse.Namespace) -> bool:
    text = haystack(entry)
    if args.stack and args.stack.lower() not in [x.lower() for x in entry.get("ecosystems", [])]:
        return False
    if args.category and args.category.lower() not in [x.lower() for x in entry.get("categories", [])]:
        return False
    if args.component and args.component.lower() not in [x.lower() for x in entry.get("component_tags", [])]:
        return False
    if args.mode and args.mode.lower() not in [x.lower() for x in entry.get("mode_hints", [])]:
        return False
    if args.source and entry.get("source") != args.source:
        return False
    if args.tier and entry.get("tier") != args.tier:
        return False
    if args.license and args.license.lower() not in str(entry.get("license", "")).lower():
        return False
    if args.min_stars and entry.get("stars", 0) < args.min_stars:
        return False
    if args.min_downloads and entry.get("weekly_downloads", 0) < args.min_downloads:
        return False
    if args.query and not all(term in text for term in args.query.lower().replace("-", " ").split()):
        return False
    if args.id and entry.get("id") != args.id:
        return False
    return True


def compact(value: str, width: int) -> str:
    value = " ".join(value.split())
    return value if len(value) <= width else value[: max(1, width - 1)] + "…"


def print_table(entries: Iterable[dict[str, Any]]) -> None:
    rows = list(entries)
    if not rows:
        print("No matches. Try a broader query or fewer filters.")
        return
    print(f"{'ID':52} {'TIER':12} {'SRC':6} {'POP':>7}  {'STACKS':24} {'COMPONENTS':32} URL")
    print("-" * 170)
    for entry in rows:
        stacks = ",".join(entry.get("ecosystems", [])[:3])
        tags = ",".join(entry.get("component_tags", [])[:4])
        print(
            f"{compact(entry['id'], 52):52} "
            f"{compact(entry.get('tier', ''), 12):12} "
            f"{compact(entry.get('source', ''), 6):6} "
            f"{entry.get('popularity', 0):7.2f}  "
            f"{compact(stacks, 24):24} "
            f"{compact(tags, 32):32} "
            f"{entry.get('url', '')}"
        )


def stats(entries: list[dict[str, Any]]) -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    print(f"Catalog: {CATALOG.relative_to(ROOT)}")
    print(f"Entries: {len(entries)}")
    print(f"Manifest entry_count: {manifest.get('entry_count', 'missing')}")
    print(f"Generated: {manifest.get('generated_at', 'unknown')}")
    print(f"GitHub / npm: {sum(e['source']=='github' for e in entries)} / {sum(e['source']=='npm' for e in entries)}")
    print("Tiers:", dict(Counter(e.get("tier") for e in entries)))
    print("Top ecosystems:", Counter(x for e in entries for x in e.get("ecosystems", [])).most_common(10))
    print("Top components:", Counter(x for e in entries for x in e.get("component_tags", [])).most_common(12))


def facets(entries: list[dict[str, Any]], field: str) -> None:
    counter: Counter[str] = Counter()
    for entry in entries:
        value = entry.get(field)
        if isinstance(value, list):
            counter.update(value)
        elif value:
            counter[str(value)] += 1
    print(f"Facets for {field}: {len(counter)}")
    for key, count in counter.most_common(40):
        print(f"  {count:5}  {key}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--query", "-q", default="", help="Free-text query; all words must match")
    parser.add_argument("--stack", help="Ecosystem filter, e.g. react, vue, svelte, css, web-components")
    parser.add_argument("--category", help="Category filter, e.g. forms, charts, overlays, icons")
    parser.add_argument("--component", help="Component tag filter, e.g. date-picker, data-table, command-palette")
    parser.add_argument("--mode", help="Surface mode hint: persuade, operate, read, experience")
    parser.add_argument("--source", choices=["github", "npm"], help="Metadata source")
    parser.add_argument("--tier", choices=["flagship", "established", "community"], help="Popularity tier")
    parser.add_argument("--license", help="Substring match on license, e.g. MIT")
    parser.add_argument("--min-stars", type=int, default=0, help="Minimum GitHub stars")
    parser.add_argument("--min-downloads", type=int, default=0, help="Minimum weekly npm downloads")
    parser.add_argument("--id", help="Return one exact catalog id")
    parser.add_argument("--limit", type=int, default=12, help="Maximum rows to return")
    parser.add_argument("--json", action="store_true", help="Emit full matching entries as JSON")
    parser.add_argument("--stats", action="store_true", help="Show catalog statistics")
    parser.add_argument("--facets", choices=["ecosystems", "categories", "component_tags", "mode_hints", "license", "tier"], help="Show facet counts")
    args = parser.parse_args()

    entries = load_entries()
    if args.stats:
        stats(entries)
        return 0
    if args.facets:
        facets(entries, args.facets)
        return 0

    filtered = [entry for entry in entries if matches(entry, args)]
    filtered.sort(key=lambda entry: (-score(entry, args.query), entry["id"]))
    filtered = filtered[: max(1, args.limit)]
    if args.json:
        print(json.dumps(filtered, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        print_table(filtered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
