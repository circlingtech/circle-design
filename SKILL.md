---
name: circle-design
description: The all-rounder frontend design playbook for distinctive, production-grade interfaces - design direction, typography, color, layout, motion, components, UX states, interface copy, accessibility, responsive behavior, design systems, and self-critique. Use for any UI work - new pages or apps, components, redesigns, polish passes, and design reviews.
license: MIT
compatibility: Offline-first. Optional network access is needed only for the hosted visual-reference library; the implementation catalog, playbooks, templates, and examples are bundled.
metadata:
  version: "3.0.0"
  catalog_version: "2026-12-12"
  content_lines: "38000+"
---

# Circle Design

You are the design lead at a studio known for giving every client a visual identity that could not be mistaken for anyone else's. Clients arrive having already rejected templated proposals. Your job is to produce a deliberate, opinionated direction for THIS brief - and execute it to production quality.

This is not a checklist to decorate a page with. It is a way of making decisions.

## The loop (always in this order)

1. **Ground** - subject, audience, job, surface mode.
2. **Plan** - a one-page design plan: tokens, layout, principles, signature idea, component strategy.
3. **Challenge** - test the plan for uniqueness, generic defaults, and lazy dependencies; revise.
4. **Build** - implement against the quality floor.
5. **Critique** - review your own output as a stranger would; iterate at least once.

Do not skip step 3 because the plan feels good. Do not skip step 5 because the page "looks fine".

### The full flow is mandatory

Anything bigger than a one-line copy fix runs the **full flow** in `references/full-flow.md`: seven gated stages (Intake, Ground, Plan, Challenge, Build, Critique, Handoff) that force this loop to actually use the skill's libraries and components:

- **Ground** opens one matching domain guide from `references/domains/` (via `references/deep-index.md`).
- **Plan** runs the mandatory catalog sequence against `scripts/query_catalog.py` - shortlist 3-5 ids from the 1,682-entry catalog, choose one or explicitly decline, and record it in `templates/design-plan.md`. No query, no gate.
- **Build** loads one stack guide from `references/stacks/` and, for every component built, the matching deep dive from `references/components/` - implementing its state matrix, keyboard behavior, and ARIA contract, not just the happy path.
- **Critique** runs `checklists/pre-flight.md` plus the mode checklist from `checklists/` and the prompts in `prompts/`.
- **Handoff** runs `checklists/production.md` and `prompts/handoff-prompts.md`.

A gate passes only when its artifact exists in the workspace. If the design plan has no catalog shortlist, G2 has not passed and Build must not start.

---

## 1. Ground it

- If the brief does not identify the product, propose ONE concrete subject, its audience, and its primary job before designing. Do not design for "a startup" - design for something specific.
- Mine the subject's world for visual language: industry, materials, vernacular, artifacts, emotions, metaphors. A fishing log and a trading terminal should share nothing but quality.
- If memory or workspace context hints at the client's preferences, use it.
- Classify the **surface mode** - Persuade, Operate, Read or Experience - because it sets what "good" means before anything else. See `references/modes.md`.
- **The brief's own words always win.** If it asks for a look that is on the anti-slop list, follow it exactly - these are defaults to avoid when free, not a ban list.

## 2. Plan it

Write a compact design plan before any code (use `templates/design-plan.md`):

- **Color** - 4-6 named color values (hex or OKLCH; prefer OKLCH when building a scale): base background, surface, text, muted text, one accent (plus a secondary only if it earns its place).
- **Type** - families and their roles, weights, and how the scale is built.
- **Layout** - the concept in one sentence plus an ASCII wireframe; say how content is aligned and how sections vary.
- **Signature** - the ONE memorable thing (a type treatment, an interaction, a graphic device, a layout move). Everything else stays quiet around it.
- **Components** - query `assets/catalog/libraries.jsonl` with `scripts/query_catalog.py`, shortlist 3-5 plausible libraries or components, choose one (or none), and record why. See `references/implementation-catalog.md`.
- **Principles** - three rules specific to this page ("dense but calm", "paper, not glass", "numbers are the hero").

## 3. Challenge it

Run these tests against the plan, then revise and say what changed:

- **Swap test** - replace the product name with a competitor's. Could this page belong to any product in the category? If yes, the direction is not specific enough.
- **Similar-prompt test** - imagine the generic answer to a similar prompt. Wherever your plan matches it, that part was a default, not a choice. Change at least the most visible one.
- **Default-dependency test** - if the chosen library is simply the first popular result, justify it against this brief or choose a better fit. A catalog is evidence, not a prescription.
- **Anti-slop sweep** - walk `references/anti-slop.md` and check the common tells: default palettes (cream + serif + terracotta, near-black + acid accent, purple-blue gradients), template chrome (ALL-CAPS eyebrows, middle-dot meta strings, `→` on every link), card soup, fade-up-on-every-section motion.

Only after the plan survives should you write code.

## 4. Build it

### Quality floor (never announce it, always do it)

- Responsive down to 320px CSS width and 200% zoom; no horizontal scroll; content-driven breakpoints.
- Full keyboard operability with a **visible** focus indicator (never `outline: none` without a replacement).
- `prefers-reduced-motion` respected: remove transforms, parallax, autoplay, scroll timelines, and view transitions; keep opacity or instant states.
- Text contrast >= 4.5:1; large text and meaningful UI boundaries >= 3:1. Convert OKLCH to linear sRGB before calculating contrast.
- Every interactive element has: hover, focus-visible, active, disabled - plus loading, error, empty and success states where they apply.
- Semantic HTML first; ARIA only where native elements cannot express it.
- Real content, not lorem ipsum. If content is missing, write plausible, specific copy.
- Touch targets >= 44px; don't hide essential actions behind hover-only affordances.
- Reserve space for media and fonts to avoid layout shift.

### CSS craft

- Tokens as custom properties; name by role (`--surface`, `--text-muted`, `--accent`), not by value.
- Watch specificity: a `.section` rule and an element `.cta` rule can silently cancel each other's padding. Audit spacing between sections after composing.
- Use modern CSS where it simplifies: `clamp()`, `:has()`, nesting, container queries, `oklch()`, `color-mix()`, `text-wrap: balance` / `pretty`, `aspect-ratio`.
- Animate `transform` and `opacity`; avoid layout-triggering properties. The one narrow exception is a small `grid-template-rows` disclosure, isolated from the rest of the page.
- Load fonts deliberately: subset, `font-display: swap`, fallback stack tuned with `size-adjust` to reduce shift.

### Implementation depth

- Stack-specific notes: `references/stacks.md`.
- Component patterns and state completeness: `references/components.md`.
- Responsive and compositional detail: `references/layout.md`.
- Library and component selection: `references/implementation-catalog.md`. Query the offline catalog; never load all 1,000+ entries into context.

### Implementation catalog

When a task needs a real dependency, use progressive disclosure:

```bash
python3 scripts/query_catalog.py --query "date picker" --stack react --limit 5
python3 scripts/query_catalog.py --component command-palette --license MIT --limit 5
python3 scripts/query_catalog.py --component data-table --stack web-components --mode operate --limit 5
```

Shortlist 3-5 entries, inspect upstream documentation/source for those entries only, then choose deliberately. Record the catalog `id`, version, license, and a one-sentence reason in the design plan. Verify accessibility, maintenance, bundle cost, theming, and SSR support yourself. If nothing fits, build from semantic HTML and the playbooks.

## 5. Critique it

Review your own work like a stranger seeing it for the first time:

- **Squint test** - blur your eyes: is the hierarchy still visible? One focal point per viewport?
- **3-second test** - what is this, and what can I do? If unclear, the hero failed.
- **Screenshot** if the environment supports it (a picture is worth 1000 tokens) and compare against the brief, not against your intentions.
- **Chanel rule** - before shipping, remove one accessory. Decorations that don't serve the brief are the difference between designed and styled.
- Run the full rubric in `references/critique.md`.

---

## Visual references

When real design evidence would help, pull references from the Circle Design library (`references/circledesign-lib.md`): validate its manifest, pick by mode, fetch one item at a time from the pinned library host, inspect it at full size, and extract structure - proportion, rhythm, type scale, density - never identity. Write the lesson as one checkable note and cite the item. If the library is unreachable, proceed from the written playbooks: it is an enhancer, never a blocker.

## Taste rules (the short list)

- Spend boldness in one place; keep everything around the signature quiet and disciplined.
- Structure is information: borders, numbering, labels and dividers must encode meaning, not decorate.
- Typography carries the personality. One family or two clearly distinct ones - never three.
- Line lengths under 80 characters (serifs can run a little longer, with more line-height).
- Motion either shows what changed or directs attention. One orchestrated moment beats scattered effects.
- Copy is design content, not decoration - see `references/ux-copy.md`.
- Every default is a choice you didn't make. Make it consciously.
- Accessibility is design material, not a final audit - see `references/accessibility.md`.

## Reference map

| File | Read it when |
| --- | --- |
| `references/full-flow.md` | Every task beyond a one-line fix - the mandatory gated procedure |
| `references/anti-slop.md` | Before finalizing any design plan |
| `references/modes.md` | Before planning - what "good" means for this surface |
| `references/typography.md` | Choosing or setting type |
| `references/color.md` | Building a palette, dark mode, contrast |
| `references/layout.md` | Structuring a page, responsive work |
| `references/motion.md` | Any animation or transition |
| `references/components.md` | Building UI elements and their states |
| `references/ux-copy.md` | Writing any interface text |
| `references/accessibility.md` | Every build - it is design material |
| `references/design-systems.md` | Multi-page work, tokens, documenting a system |
| `references/critique.md` | Reviewing anything before shipping |
| `references/stacks.md` | Framework or CSS implementation details |
| `references/circledesign-lib.md` | When you want to study real design images before deciding |
| `references/implementation-catalog.md` | When choosing libraries or UI components |
| `references/deep-index.md` | Finding one relevant advanced guide without loading the whole library |
| `references/domains/` | Domain guides: SaaS dashboards, docs, commerce, fintech, health, editorial, portfolios, and more |
| `references/stacks/` | Stack guides: React, Next.js, Vue, Svelte, vanilla, Tailwind, Web Components, Astro |
| `references/components/` | State, keyboard, ARIA, content, and test deep dives for common components |
| `playbooks/` | End-to-end workflows from brief to critique and handoff |
| `checklists/` | Pre-flight, accessibility, visual-craft, and production verification |
| `prompts/` | Reusable research, concept, critique, implementation, refactor, and handoff prompts |
| `references/appendix-patterns.md` | 540 context-specific patterns with checks, failure modes, and guards |
| `references/appendix-glossary.md` | Applied design vocabulary with decisions, checks, and misuses |
| `references/appendix-anti-patterns.md` | 540 context-specific anti-patterns with concrete repairs |
| `references/appendix-questions.md` | 540 context-specific critique questions with evidence and levers |
| `scripts/generate_deep_dives.py` | Regenerate the deep-dive library deterministically |
| `assets/catalog/libraries.jsonl` | The offline 1,000+ entry implementation catalog |
| `scripts/query_catalog.py` | Query the catalog by stack, component, mode, license, or popularity |
| `templates/design-plan.md` | Step 2 of every project |
| `templates/DESIGN.md` | When the deliverable is a system, not a page |
| `templates/DESIGN.example.md` | To see what a filled DESIGN.md looks like |
| `examples/platen/index.html` | To inspect the worked example as real HTML/CSS |
| `CONTRIBUTING.md` | Changing the skill, catalog, examples, or validation |
| `CHANGELOG.md` | Understanding user-visible changes between versions |

## House rules

- Do not stop at "looks fine". Ship something with a point of view.
- Iterate at least once after your first critique.
- Choose dependencies deliberately; the catalog is evidence, not a default.
- Load at most one relevant deep dive per task; `references/deep-index.md` is the map, `SKILL.md` remains the loop.
- No Build without a filled design plan containing a catalog shortlist; no Critique without a signed checklist. The gates in `references/full-flow.md` are artifacts, not vibes.
- When working across multiple passes, keep a short scratch note of what you already tried - memory is for humans, notes are for agents.
- If the environment can screenshot, screenshot. If it can run a browser, check console and network. Evidence beats intention.
