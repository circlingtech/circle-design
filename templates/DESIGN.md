# DESIGN.md - <product>

> The living design system document. Update it when the system changes; it is the source of truth for humans and agents alike.

## Principles

<3-5 sentences, specific to this product. Not "modern and clean" - what THIS product believes.>

## Voice & copy

- Tone: <register>
- Vocabulary: <canonical names for key concepts>
- Do: <...>
- Don't: <...>

## Tokens

### Color

| Token | Value | Use |
| --- | --- | --- |
| `--bg` | | page background |
| `--surface` | | cards, panels |
| `--border` | | hairlines |
| `--text` | | body |
| `--text-muted` | | secondary |
| `--accent` | | <its 1-2 jobs> |
| `--on-accent` | | label text on accent |
| `--danger` / `--success` / `--warning` | | semantic |

### Type

| Role | Family | Size | Weight | Line-height | Tracking |
| --- | --- | --- | --- | --- | --- |
| display | | | | | |
| h1 | | | | | |
| body | | | | | |
| small | | | | | |
| data | | | | | |

### Space / radius / shadow / motion

- Space scale: `<list>`
- Radius: `<sm / md / lg / pill - and which components use which>`
- Shadow: `<valid CSS recipes using var() / color-mix()>`
- Motion: `<durations, easings, what animates, reduced-motion behavior>`

## Quality floor

- Responsive to 320px CSS width and 200% zoom; no horizontal scroll.
- Keyboard operable; visible `:focus-visible` indicator; logical focus order.
- Text >= 4.5:1 contrast; large text and meaningful UI boundaries >= 3:1.
- Reduced motion removes transforms, parallax, autoplay, scroll timelines, and view transitions.
- Touch targets >= 44px; no hover-only essential actions.
- Semantic HTML first; ARIA only where native elements cannot express the state.

## Components

### Button
- Variants: primary / secondary / ghost / destructive
- States: default / hover / focus-visible / active / disabled / loading
- Rule: <when to use which variant>

### <Component>
- ...

## Component sources

| Need | Catalog id / package | Version | License | Why this one | Review date |
| --- | --- | --- | --- | --- | --- |
| <need> | <id from `assets/catalog/libraries.jsonl`> | | | | |

- Query with `scripts/query_catalog.py`; shortlist 3-5, inspect upstream, then choose. See `references/implementation-catalog.md`.
- One component system, one icon set, one motion language. Record exceptions.
- Re-check license, accessibility claims, maintenance, bundle cost, and theming before each major upgrade.

## Patterns

- **Page template**: <sections and their rhythm>
- **Forms**: <layout, validation timing, error style>
- **Empty states**: <template and tone>
- **Loading**: <skeleton rules>
- **Success / error / offline**: <feedback and recovery language>

## Do / Don't

| Do | Don't |
| --- | --- |
| | |
| | |
