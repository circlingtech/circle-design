# Circle Design

An all-rounder frontend design skill for AI coding agents. It turns "make it look good" into a process: ground the design in the subject, plan a token system and one signature idea, challenge the plan against anti-slop tests, choose dependencies deliberately, build to a quality floor, then critique the result like a stranger would.

Not a checklist to decorate a page with - a way of making decisions.

**Version 3.0.0** is a **38,000+ line** deep-dive skill. It includes an offline catalog of **1,682 verified frontend design libraries, component collections, and UI packages**, plus 49 domain/stack/component/playbook/checklist/prompt guides and four context-specific appendices with 1,620 checkable patterns, anti-patterns, and critique questions. Agents load one relevant deep dive at a time instead of dumping everything into context.

## The loop

1. **Ground** - subject, audience, primary job, surface mode (Persuade / Operate / Read / Experience).
2. **Plan** - a one-page design plan: named palette, type roles, layout concept + ASCII wireframe, signature idea, component strategy, principles.
3. **Challenge** - swap test, similar-prompt test, default-dependency test, anti-slop sweep. Revise and say what changed.
4. **Build** - implement against the quality floor: states, focus, contrast, reduced motion, 320px reflow, touch targets, real content.
5. **Critique** - squint test, 3-second test, screenshots when available, "remove one accessory", 12-point rubric. Iterate at least once.

For anything bigger than a one-line fix, the loop runs as the **full flow** ([references/full-flow.md](references/full-flow.md)): seven gated stages whose artifacts force the task to use the bundled libraries and components - one domain guide in Ground, a mandatory `query_catalog.py` shortlist (3-5 of the 1,682 entries) in Plan, one stack guide plus a component deep dive per component in Build, `checklists/` + `prompts/` in Critique, and `checklists/production.md` + `prompts/handoff-prompts.md` at Handoff. No gate passes without its artifact.

## What's inside

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | The core playbook, quality floor, and reference map |
| [references/anti-slop.md](references/anti-slop.md) | Catalog of AI-design tells and their fixes |
| [references/modes.md](references/modes.md) | What "good" means on Persuade / Operate / Read / Experience surfaces |
| [references/typography.md](references/typography.md) | Choosing and setting type |
| [references/color.md](references/color.md) | OKLCH palettes, dark mode, contrast |
| [references/layout.md](references/layout.md) | Composition, grids, responsive structure |
| [references/motion.md](references/motion.md) | Timing, easing, recipes, reduced motion |
| [references/components.md](references/components.md) | State matrix and component patterns |
| [references/ux-copy.md](references/ux-copy.md) | Interface writing |
| [references/accessibility.md](references/accessibility.md) | Accessibility as design material |
| [references/design-systems.md](references/design-systems.md) | Tokens and CSS architecture |
| [references/critique.md](references/critique.md) | The review rubric |
| [references/stacks.md](references/stacks.md) | Implementation notes per stack |
| [references/circledesign-lib.md](references/circledesign-lib.md) | Hosted visual-reference library contract |
| [references/implementation-catalog.md](references/implementation-catalog.md) | How to choose from the 1,000+ entry implementation catalog |
| [references/full-flow.md](references/full-flow.md) | The mandatory gated procedure linking the loop to the catalog, deep dives, checklists, and prompts |
| [references/deep-index.md](references/deep-index.md) | Index of the full deep-dive library |
| [references/domains/saas-dashboard.md](references/domains/saas-dashboard.md) | Example domain guide; 13 domain guides live in `references/domains/` |
| [references/stacks/react.md](references/stacks/react.md) | Example stack guide; 8 stack guides live in `references/stacks/` |
| [references/components/dialog.md](references/components/dialog.md) | Example component deep dive; 12 component guides live in `references/components/` |
| [playbooks/landing-page.md](playbooks/landing-page.md) | Example end-to-end playbook; 6 playbooks live in `playbooks/` |
| [checklists/production.md](checklists/production.md) | Example verification checklist; 4 checklists live in `checklists/` |
| [prompts/critique-prompts.md](prompts/critique-prompts.md) | Example prompt library; 6 libraries live in `prompts/` |
| [references/appendix-patterns.md](references/appendix-patterns.md) | 540 context-specific patterns with checks, failure modes, and guards |
| [references/appendix-glossary.md](references/appendix-glossary.md) | Applied design vocabulary with decisions, checks, and misuses |
| [references/appendix-anti-patterns.md](references/appendix-anti-patterns.md) | 540 context-specific anti-patterns with concrete repairs |
| [references/appendix-questions.md](references/appendix-questions.md) | 540 context-specific critique questions with evidence and levers |
| [scripts/generate_deep_dives.py](scripts/generate_deep_dives.py) | Deterministic generator for the deep-dive library |
| [assets/catalog/libraries.jsonl](assets/catalog/libraries.jsonl) | Offline JSONL catalog: 1,682 entries |
| [assets/catalog/catalog-manifest.json](assets/catalog/catalog-manifest.json) | Catalog provenance, counts, filters, and checksum |
| [scripts/query_catalog.py](scripts/query_catalog.py) | Dependency-free catalog search |
| [templates/design-plan.md](templates/design-plan.md) | One-page brief template |
| [templates/DESIGN.md](templates/DESIGN.md) | Design-system documentation template |
| [templates/DESIGN.example.md](templates/DESIGN.example.md) | The template filled in - a worked example |
| [examples/platen/index.html](examples/platen/index.html) | Self-contained implementation of the worked example |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Editorial rules, validation, and catalog maintenance |
| [CHANGELOG.md](CHANGELOG.md) | User-visible changes and versions |

## Install

The repository root **is** the skill folder: it contains `SKILL.md`, `references/`, `templates/`, `assets/`, and `scripts/` at the top level. Copy that folder into the skills directory your agent host reads:

| Scope | Path |
| --- | --- |
| Project | `.agents/skills/circle-design/` |
| Global | `~/.agents/skills/circle-design/` |

```bash
# Into a project
python3 scripts/install_skill.py --project /path/to/project

# Into your global Agent Skills directory
python3 scripts/install_skill.py --global

# Into an exact target
python3 scripts/install_skill.py --target /path/to/.agents/skills/circle-design --force
```

`.agents/skills` is the primary convention. Some hosts also read `.claude/skills/` or a host-specific directory - use whichever your host documents. The skill ID is `circle-design` (derived from the folder name). The installed skill works offline; no package install or API key is required.

## Use

- Mention it: `@circle-design or /circle-design build a landing page for ...`
- Or just ask for UI work and let the agent load it when relevant.
- Works for new pages, components, redesigns, polish passes and design reviews.

## Choose a library or component

The catalog is progressive: agents query it, shortlist 3-5 entries, inspect upstream docs/source, then choose. Never load the whole JSONL into context.

```bash
python3 scripts/query_catalog.py --stats
python3 scripts/query_catalog.py --query "date picker" --stack react --limit 5
python3 scripts/query_catalog.py --component command-palette --license MIT --limit 5
python3 scripts/query_catalog.py --component data-table --stack web-components --mode operate --limit 5
python3 scripts/query_catalog.py --id github:shadcn-ui/ui --json
python3 scripts/query_catalog.py --facets component_tags
```

Filters include `--stack`, `--category`, `--component`, `--mode`, `--source`, `--tier`, `--license`, `--min-stars`, and `--min-downloads`. See [references/implementation-catalog.md](references/implementation-catalog.md) for the selection rubric.

Catalog provenance: topic-filtered public GitHub repositories with 100+ stars and npm packages with 1,000+ weekly downloads. Awesome lists, agent skills, courses, starter apps, backend-only packages, native-only APIs, archived repositories, and forks are filtered out. Metadata is a shortlist signal, not an endorsement: verify the upstream license, accessibility claims, maintenance, and fit with the brief.

## Visual reference library

The skill can pull real design references from the hosted library at `https://circledesign-lib.pages.dev` (`/manifest.json` indexes the webp files). Agents validate the manifest, fetch one reference at a time, inspect it, and extract structure - never identity. If the library is unreachable, the written playbooks carry the work. The live contract is documented in [references/circledesign-lib.md](references/circledesign-lib.md) and validated against `assets/schemas/visual-manifest.schema.json`.

## Validate

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

The validator checks frontmatter, every path token and Markdown link, catalog integrity and checksum, contrast regression pairs, guidance invariants, deep-dive quality (no placeholder boilerplate or padded appendices), the worked example, and the **15,000-line substantive-content floor**. CI also verifies that regenerating the deep dives produces no diff, then runs catalog query and installation smoke tests.

To regenerate the deep-dive library after editing the knowledge tables in `scripts/generate_deep_dives.py`:

```bash
python3 scripts/generate_deep_dives.py
python3 scripts/validate_skill.py
```

To regenerate the catalog (maintainers only; requires `gh` or `GITHUB_TOKEN` and network access):

```bash
python3 scripts/refresh_catalog.py
python3 scripts/validate_skill.py
```

## Design principles (the short list)

- Spend boldness in one place.
- Structure is information: borders, numbers and labels must encode meaning.
- Typography carries the personality - one or two families, never three.
- Motion either shows what changed or directs attention.
- Copy is design content.
- Every default is a choice you didn't make.
- Accessibility is design material, not a final audit.

## License

MIT - see [LICENSE](LICENSE).
