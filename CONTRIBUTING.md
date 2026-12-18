# Contributing

Circle Design is an instruction set for AI agents. A small wording change can change what an agent builds, so treat documentation as production code.

## Principles

1. **Briefs beat bans.** Taste rules are defaults, not prohibitions; say when an exception is legitimate.
2. **Evidence beats confidence.** Claims about CSS support, WCAG thresholds, ARIA behavior, and library compatibility need a source or a test.
3. **Paths are from the skill root.** Write `references/color.md`, not `../references/color.md`, even inside another reference file. The installed skill root is the folder containing `SKILL.md`.
4. **Examples must be copyable.** CSS and HTML snippets should parse, use defined tokens, and honor the quality floor.
5. **Progressive disclosure.** Keep `SKILL.md` short. Put detail in `references/`, large data in `assets/`, and executable helpers in `scripts/`.

## Before opening a pull request

```bash
python3 scripts/generate_deep_dives.py
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
python3 scripts/query_catalog.py --stats
python3 scripts/install_skill.py --project "$(mktemp -d)"
```

The deep-dive library is generated from `scripts/generate_deep_dives.py`; edit the structured knowledge there, regenerate, and commit both the generator and its output. The validator enforces a 15,000-line floor, rejects placeholder boilerplate, and requires the appendices to contain context-specific checks, evidence, repairs, and unique lines so depth does not become filler.

The validator checks frontmatter, path tokens, Markdown links, catalog integrity, contrast pairs, guidance invariants, deep-dive quality, and the worked example. CI runs the same checks plus a regeneration diff.

## Adding or correcting guidance

- Prefer a concrete before/after example over a new adjective.
- When changing a threshold (contrast, viewport width, touch target, duration), update every occurrence in `SKILL.md`, `references/`, `templates/`, and `examples/`.
- Add a regression test or validator invariant when a factual bug is fixed.
- Keep anti-slop guidance a radar, not a style ban list.

## Working with the catalog

`assets/catalog/libraries.jsonl` is generated. Do not hand-edit it.

```bash
python3 scripts/refresh_catalog.py
python3 scripts/validate_skill.py
```

The refresh script uses the GitHub Search API (via `gh` or `GITHUB_TOKEN`) and the npm registry search endpoint. It filters out archived/forked repositories, awesome lists, agent skills, courses, starter apps, backend-only packages, and native-only APIs. Keep the minimum of 1,000 verified entries and update `CHANGELOG.md` when the catalog changes materially.

Catalog metadata is a shortlist signal, not an endorsement. Agents must still inspect the upstream license, accessibility claims, maintenance status, bundle cost, and fit with the brief.

## Visual reference library

The hosted visual library has a separate manifest contract documented in `references/circledesign-lib.md` and validated against `assets/schemas/visual-manifest.schema.json`. If the upstream schema changes, update the schema, the fixture in `tests/fixtures/visual-manifest.json`, and the reference guide together.

## Commit and release hygiene

- Update `CHANGELOG.md` for user-visible changes.
- Bump `metadata.version` in `SKILL.md` for releases.
- Do not commit generated caches or large binary assets.
- Tag releases from `main`; the installed skill is the repository root, not a nested `skills/` folder.
