# Color

Color is the fastest way to make a design feel generic - or unmistakable. Decide it with intent.

## Build in OKLCH

OKLCH (`oklch(L C H)`) is perceptually even: the same lightness number is roughly the same perceived lightness across hues. Use it for scales.

```css
:root {
  --hue: 250;
  --bg:         oklch(0.98 0.008 var(--hue));
  --surface:    oklch(0.955 0.012 var(--hue));
  --border:     oklch(0.90 0.015 var(--hue));
  --text-muted: oklch(0.55 0.02 var(--hue));
  --text:       oklch(0.22 0.025 var(--hue));
  --accent:     oklch(0.52 0.18 var(--hue));
  --accent-ink: oklch(0.98 0.005 var(--hue)); /* text on accent */
}
```

- Pick a hue anchor from the subject's world, then tint your neutrals with it (0.01-0.02 chroma near-grey feels designed; pure grey feels default).
- For hover/active derivatives, shift lightness ±0.05-0.08 in OKLCH rather than hand-picking new hexes.
- `color-mix(in oklch, var(--accent) 20%, var(--bg))` for tints that stay in family.
- Keep the accent dark enough for its label color. At the example hue, `--accent-ink` on `--accent` is about 5.2:1; a lighter `L 0.58` accent drops below 4.5:1 with near-white text.
- Very saturated OKLCH values can fall outside sRGB. Let the browser gamut-map them, then re-check contrast; do not assume the declared `L` survives unchanged.

## A complete worked palette

A neutral ramp (10 steps) + one accent ramp (5 steps) + explicit text-on-accent and dark-accent roles:

```css
:root {
  --h: 70;  /* neutral hue */
  --a: 30;  /* accent hue */

  /* neutrals - warm paper family */
  --n-0: oklch(0.985 0.004 var(--h));  /* page */
  --n-1: oklch(0.96 0.006 var(--h));   /* raised surface */
  --n-2: oklch(0.92 0.008 var(--h));   /* sunken / track */
  --n-3: oklch(0.86 0.010 var(--h));   /* hairline */
  --n-4: oklch(0.76 0.012 var(--h));   /* disabled text */
  --n-5: oklch(0.54 0.014 var(--h));   /* placeholder - 4.8:1 on page */
  --n-6: oklch(0.50 0.016 var(--h));   /* muted text */
  --n-7: oklch(0.36 0.018 var(--h));   /* secondary text */
  --n-8: oklch(0.20 0.020 var(--h));   /* primary text */
  --n-9: oklch(0.17 0.012 var(--h));   /* dark-mode page */

  /* accent - one hue, five jobs */
  --a-1: oklch(0.94 0.03 var(--a));    /* tint background */
  --a-2: oklch(0.84 0.08 var(--a));    /* hover tint */
  --a-3: oklch(0.52 0.16 var(--a));    /* primary action */
  --a-4: oklch(0.46 0.16 var(--a));    /* hover / pressed */
  --a-5: oklch(0.36 0.10 var(--a));    /* accent text on light */

  --on-accent: oklch(0.98 0.005 var(--a)); /* label on a-3 / a-4 */
  --a-dark:    oklch(0.72 0.14 var(--a));  /* dark-mode accent */
}
```

Usage roles: page = `--n-0`, cards = `--n-1`, borders = `--n-3`, body = `--n-8`, muted = `--n-6`, placeholder = `--n-5`, primary action = `--a-3`, label on that action = `--on-accent`, accent text = `--a-5`, dark page = `--n-9`.

## Palette architecture

A working palette has four jobs:

1. **Neutrals** (6-10 steps) - background, surface, borders, muted text, text. Most of the UI is here.
2. **One accent** - the brand/action color. It gets 1-2 jobs: primary action + one emphasis. Not borders, icons, text, charts and buttons at once.
3. **Semantic colors** - success, warning, danger. Only if the product has those states; derive them in the same lightness band as the accent so they don't scream.
4. **Optional secondary** - only if the concept needs a counterpoint (two product pillars). If in doubt, skip it.

Discipline: 60-30-10 (neutral / secondary surface / accent). The accent should feel scarce.

## Semantic colors, derived honestly

Keep hue meaningful and lightness consistent (around `L 0.55-0.62` for fills, `L 0.40-0.45` for text):

```css
:root {
  --success: oklch(0.60 0.14 150);
  --warning: oklch(0.75 0.14 85);
  --danger:  oklch(0.58 0.18 25);
  --info:    oklch(0.60 0.12 240);
}
```

For normal text use a darkened variant (`L 0.42`); reserve the vivid version for icons, fills, or WCAG "large text" (24px regular / 18.66px bold and above) at 3:1. A 12px bold label is **not** large text.

## Name your colors

Give the palette names as part of the design plan ("ink", "paper", "signal orange", "moss"). Naming forces identity; "gray-100" is a default.

## Contrast (non-negotiable)

- Body text >= 4.5:1 against its background. Aim for 7:1 where possible.
- Large text (>= 24px, or >= 18.66px bold) and meaningful UI boundaries >= 3:1.
- Check every state: hover, focus, disabled, placeholder, error, text on accent, text on images, dark mode.
- Focus indicators need 3:1 against the adjacent background.
- Disabled controls may relax contrast but must still be recognizable as disabled (not just faint).
- OKLCH `L` is **not** WCAG relative luminance. Convert the rendered color to linear sRGB by linearizing the sRGB channels, compute `Y = 0.2126R + 0.7152G + 0.0722B`, then use `(Ylighter + 0.05) / (Ydarker + 0.05)`. Always order by lighter and darker; a raw `(L1 + 0.05) / (L2 + 0.05)` can produce a ratio below 1.

## Dark mode

Dark mode is not inversion. Re-derive it:

- Avoid pure `#000`; use a tinted near-black (e.g. `oklch(0.17 0.01 hue)`).
- Elevation goes *lighter*, not darker: surface > background.
- Desaturate bright accents slightly; reduce large saturated areas.
- Borders become subtle light hairlines; shadows barely read - use lightness instead.
- Re-check all contrast pairs; they change.
- If the product only needs one mode, do one mode exceptionally well.

Mapping table:

| Role | Light | Dark |
| --- | --- | --- |
| page | `n-0` (0.985) | `n-9` (0.17) |
| surface | `n-1` (0.96) | 0.21 |
| border | `n-3` (0.86) | 0.31 |
| text | `n-8` (0.20) | `n-1` (0.93) |
| muted | `n-6` (0.50) | 0.66 |
| accent | `a-3` (0.52) | `--a-dark` (0.72) |

```css
[data-theme="dark"] {
  --bg: var(--n-9);
  --surface: oklch(0.21 0.014 var(--h));
  --border: oklch(0.31 0.012 var(--h));
  --text: oklch(0.93 0.006 var(--h));
  --text-muted: oklch(0.66 0.012 var(--h));
  --accent: var(--a-dark);
  color-scheme: dark;
}
```

`--a-dark` is its own token. Do not relabel the light-mode `--a-2` tint as a dark accent just because both are lighter than the primary action.

## Gradients and texture

- Gradients are legitimate when they mean something: depth (a light source), data (a scale), brand (a real identity).
- Decorative mesh blobs and purple washes are the default tell. If the concept needs atmosphere, consider noise/grain, halftone, duotone imagery, or a flat field instead.
- Grain: a subtle SVG noise overlay at low opacity can rescue flat color from feeling sterile - seasoning, not substance.
- Scrims for text on media: a gradient from transparent to a dark tint, never hope contrast survives.

## Data color and charts

- Qualitative series: hues with equal lightness, no rainbow, colorblind-safe (deuteranopia simulation).
- Quantitative scales: single-hue sequential in OKLCH; diverging only for real midpoint data.
- Never encode meaning by color alone - pair with labels, patterns, or position.

## Color in components

- Focus ring: accent-derived but must contrast with the surface it sits on; test on both light and dark.
- Error/success text: darken the semantic color for text use; keep vivid versions for icons/fills.
- Disabled: reduce chroma and contrast, keep shape and label readable.
- Images and overlays: scrims for text on media.

## Common mistakes

- Accent everywhere (buttons, links, icons, headings, borders, charts).
- Muted or placeholder text too light to read.
- Inverted dark mode (black bg, same saturated colors).
- Five slightly different greys with no system.
- Palette chosen from a trend list instead of the subject.
- Gradient text on a heading as the whole identity.
- Semantic red reused as decoration.
- Treating OKLCH `L` as WCAG luminance.
