# DESIGN.md - Platen & Co.

> Example of `templates/DESIGN.md` filled in for the demo typewriter-service page in `examples/platen/index.html`. Real values from that build - copy the *shape*, not the taste.

## Principles

Platen & Co. is a repair shop, and the page is its paperwork. Every element should look like it came off the bench: a work order, an invoice line, a stamped tag. The design believes that a hundred small machines agreeing to do one thing is beautiful, and that the interface should show its working parts rather than hide them behind polish.

## Voice & copy

- Tone: plainspoken bench talk - dry, warm, exact.
- Vocabulary: "bench slot", "platen", "drawband", "quoted at the bench", "roll it in".
- Do: name the machine parts, give real prices, finish with a human detail.
- Don't: marketing superlatives ("amazing service!"), exclamation marks, vague promises.

## Tokens

### Color

| Token | Value | Use |
| --- | --- | --- |
| `--paper` | `oklch(0.945 0.008 85)` | page ground |
| `--paper-2` | `oklch(0.915 0.010 85)` | tag edge, pressed surfaces |
| `--ink` | `oklch(0.235 0.012 60)` | text, rules, primary button |
| `--steel` | `oklch(0.51 0.012 75)` | secondary text, field labels |
| `--line` | `oklch(0.80 0.012 80)` | hairlines, dotted leaders |
| `--red` | `oklch(0.52 0.17 30)` | ONE job: the two-tone ribbon (headline second line, stamp, hover) |
| `--on-ink` | `oklch(0.98 0.005 85)` | label on ink-filled controls |

### Type

| Role | Family | Size | Weight | Line-height | Tracking |
| --- | --- | --- | --- | --- | --- |
| display | Archivo | `clamp(2.6rem, 1.6rem + 4.2vw, 5rem)` | 800 | 0.98 | -0.03em |
| h2 | Archivo | 1.35rem | 800 | 1.2 | -0.01em |
| body | Archivo | 1rem | 400 | 1.6 | 0 |
| lead | Archivo | `clamp(1.05rem, 1rem + 0.35vw, 1.25rem)` | 400 | 1.55 | 0 |
| data / labels | IBM Plex Mono | 0.8125rem | 400-500 | 1.5 | 0.01em |

Rule: mono is only for machine data - ticket numbers, dates, prices. Never for prose. The example uses system fallbacks if Archivo and IBM Plex Mono are not installed.

### Space / radius / shadow / motion

- Space scale: `0.25 / 0.5 / 0.75 / 1 / 1.5 / 2 / 3 / 4 / 6 rem`
- Radius: buttons are pills; paper cards are 6px; nothing else is rounded.
- Shadow recipes (valid CSS):
  - `--shadow-paper: 0 1px 2px color-mix(in oklab, var(--ink) 6%, transparent), 0 10px 28px color-mix(in oklab, var(--ink) 8%, transparent);`
  - `--shadow-tag: 4px 4px 0 var(--paper-2), 4px 4px 0 1px var(--line);`
- Motion: 180ms, `cubic-bezier(0.16, 1, 0.3, 1)`; hover/active only; reduced motion removes all transitions and transforms.

## Quality floor

- 320px CSS width and 200% zoom, no horizontal scroll.
- Skip link, semantic landmarks, visible `:focus-visible` ring, logical tab order.
- `--ink` on `--paper` is about 14:1; `--steel` on `--paper` is about 4.9:1; `--on-ink` on `--ink` is about 15:1.
- Touch targets >= 44px; no hover-only essential actions.
- No external fonts, images, scripts, or network requests in the example.

## Components

### Button
- Variants: primary (ink fill, paper label), link (underline, red on hover).
- States: default / hover (red) / focus-visible (red ring, 3px offset) / active (1px down).
- Rule: one primary per view; a phone number is a link, never a button.

### Work tag
- A paper card rotated ~0.6deg with punched-edge left border, mono fields, checkbox list, and one rotated stamp.
- Rule: the stamp is the only rotation besides the card itself; never two stamps.

### Ticket line
- `number - name - dotted leader - price` row.
- Rule: prices right-aligned, dotted leader is aria-hidden filler.

## Component sources

| Need | Catalog id / package | Version | License | Why this one | Review date |
| --- | --- | --- | --- | --- | --- |
| Layout, buttons, work tag, ticket line | none - hand-rolled semantic HTML/CSS | n/a | MIT (this repository) | The page is a single artifact; a component system would add weight and flatten the paperwork metaphor. | 2026-12-12 |

No catalog dependency was used. If this grew into a multi-page repair portal, query `scripts/query_catalog.py` for a form/table system and record the chosen `id` here.

## Patterns

- **Page template**: masthead -> cut line -> hero (statement + tag) -> invoice list -> bench notes -> footer strip.
- **Forms**: none on this page; when added, labels above fields, errors in plain bench talk.
- **Empty states**: "Nothing on the bench - bring us something broken."
- **Loading**: skeleton lines styled as faint ledger rules, never a spinner.

## Do / Don't

| Do | Don't |
| --- | --- |
| Let hairlines and dotted leaders do the separating | Wrap every block in a card |
| Use the red like a two-tone ribbon shift | Use red for buttons, links, icons and headings at once |
| Write prices as if on an invoice | Invent "99.9% satisfaction" numbers |
| Keep the tag slightly imperfect (rotation, stamp) | Add more than one stamp or rotation |
