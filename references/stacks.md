# Stacks & Implementation

Design survives implementation only if the code is as deliberate as the layout.

## Modern CSS (any stack)

```css
/* nesting, :has, container queries, oklch, clamp - baseline in 2026.
   @custom-media is NOT baseline; use a build step or plain @media. */
.card-wrap { container: card / inline-size; }
.card { padding: var(--space-4); }
.card:has(img) { padding: 0; }
.card img { aspect-ratio: 16 / 9; object-fit: cover; width: 100%; }

@container card (min-width: 30rem) {
  .card__body { display: grid; grid-template-columns: 1fr 2fr; }
}

h1 { font-size: clamp(2rem, 1rem + 4vw, 4.5rem); text-wrap: balance; }
```

Key habits:

- `min-width: 0` on flex/grid children that overflow.
- `overflow: clip` for decorative overflow without scroll traps.
- Logical properties (`margin-inline`, `padding-block`) for future RTL.
- `@layer` for order; `:where()` for zero-specificity resets.
- `aspect-ratio` for media; `object-fit` for images.
- Prefer `gap` over margins between repeated items.
- `color-mix()` and `oklch()` for derived colors instead of hand-picked hexes.
- `scroll-margin-top` on anchors under sticky headers.

## Vanilla HTML/CSS/JS

- One HTML file per page, one CSS file with tokens at top, one small JS file.
- Semantic landmarks; no div soup.
- Progressive enhancement: content works without JS; JS adds.
- Inline SVG icons as a `<symbol>` sprite.
- Event delegation over listener sprawl; `data-*` attributes as hooks, never styling.

## React

- Components per concern: `Button`, `Field`, `Card`, `Section` - not `HomePageMonolith`.
- Props for variants (`variant="primary" | "ghost"`), not boolean soup.
- `cn()`-style class merging if utilities are used; a `variants` map keeps them honest.
- State for UI states (loading/error/empty) explicit - render all four paths.
- Keys stable; reserve space for async content to avoid layout shift.
- Prefer composition (children, slots) over configuration props.
- Keep effects for synchronization only - derive what can be derived.

## Tailwind

- Extend the theme with the project's tokens; avoid arbitrary values (`p-[13px]`) except a justified one-off.
- Consistent scale usage is the whole point - if every value is arbitrary, you are writing CSS with extra steps.
- Extract repeated patterns into components, not `@apply` soup.
- Design tokens in `@theme` (v4) / config (v3); dark mode via the semantic layer.
- Watch class order and specificity with custom component CSS - use layers if supported.

## Vue / Svelte / others

- Same principles: scoped styles per component, tokens global, states explicit.
- Svelte transitions are convenient - still respect reduced motion.
- Astro: islands for interactivity, plain HTML/CSS for the rest; excellent for content-heavy pages.

## Next.js / app frameworks

- Font loading via the framework's font pipeline (self-hosted, subset, swap).
- `next/image` (or equivalent) with explicit width/height to prevent CLS.
- Route transitions: focus management, View Transitions where available.
- Client vs server boundary: keep static content static.
- Metadata: title, description, OG image - a designed page has a designed share card.

## Assets

- Icons: one set (Lucide, Phosphor, custom), one stroke width, sized on a scale (16/20/24).
- Images: AVIF/WebP with fallbacks, `srcset` + `sizes`, `width`/`height` always, `loading="lazy"` below the fold, `fetchpriority="high"` for the hero.
- Illustration/patterns: SVG, inline when interactive, `currentColor` for theming.
- Emoji: only if the brand voice allows it, never as the only icon.

## Performance is design

- LCP element (usually hero type or image) must load fast: preload it, don't lazy-load it.
- Avoid layout shift: reserve media space, tune font fallbacks.
- Budget: keep JS off the critical path; animations on the compositor.
- A beautiful page that janks on scroll is not beautiful.
- Measure before optimizing: Lighthouse is a floor, real-device throttling is the truth.

## Responsive implementation

- Breakpoints as named queries in one place. `@custom-media` is not Baseline in browsers as of 2026; MDN marks it limited/experimental. Use plain `@media` or lower it at build time with PostCSS Custom Media or Lightning CSS. See <https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@custom-media>.

```css
/* Prefer plain @media unless a build step lowers @custom-media. */
@media (min-width: 48rem) { /* --md */ }
@media (min-width: 80rem) { /* --lg */ }

/* If PostCSS Custom Media or Lightning CSS is in the pipeline:
@custom-media --md (min-width: 48rem);
@custom-media --lg (min-width: 80rem);
*/
```

- Fluid first (`clamp`), breakpoints second, container queries for components.
- Test 320/360/768/1024/1440/1920 and 200% zoom.

## Before you call it done

- [ ] Console clean (no errors/warnings you caused)
- [ ] No broken images or font 404s
- [ ] Tested at 320px, 360px, and one wide screen
- [ ] Keyboard walk done
- [ ] Reduced motion checked
- [ ] All states rendered at least once (loading/error/empty)
- [ ] No horizontal scroll at any width
- [ ] Text not clipped with 200% zoom
