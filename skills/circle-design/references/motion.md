# Motion

Motion is a design decision with three legitimate jobs:

1. **Functional** - show what changed (opening, expanding, navigating, saving).
2. **Hierarchy** - direct attention (one reveal, one focus shift).
3. **Expression** - brand personality (rare; one moment is enough).

Anything that does none of these is noise.

## Timing

| Context | Duration |
| --- | --- |
| Micro-feedback (press, toggle) | 100-150ms |
| UI enter (tooltip, dropdown) | 150-250ms |
| UI exit | faster than enter (~70-80%) |
| Panel / drawer / modal | 250-400ms |
| Page-load orchestration | 400-800ms total |
| Ambient / decorative loops | avoid, or 8s+ and barely there |

Stagger between sequenced items: 40-80ms. A long stagger (200ms+) feels sluggish.

## Easing

- Enter: `ease-out` (fast start, gentle settle) - `cubic-bezier(0.16, 1, 0.3, 1)` is a good "expo out".
- Exit: `ease-in` - leave quickly.
- Move (traveling across the screen): `ease-in-out`.
- Playful/springy contexts only: springs or overshoot (`cubic-bezier(0.34, 1.56, 0.64, 1)`). Never bounce on serious products, forms, or financial data.
- Linear only for progress bars, spinners, and marquees.

```css
:root {
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in: cubic-bezier(0.7, 0, 0.84, 0);
  --ease-move: cubic-bezier(0.45, 0, 0.55, 1);
  --dur-fast: 120ms;
  --dur-base: 220ms;
  --dur-slow: 380ms;
}
```

## Recipes worth owning

**One orchestrated page load** - hero line in, then subline, then the artifact; then stillness. Do not repeat the same reveal on every section.

```css
@media (prefers-reduced-motion: no-preference) {
  .hero h1     { animation: rise 700ms var(--ease-out) both; }
  .hero__lead  { animation: rise 700ms 80ms var(--ease-out) both; }
  .hero__art   { animation: fade 900ms 160ms var(--ease-out) both; }
}
@keyframes rise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@keyframes fade { from { opacity: 0; } to { opacity: 1; } }
```

**Action feedback** - press scale 0.97 and back; success morphs (checkmark draw, color settle).

```css
.btn { transition: transform var(--dur-fast) var(--ease-out), background var(--dur-fast); }
.btn:active { transform: scale(0.97); }
```

**Accordion / disclosure** - animate `grid-template-rows` (no height measuring):

```css
details .body { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--dur-base) var(--ease-out); }
details[open] .body { grid-template-rows: 1fr; }
details .body > div { overflow: hidden; }
```

**Modal / drawer** - backdrop fades, panel moves; exit faster than enter.

```css
.dialog { transition: opacity var(--dur-base) var(--ease-out), transform var(--dur-base) var(--ease-out); }
.dialog[closing] { transition-duration: 160ms; transition-timing-function: var(--ease-in); }
```

**Shared-element navigation** - View Transitions API for list -> detail:

```css
::view-transition-old(root), ::view-transition-new(root) { animation-duration: 250ms; }
.thumb { view-transition-name: item; }
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; }
}
```

```js
document.startViewTransition?.(() => renderDetail());
```

**Scroll-linked** - `animation-timeline: scroll()` for progress or subtle drift, always with a fallback:

```css
@supports (animation-timeline: scroll()) {
  .progress { animation: grow linear; animation-timeline: scroll(root); }
  @keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
}
```

**Number changes** - a quick crossfade or count only when the number is the point; otherwise just update it.

**Skeletons** - slow shimmer (< 1.2s, low contrast) or static blocks; not frantic.

**Toasts** - slide/fade in, auto-dismiss, exit faster.

## Restraint

- One orchestrated moment > ten scattered effects.
- Hover micro-interactions change one or two properties subtly (color, underline, slight translate) - not lift + scale + shadow + rotate.
- No infinite attention loops (pulsing dots, wiggling icons) unless something genuinely needs attention.
- Marquees only when motion is the content (a ticker, a logo wall where repetition is expected) - and pause on hover.

## Accessibility & performance

- Respect `prefers-reduced-motion`: remove transforms/parallax/autoplay, keep opacity or instant states.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

- Animate `transform` and `opacity` (compositor-friendly). Avoid animating `width`, `height`, `top/left`, `box-shadow` where possible; use `grid-template-rows` for accordions or measured heights.
- `will-change` sparingly, removed after use.
- No flashing (never more than 3 flashes/second).
- Motion should never block interaction - content usable while animating.
- Test interruption: hover out mid-animation, rapid toggles - animations must reverse cleanly.

## Anti-tells

- Fade-up on every section while scrolling.
- Hover-lift on every card.
- Auto-typing headlines and cursor followers.
- Particle fields behind hero text.
- Animations longer than ~400ms for UI transitions.
- Bounce easing on a professional product.
