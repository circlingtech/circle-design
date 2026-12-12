# Layout & Composition

Layout is the argument the page makes about what matters. Start from content, not from a grid.

## Start from reading order

1. What is the one thing a visitor must understand first?
2. What do they need second?
3. What is the action?
4. What can be scanned, and what must be read?

Then assign space in proportion to importance. A page with equal spacing everywhere has no opinion.

## Composition concepts

- **Whitespace is a material.** Generous margins around one dense element make it feel expensive. Uniform padding makes everything feel like a card.
- **Scale contrast.** Big should be *much* bigger than small (2-4x, not 1.3x) for a confident hierarchy.
- **Asymmetry with tension.** Off-center compositions feel authored; symmetrical ones feel ceremonial. Choose deliberately.
- **One focal point per viewport.** If two elements compete, one is decoration - demote or delete it.
- **Alignment discipline.** Pick one alignment axis per section (left edge, optical center, grid column) and commit. Mixed alignments read as accidents.
- **Rhythm.** Sections should vary: dense/short, then open/tall. Monotone sections are the mark of a template.
- **Gestalt grouping.** Proximity, similarity, enclosure, continuity - group related things with space before borders.

## Grids

- Simple beats clever: one column, two columns, or a 12-column grid are usually enough.
- Use a grid when content is genuinely multi-column or needs consistent alignment across sections; skip it when a single measure + max-width will do.
- CSS Grid with named areas for page-level structure; `subgrid` when nested elements must align to the parent's tracks.
- Asymmetrical grids (7/5, 8/4) are more distinctive than 6/6.
- Break the grid deliberately, once, where it means something.

## Spacing system

- One scale, e.g. 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96 / 128.
- Proximity groups meaning: related things close, unrelated things far. If everything has the same gap, nothing is grouped.
- Section padding is a rhythm decision: decide the *feel* (airy vs dense) and encode it in two or three tokens.
- Vertical rhythm: headings, body, lists and media should stack from the same steps.
- Optical spacing: a heading with a large cap-height looks closer than it is - nudge with margins, don't trust math alone.

## Page archetypes (beyond the kit)

Instead of hero + 3 cards + testimonial + CTA, consider what the content actually wants:

- **Editorial** - one dominant story, marginalia, pull quotes, long-form measure, drop caps if the world allows.
- **App shell** - persistent nav + workspace + contextual panel; density is a feature; the shell is the frame.
- **Dashboard** - a grid of instruments where number legibility is the design; one accent reserved for the primary metric.
- **Catalog** - filter rail + fluid grid where the items are the chrome; empty and loading states designed per grid.
- **Single-purpose tool** - the tool IS the page: an input and an output, no marketing.
- **Document** - table of contents, sections, footnotes, print consideration.
- **Storefront / menu** - imagery-led, price and option hierarchy, one primary action per item.
- **Window / storefront sign** - the address, hours and offer as the hero; paperwork language (tags, stamps) for chrome.

Pick one and push it - a hybrid of everything is the template.

## Hero variants

The centered hero with two buttons is one option among many:

- Split: statement left, artifact/demo/product right.
- Full-bleed media with type woven into the image (mind contrast).
- Oversized type as the whole hero, content starting immediately below.
- A live interactive demo - the product explains itself.
- Editorial masthead: rules, date, issue, title - if it suits the subject.
- A single number or datum, typographically huge, with a small legend.
- A sign/placard: centered symmetry is legitimate when the metaphor is a storefront.

## Section rhythm

Alternate between:

- **Tight/technical** (lists, tables, specs) and **open/emotional** (quotes, images, statements).
- **Full-bleed** and **contained**.
- **Dense** and **quiet**.

A page with three consecutive identical two-column sections is a page with one section.

## Responsive layout

- Mobile-first: design the narrow column first, then *add* structure as space allows.
- Breakpoints follow content (when the layout breaks), not device names.
- Fluid type and space with `clamp()` before adding breakpoints.
- Container queries for components that live in multiple widths.
- Touch targets >= 44px; don't put critical actions in hover-only states.
- Test at 320px, 360px, ~768px, ~1280px, and one absurd width (1920+), plus 200% zoom: max-widths and centering keep the page sane.
- Long content: guard against overflow (`min-width: 0` on flex/grid children is the classic fix), test long words, URLs, and translations.

## Common layout failures

- Everything centered with the same gap.
- Three equal cards as the whole page.
- No max-width: 1600px of 12px text.
- Cramped mobile margins because paddings were designed at desktop.
- Sticky everything.
- Section padding that changes randomly - or never changes at all.
- A hero so tall nothing else is visible - decide whether that is intentional.
- Grid children overflowing because `min-width: auto` was never reset.

## ASCII wireframing

Use it to think and compare before coding:

```
+--------------------------------------------------+
|  WORDMARK                 nav   nav   [ action ] |
+--------------------------------------------------+
|                                                  |
|  Big statement line,                  [artifact]  |
|  second line quieter.                 [ or demo ] |
|                                                  |
|  +--------------------------------------------+  |
|  |  content starts immediately, no gap filler |  |
|  +--------------------------------------------+  |
+--------------------------------------------------+
```

Sketch two or three variants, pick one, then build.
