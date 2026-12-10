# Circle Design

An all-rounder frontend design skill for AI coding agents. It turns "make it look good" into a process: ground the design in the subject, plan a token system and one signature idea, challenge the plan against anti-slop tests, build to a quality floor, then critique the result like a stranger would.

Not a checklist to decorate a page with - a way of making decisions.

## The loop

1. **Ground** - subject, audience, primary job, surface mode (Persuade / Operate / Read / Experience).
2. **Plan** - a one-page design plan: named palette, type roles, layout concept + ASCII wireframe, signature idea, principles.
3. **Challenge** - swap test, similar-prompt test, anti-slop sweep. Revise and say what changed.
4. **Build** - implement against the quality floor (states, focus, contrast, reduced motion, touch targets, real content).
5. **Critique** - squint test, 3-second test, screenshots when available, "remove one accessory", 12-point rubric. Iterate at least once.

## What's inside

| File | Purpose |
| --- | --- |
| `SKILL.md` | The core playbook and reference map |
| `references/anti-slop.md` | Catalog of AI-design tells and their fixes |
| `references/modes.md` | What "good" means on Persuade / Operate / Read / Experience surfaces |
| `references/typography.md` | Choosing and setting type |
| `references/color.md` | OKLCH palettes, dark mode, contrast |
| `references/layout.md` | Composition, grids, responsive structure |
| `references/motion.md` | Timing, easing, recipes, reduced motion |
| `references/components.md` | State matrix and component patterns |
| `references/ux-copy.md` | Interface writing |
| `references/accessibility.md` | Accessibility as design material |
| `references/design-systems.md` | Tokens and CSS architecture |
| `references/critique.md` | The review rubric |
| `references/stacks.md` | Implementation notes per stack |
| `references/circledesign-lib.md` | How to use the visual reference library |
| `templates/design-plan.md` | One-page brief template |
| `templates/DESIGN.md` | Design-system documentation template |
| `templates/DESIGN.example.md` | The template filled in - a worked example |

## Install

Copy the `circle-design/` folder into the skills directory your agent host reads:

| Scope | Path |
| --- | --- |
| Project | `.agents/skills/circle-design/` |
| Global | `~/.agents/skills/circle-design/` |

`.agents/skills` is the primary convention (the shared Agent Skills layout). Some hosts also read `.claude/skills/` or a host-specific directory - use whichever your host documents. The skill ID is `circle-design` (derived from the folder name).

## Use

- Mention it: `@circle-design or /circle-design build a landing page for ...`
- Or just ask for UI work and let the agent load it when relevant.
- Works for new pages, components, redesigns, polish passes and design reviews.

## Visual reference library

The skill can pull real design references from the hosted library at
`https://circledesign-lib.pages.dev` (`/manifest.json` indexes the webp files).
Agents fetch one reference at a time, inspect it, and extract structure - never identity. If the library is unreachable, the written playbooks carry the work.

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
