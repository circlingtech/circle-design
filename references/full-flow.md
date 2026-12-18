# The Full Flow

This is the **mandatory operating procedure** for every UI task that involves a plan, a component, a dependency, or more than one file. It chains the loop in `SKILL.md` to the deep-dive library, the offline catalog, the checklists, and the prompt libraries so nothing important is left to memory.

Small exception: pure copy edits, token swaps inside an existing system, and bug fixes that do not change layout may enter at the relevant stage - but the quality floor and a critique still apply at the end.

## Gates

Each stage ends in a gate. A gate passes only when its artifact exists in the workspace. Do not start stage N+1 until gate N has passed; "looks fine" is not a gate.

| Gate | Stage | Artifact that must exist | Pass condition |
| --- | --- | --- | --- |
| G0 | Intake | Task card | Subject, audience, primary job, and surface mode named |
| G1 | Ground | Grounded section of `templates/design-plan.md` | Mode classified; one domain guide opened; research prompts answered |
| G2 | Plan | Completed `templates/design-plan.md` | Catalog sequence run; shortlist of 3-5 ids recorded; one chosen or explicitly declined |
| G3 | Challenge | Filled "Uniqueness review" section | Swap, similar-prompt, default-dependency, and anti-slop tests answered; what changed recorded |
| G4 | Build | Working code with states | Stack guide loaded; every component's deep dive implemented; quality floor met |
| G5 | Critique | Signed checklist + critique note | `checklists/pre-flight.md` run; mode checklist run; at least one iteration recorded |
| G6 | Handoff | Handoff note | Decision log, state inventory, and next actions written |

## Stage 0 - Intake (gate: G0)

- Write a one-sentence task card: what the product is, who uses it, the one job, and the surface mode (Persuade / Operate / Read / Experience - see `references/modes.md`).
- If the brief is vague, propose ONE concrete subject before designing. Do not design for "a startup".
- List any hard constraints: existing stack, brand, deadline, performance budget.

## Stage 1 - Ground (gate: G1)

- Open **one** domain guide that matches the task via `references/deep-index.md` -> `references/domains/`. A SaaS dashboard task opens `references/domains/saas-dashboard.md`; a store opens `references/domains/ecommerce-storefront.md`. Load only that one.
- Mine the subject's world: artifacts, materials, vernacular, numbers. Record five concrete words only this product would use.
- Run the research prompts in `prompts/research-prompts.md` - at minimum "Subject mining" and "Audience skepticism".
- Artifact: fill the **Subject** section of `templates/design-plan.md`.

## Stage 2 - Plan (gate: G2) - catalog use is mandatory

Never skip the catalog sequence, even if you "already know" a library. The queries are the evidence that the choice was made for this brief.

```bash
# 1. Know what you are searching.
python3 scripts/query_catalog.py --stats
python3 scripts/query_catalog.py --facets component_tags

# 2. Query narrowly: component tag + stack (+ mode/license/tier only as real constraints).
python3 scripts/query_catalog.py --component <tag> --stack <stack> --mode <mode> --limit 5

# 3. Inspect each shortlist candidate as JSON before choosing.
python3 scripts/query_catalog.py --id <github:owner/repo or npm:package> --json
```

- Shortlist **3-5 entries** (one flagship, one established, one specialist when the catalog allows). Discard mismatches.
- Choose **one** component system, one icon set, one motion language - or explicitly decline with the reason ("nothing fits; building from semantic HTML").
- Run `prompts/concept-prompts.md` ("Three directions" + "Swap test") for the visual direction.
- Fill the **Components & libraries** and **Color / Type / Layout / Signature** sections of `templates/design-plan.md`.
- Full selection rubric: `references/implementation-catalog.md`.

## Stage 3 - Challenge (gate: G3)

- **Swap test** - replace the product name with a competitor's; anything that still fits is a default.
- **Similar-prompt test** - name the generic answer; remove at least the most visible tell (see `references/anti-slop.md`).
- **Default-dependency test** - if the chosen library would win every brief, re-query the catalog with the brief's real constraints or decline it.
- Take **5-10 critique questions** for your context from `references/appendix-questions.md` and answer them with evidence, not adjectives.
- Artifact: the **Uniqueness review** section filled, including "what changed after this stage".

## Stage 4 - Build (gate: G4)

- Load **one** stack guide from `references/stacks/` that matches the project's stack (React, Next.js, Vue, Svelte, vanilla, Tailwind, Web Components, Astro).
- For **each component you build**, open its deep dive in `references/components/` (find it via `references/deep-index.md`) and implement its state matrix, keyboard behavior, and ARIA contract - not just the happy path. If no deep dive exists, use the state matrix in `references/components.md` plus the relevant entries in `references/appendix-patterns.md`.
- Run `prompts/implementation-prompts.md` - at minimum "Token translation", "Component contract", and "Floor first".
- The quality floor in `SKILL.md` is non-negotiable: 320px reflow, visible focus, reduced motion, contrast pairs, real content, 44px targets.

## Stage 5 - Critique (gate: G5) - checklist use is mandatory

- Run `checklists/pre-flight.md` end to end.
- Run the mode-relevant checklist: `checklists/accessibility.md` on every build; `checklists/visual-craft.md` before polish sign-off; `checklists/production.md` before merge.
- Run `prompts/critique-prompts.md` - at minimum "Three-second test", "Squint hierarchy", "State sweep", and "Floor audit".
- Iterate at least once and record what changed. Evidence beats intention: screenshot if the environment allows it.

## Stage 6 - Handoff (gate: G6)

- Run `checklists/production.md` as the last gate.
- Run `prompts/handoff-prompts.md`: decision log, state inventory, token map, quality evidence, next actions.
- Artifact: a short handoff note in the workspace - enough for a teammate (or a later agent session) to continue without a meeting.

## Flow record

Keep one scratch note in the workspace for the whole task:

- Surface mode + domain guide opened
- Exact catalog commands run, the shortlist ids, and the chosen id (or "declined: <reason>")
- Stack guide opened and component deep dives implemented
- Checklists run and prompts used
- What changed after Challenge and after Critique

## Failure paths

- **No catalog entry fits** - record "declined" with the reason and build the component from semantic HTML and the playbooks. The flow still runs; only the dependency changes.
- **No component deep dive exists** - use `references/components.md` plus `references/appendix-patterns.md` for that component, and consider adding a deep dive later.
- **Time-boxed fix** (a genuine ten-minute change) - stages 0-2 may compress to one paragraph, but G4 (floor) and G5 (critique + checklist) never skip.

## Flow anti-patterns (what agents actually skip)

- Querying the catalog **after** writing the code, to justify a pre-chosen library.
- Shortlisting one entry and calling it research.
- Loading five deep dives at once instead of one per stage - the index is a map, not a reading list.
- Running the checklist from memory instead of the file.
- Treating the gates as documentation instead of artifacts: if the design plan is not filled in, G2 has not passed.
