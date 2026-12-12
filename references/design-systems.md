# Design Systems

A system is warranted when the design must survive multiple pages, states, or contributors. For a one-off page, skip the ceremony - but keep the discipline.

## Token layers

```
primitive (raw values)      ->  semantic (roles)         ->  component
--stone-100: oklch(...)         --bg: var(--stone-100)       --card-bg: var(--surface)
--stone-900: oklch(...)         --text: var(--stone-900)     --card-pad: var(--space-4)
--space-4: 1rem                --accent: var(--signal-500)
```

- **Primitives** are value-based and private in spirit (do not use them directly in components).
- **Semantic tokens** name roles: `--bg`, `--surface`, `--text`, `--text-muted`, `--border`, `--accent`, `--danger`.
- **Component tokens** only when a component needs a local override point.

Rules:

- Every magic number either becomes a token or is a one-off justified in a comment.
- Scales, not one-offs: space, radius, shadow, type, z-index, duration.
- Name by role, not value: `--danger`, not `--red-500`, at the semantic layer.
- Tokens earn their existence - don't abstract prematurely.

## The core scales

```css
:root {
  /* space - 4pt based */
  --space-1: 0.25rem; --space-2: 0.5rem;  --space-3: 0.75rem;
  --space-4: 1rem;    --space-6: 1.5rem;  --space-8: 2rem;
  --space-12: 3rem;   --space-16: 4rem;   --space-24: 6rem;

  /* radius - one language */
  --radius-sm: 4px;     /* inputs, chips */
  --radius-md: 10px;    /* cards, panels */
  --radius-lg: 16px;    /* modals, media */
  --radius-pill: 999px; /* tags, avatars only */

  /* z-index - named layers only */
  --z-base: 0; --z-sticky: 100; --z-overlay: 200; --z-modal: 300; --z-toast: 400;

  /* motion */
  --dur-fast: 120ms; --dur-base: 220ms; --dur-slow: 380ms;
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
}
```

## Naming conventions

- `--{category}-{role}-{variant}`: `--color-text-muted`, `--space-4`, `--radius-md`.
- Categories: color, space, radius, shadow, font, text (size), z, dur, ease.
- Keep names short enough to type and long enough to be unambiguous.
- Never encode the value in the semantic name (`--blue-button` dies when the button turns green).

## Theming

- Themes swap only the semantic layer; components never know the theme exists.

```css
:root { --bg: var(--n-0); --text: var(--n-8); }
[data-theme="dark"] { --bg: var(--n-9); --text: var(--n-1); color-scheme: dark; }
```

- Add a `color-scheme` declaration so native controls follow.
- High-contrast or brand themes are just another block of overrides.

## Consistency laws

- One radius hierarchy. One shadow language. One accent story. One spacing scale.
- One primary button style. One card style per content type.
- Icons from one set, one stroke width, one size scale.
- Same component, same behavior everywhere (a dropdown that closes on select in one place must do it everywhere).

## CSS architecture

- **Custom properties** for all tokens; themes swap the semantic layer only.
- **Cascade layers** to control order without specificity wars:

```css
@layer reset, base, components, utilities;
```

- `:where()` for zero-specificity resets; keep component selectors low and flat.
- One component = one clearly scoped block (BEM-ish, CSS Modules, or utility classes - pick one philosophy per project, don't mix).
- Avoid `!important` except in utilities or forced accessibility overrides.

## Component API design

- Variants expressed as data (`variant="primary"`), not boolean soup (`isPrimary isBig isDanger`).
- Composition (children, slots) over configuration props.
- States are part of the API: every component documents its state matrix.
- Keep the DOM semantic: a button component renders a `<button>`.

## Versioning & evolution

- A token/component change is a design decision - document it.
- Deprecate, don't delete silently: mark old tokens, migrate, remove later.
- Screenshot-diff regressions when the system is big enough to warrant it.

## Documenting a system

Produce a `DESIGN.md` (see `templates/DESIGN.md`, the filled `templates/DESIGN.example.md`, and its implementation in `examples/platen/index.html`) covering:

1. Principles (3-5 sentences, specific to this product)
2. Voice & copy
3. Palette (named) + type scale + spacing + radii + shadows + motion
4. Components (each with its states and a one-line usage rule)
5. Patterns (page templates, form patterns, empty states)
6. Do / Don't examples

Keep it living: every time you override a token, either the token is wrong or you are.

## When a system is NOT warranted

- A single landing page, a one-off campaign, a microsite.
- A prototype exploring a direction.

In those cases: keep tokens in one `:root` block, name colors, and move on.
