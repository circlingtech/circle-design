# Anti-Slop: The Tell Catalog

AI-generated design clusters around recognizable defaults. None of these are forbidden - each is legitimate for some brief. They are **tells** when they appear regardless of subject, because then they are defaults, not decisions.

Use this as a radar, not a ban list. For each hit ask: *would I make this choice for THIS brief, or is it just what comes out?*

## The meta tests

- **Swap test**: replace the logo and product name. If the page still makes sense for any competitor, the design is not for this product.
- **Similar-prompt test**: imagine the most generic answer to a similar prompt. Any overlap is a default. Keep overlaps only where the brief demands them.
- **Origin test**: for every visible choice (this palette, this radius, this eyebrow label) ask "why this?" If the answer is "it looked good", dig once more.
- **One-sentence test**: if you cannot justify an element in one sentence, it is slop.

## The pre-flight count (mechanical, before shipping)

Count these; a failed count is a fix, not a debate:

| Count | Target |
| --- | --- |
| Distinct accent hues | 1 |
| Distinct corner radii | from one stated scale |
| Emoji in UI chrome | 0 |
| Gradients without a reason | 0 |
| Font families | 1-2 |
| Labels for one intent | 1 phrasing |
| Competing primary buttons per view | 1 |

## Palette tells

| Tell | Why it reads generated | Fix |
| --- | --- | --- |
| Warm cream background (#F4F1EA-ish) + high-contrast serif + terracotta/clay accent | The 2024-25 "tasteful AI" uniform; often literally Anthropic's own accent | Pick a hue story from the subject's world; if editorial warmth is right, find a different warmth |
| Near-black background + one acid green/vermilion accent | "Dark mode startup" default | Derive the dark palette from the subject; desaturate, add a tinted hue |
| Purple-to-indigo gradient wash on white | Tailwind indigo + shadcn defaults | Choose an accent with a reason; gradients only when meaningful |
| Pastel gradient blobs / mesh backgrounds as decoration | Zero information, maximal trend | Flat deliberate color, texture with intent, or nothing |
| Glassmorphism on everything | 2026's loudest trend, usually unearned | Use translucency only where stacking/layering is the point |
| Same accent for text, buttons, borders, icons, charts | Accent as wallpaper | Reserve the accent; give it 1-2 jobs (action, emphasis) |
| Grey-on-grey low-contrast "muted" text | Subtlety as an excuse | Muted means quieter, not illegible - keep >= 4.5:1 |
| Dark mode pure `#000` + neon glow | Default inversion | Re-derive surfaces with tinted near-blacks, elevation by lightness |
| Rainbow data colors, no lightness discipline | Chart defaults | Give each series a real job; equal lightness; colorblind check |

## Typography tells

- Inter / Poppins / Montserrat / Space Grotesk as the default family. Fine fonts, but they signal "no choice". Pick from the subject first.
- A headline where exactly one word is italicized/bolded/colored. The single most common generated-headline move.
- ALL-CAPS tracked-out eyebrow labels above every heading ("OUR PROCESS", "FEATURES").
- Meta strings joined with middle dots: "Design · Motion · Code".
- Labels shaped as "WORD - fragment" with a spaced em dash.
- Gradient text on headings.
- Display serif + monospace body as a "tasteful" pairing with no relation to the content.
- Huge hero type with tiny subtext and no hierarchy between them.
- Three or more families, or two nearly identical sans-serifs.

Fix: one or two families chosen for the subject; personality through weight, width, optical size and spacing; hierarchy from size and space, not labels.

## Layout tells

- The landing-page kit in exact order: centered hero + two buttons + logo cloud + three feature cards + testimonial + CTA. It is a skeleton, not a design.
- Identical rounded cards in a 3-column grid, same radius and soft shadow at every hierarchy level.
- Bento grids applied to content that is not bento-shaped.
- Everything centered. (Centered is a choice; use it where symmetry is the point.)
- Hairline-rule broadsheet with dense columns and zero radius - the other canned "tasteful" look.
- Content stretched full-bleed with no max-width or margin rhythm.
- Sticky header + sticky sidebar + sticky CTA - everything competing.
- Section padding identical from top to bottom (no rhythm) or random (no system).

Fix: start from reading order and content shape; vary section rhythm deliberately; one focal point per viewport; build a spacing scale and use it.

## Chrome tells

- `→` appended to every link and button.
- Emoji as icons (rocket for speed, lock for security, sparkles for magic).
- Badge pills sprinkled above headings ("New", "Beta", "AI").
- Numbered markers 01 / 02 / 03 on content that is not a sequence.
- An icon in a rounded-square tile above every card title.
- Fake browser chrome, fake terminal windows, fake dashboards as decoration.
- Star ratings and "Verified Customer" badges on invented testimonials.

Fix: each chrome element must encode real information; if it does not, delete it.

## Imagery tells

- Generic AI-rendered 3D blobs, glassy abstract shapes, or "person using laptop" stock.
- Illustrations that do not share a line weight, palette or metaphor with each other.
- Hero images that could belong to any product in any industry.
- Over-processed photography (mega HDR, tilt-shift, generic gradient overlays).
- Mixed icon sets (one filled, one outline, different stroke widths).

Fix: use one coherent visual source - a real photograph with a treatment, one illustration system, or no image with strong type.

## Motion tells

- Fade-and-slide-up entrance on every section as you scroll.
- Hover lift + shadow growth on every card.
- Infinite marquee of logos.
- Auto-typing headlines, particle fields, cursor followers.
- Attention loops (pulsing dots, wiggling icons) that never answer an action.
- Animations slower than ~400ms for ordinary UI transitions.
- Bounce easing on a professional product.

Fix: one orchestrated page-load moment; motion that confirms actions or explains transitions; respect reduced motion. See `references/motion.md`.

## Content tells

- "Elevate your workflow", "Seamlessly integrate", "Unleash the power of", "Revolutionize how you..."
- Feature names like "Lightning Fast", "Secure by Default", "AI-Powered" with no specifics.
- Fake testimonials with stock avatars and interchangeable praise.
- Lorem ipsum shipped as content.
- Invented numbers for decoration ("99.9% uptime", "10x faster") with no source.
- Emojis in body text for tone.

Fix: name things by what users understand; specifics beat superlatives; if facts are missing, write plausible domain-specific fiction and label it. See `references/ux-copy.md`.

## Consistency tells

- Three different accent colors competing, none winning.
- Border radius random across components (8px here, 12px there, pill there) with no hierarchy logic.
- Shadows from five different recipes.
- Two grey families (warm in one section, cool in another).
- Mixed icon stroke widths.
- The "hero has everything, the rest is grey" collapse: boldness in the hero only, everything else default.

Fix: one radius language, one shadow language, one accent story, one icon set, one grey family. Spend boldness once, then be quiet.

## Spacing tells

- Every gap is 24px (or every gap is `gap: 1rem`).
- No relationship between spacing and importance.
- Cramped mobile margins because padding was designed at desktop.
- Optical misalignment (heading looks closer than the paragraph really is).

Fix: a 4/8-based scale, proximity = meaning, rhythm that varies by section, and optical nudges where math lies.

## When a tell is legitimate

Use the tell deliberately when:

- The brief explicitly asks for that style.
- The subject's own vernacular demands it (a fintech dashboard may genuinely need dense cards; a zine may genuinely need all-caps).
- It is the expression of your signature idea, and you can say why in one sentence.

If you cannot say why in one sentence, it is slop.
