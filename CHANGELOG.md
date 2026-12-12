# Changelog

All notable changes to this skill are documented here. The installed skill version is in `SKILL.md` frontmatter under `metadata.version`.

## 2.0.0 - 2026-12-12

### Added

- Offline, queryable implementation catalog with **1,682 verified frontend design libraries, component collections, and individual UI packages**.
- `scripts/query_catalog.py` for stack, component, category, mode, license, and popularity filtering.
- `references/implementation-catalog.md` with a selection workflow that keeps the catalog out of the agent's full context.
- `scripts/validate_skill.py`, unit tests, and `.github/workflows/validate.yml`.
- `scripts/install_skill.py` with project, global, and explicit-target installation.
- `scripts/refresh_catalog.py`, `assets/schemas/catalog-entry.schema.json`, and `assets/catalog/catalog-manifest.json`.
- Self-contained worked example in `examples/platen/index.html` and `examples/platen/styles.css`.
- `CONTRIBUTING.md`, issue templates, a pull-request template, and this changelog.
- JSON Schema and fixture for the hosted visual-reference manifest.

### Fixed

- Restored a valid Agent Skills layout: `SKILL.md`, `references/`, and `templates/` now sit at the skill root, matching every relative path in the playbook and README.
- Corrected the hosted visual-library guide to match the live manifest contract, pin its host, and treat remote fields as untrusted data.
- Corrected example color tokens that violated the repository's own 4.5:1 contrast floor, added `--n-9`, and fixed the WCAG contrast formula for OKLCH colors.
- Fixed invalid or misleading CSS/ARIA snippets: container query naming, `@custom-media` support, unique view-transition names, reduced-motion handling, tooltip accessibility, font variation settings, and shadow recipes.
- Replaced the stale demo-build reference with a real example.
- Harmonized the responsive floor to 320px CSS width and 200% zoom across `SKILL.md`, `references/layout.md`, and `references/critique.md`.
- Removed a Cyrillic homoglyph from an `ARIA` reference.

### Changed

- `SKILL.md` frontmatter now records `license`, `compatibility`, and version metadata.
- Design-plan and `DESIGN.md` templates now require an explicit component/library strategy and dependency provenance.
- Quality-floor language clarifies the narrow `grid-template-rows` disclosure exception and scroll-timeline reduced-motion behavior.

## 1.0.0 - 2026-12-10

Initial public skill: the five-step loop, thirteen reference playbooks, three templates, and the hosted visual-reference library guide.
