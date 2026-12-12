# Typography

Type carries the personality of the page. Get it right before layout or color.

## Choosing families

Start from the subject, not from a font list:

- **What is the product's voice?** Precise, warm, official, playful, technical, literary, brutal?
- **What does its world look like?** Museum catalog, lab notebook, grain silo, trading floor, kids' toy, court filing.
- Then pick the *category* first (serif / sans / mono / display / script), and only then a family.

Practical sources: Google Fonts, Fontshare, variable fonts from foundries. Prefer variable fonts (weight, width, optical size from one file).

Personality map (starting points, not rules):

| Subject feels | Try |
| --- | --- |
| Editorial, literary, archival | High-contrast serif: Fraunces, Newsreader, Source Serif, Instrument Serif |
| Technical, precise, engineered | Grotesk + mono accents: IBM Plex, Inter Tight, Geist, JetBrains Mono |
| Warm, human, approachable | Humanist sans: Nunito Sans, Work Sans, DM Sans, Bricolage Grotesque |
| Bold, loud, cultural | Display/condensed: Anton, Archivo Black, Unbounded, Clash Display |
| Quiet, luxury, understated | High-contrast serif at large sizes + generous spacing |
| Government, institutional | Plain grotesk with excellent legibility: Public Sans, Source Sans |

## Pairing rules

- One family is usually enough. Two if clearly distinct (serif display + sans body, or sans + mono for data).
- Never three.
- Pair by role, not random taste: contrast comes from *category* differences, not two similar sans-serifs.
- A superfamily (same designer, serif + sans) is a safe sophisticated pairing.
- Prefer adding weight/width/optical-size variation over adding families.

Pairing archetypes:

| Archetype | Example combination | Feels like |
| --- | --- | --- |
| Editor's pair | Instrument Serif + Instrument Sans | magazine, cultured |
| Engineer's pair | Archivo + IBM Plex Mono | workshop, exact |
| Library pair | Fraunces + Public Sans | archival, warm |
| Poster pair | Anton + Space Grotesk | loud, cultural |
| Quiet pair | Newsreader + system-ui | literary, calm |
| Data pair | Inter Tight + JetBrains Mono | dashboards, tools |

## The scale

Build a modular scale with a ratio that matches the density of the product:

- 1.125 (compact UI), 1.2 (dense but readable), 1.25 (default web), 1.333 (display-heavy), 1.5 (poster/loud).

Fluid type:

```css
:root {
  --step-0: clamp(1rem, 0.95rem + 0.25vw, 1.125rem);
  --step-1: clamp(1.2rem, 1.1rem + 0.5vw, 1.4rem);
  --step-5: clamp(2.75rem, 2rem + 3.75vw, 5rem);
}
```

Name steps by role as well as size (`--text-body`, `--text-display`). Three scales ready to steal:

```css
:root {
  /* Compact UI (dashboards) */  --ratio: 1.125;
  /* Editorial (docs, blogs) */  --ratio: 1.25;
  /* Marketing display */       --ratio: 1.333;
  --step-display: clamp(3rem, 10vw, 7rem);
}
```

## Variable fonts

Modern families expose axes - use them instead of loading five static weights:

```css
h1 {
  font-weight: 640;              /* high-level property, when supported */
  font-optical-sizing: auto;    /* let opsz follow the rendered size */
}
/* Low-level axes: wght, wdth, opsz, slnt, ital, GRAD, SOFT, WONK.
   font-variation-settings is a low-level override and can disable the
   high-level properties above - use it only for an axis with no high-level API. */
```

- `opsz` (optical size) is free quality: let it auto-match with `font-optical-sizing: auto`.
- `wdth` can replace a second family for condensed labels.
- Don't cram all axes at once - pick the one that does the job.

## Setting type well

- **Line-height by size**: body 1.5-1.7; small UI 1.3-1.45; display 0.95-1.1 (tighter as size grows).
- **Measure**: 45-75 characters for body. Serif body can run slightly longer (~80) with more line-height.
- **Letter-spacing**: large display sizes need negative tracking (-0.02em to -0.04em); small caps and tiny labels need positive tracking. Body at default.
- **Hierarchy tools** in order of strength: size, weight, space, color, case. Use two or three decisively, not all five timidly.
- Headings: `text-wrap: balance`. Body: `text-wrap: pretty` (avoids orphans).
- Data and numbers: `font-variant-numeric: tabular-nums` for aligned columns, counters, timers.
- Use real typographic characters: curly quotes, en/em dashes, proper ellipsis, non-breaking spaces before units.

## Micro-typography checklist

- No widows/orphans in short blocks (pretty wrapping helps).
- Hyphenation off for headings, on for justified/columns if needed.
- Links underlined or otherwise distinguishable without color alone.
- Underline offset and thickness adjusted (`text-underline-offset`, `text-decoration-thickness`).
- Long words/URLs: `overflow-wrap: anywhere` where appropriate.
- Optical alignment: hanging quotes/punctuation for pull quotes.
- Small caps for abbreviations/acronyms in editorial contexts (`font-variant-caps: small-caps`, not fake all-caps).
- Ligatures: leave standard ones on; kill discretionary ligatures in UI labels.

## Setting a headline (recipe)

```css
h1 {
  font-family: var(--font-display);
  font-size: clamp(2.6rem, 1.6rem + 4.2vw, 5rem);
  font-weight: 800;
  line-height: 0.98;          /* tighter as it grows */
  letter-spacing: -0.03em;
  text-wrap: balance;
  max-width: 20ch;            /* deliberate ragged edge */
}
```

Then check: does it look like a headline or a font at 80px? (Hint: if you only changed `font-size`, it is the latter.)

## Loading and performance

- Subset to the languages used; prefer `woff2`.
- Preload only the 1-2 critical faces (`<link rel="preload" as="font">`).
- `font-display: swap` (or `optional` for display faces) so text is never invisible.
- Tune the fallback stack with `size-adjust` / `ascent-override` to reduce layout shift:

```css
@font-face {
  font-family: "Body Fallback";
  src: local("Arial");
  size-adjust: 105%;
  ascent-override: 90%;
}
```

- Self-host when possible; a third-party font host is a privacy and latency decision.
- Use `unicode-range` so non-Latin subsets load only when needed.

## Multilingual notes

- Leave room for +30% string growth (German) and very short strings (Japanese).
- Use logical properties (`margin-inline` etc.) so RTL mirrors correctly.
- Don't rely on case transforms in languages without case; don't fake italics for scripts that use other emphasis.

## Anti-tells specific to type

- One italic word in a headline as the only "design".
- ALL-CAPS labels above every section.
- Display serif chosen because it is trendy, with content unrelated to its mood.
- Monospace used for "techy vibes" in body copy (mono is for data, code, small labels).
- Huge type with no adjustment to line-height or tracking.
- A typeface with no relationship to the subject's vernacular.
