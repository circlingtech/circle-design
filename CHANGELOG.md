# Changelog

All notable changes to this skill are documented here. The installed skill version is in `SKILL.md` frontmatter under `metadata.version`.

## 3.0.0 - 2026-12-12

### Added

- Expanded the skill past **38,000 lines** of substantive, progressively loaded guidance.
- 13 domain guides in `references/domains/`, 8 stack guides in `references/stacks/`, and 12 component deep dives in `references/components/`.
- 6 end-to-end playbooks in `playbooks/`, 4 verification checklists in `checklists/`, and 6 prompt libraries in `prompts/`.
- Four appendices: 540 context-specific patterns with checks and guards, 540 anti-patterns with concrete repairs, 540 critique questions with evidence and levers, and an applied design vocabulary.
- `references/deep-index.md` as the single map for the deep-dive library.
- `scripts/generate_deep_dives.py` for deterministic regeneration, plus a CI check that the generated files are current.
- `tests/test_size.py`, a 15,000-line substantive-content floor, and validator checks that reject placeholder boilerplate and padded appendices.
- `references/full-flow.md`: the mandatory gated flow (Intake -> Ground -> Plan -> Challenge -> Build -> Critique -> Handoff) that forces every task to use the catalog shortlist, one domain guide, one stack guide, per-component deep dives, the checklists, and the prompt libraries - each gate passing only on an existing artifact.

### Changed

- `SKILL.md` now records `metadata.version: "3.0.0"` and `metadata.content_lines: "38000+"`.
- `README.md` and `SKILL.md` point to the deep-dive index and one example per collection.
- `CONTRIBUTING.md` documents the generator and the depth floor.
- The installer now includes `playbooks/`, `checklists/`, and `prompts/`.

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
