# Critique

Review your own work as a stranger would. The goal is not to find reasons it is good - it is to find the weakest thing and fix it.

## Fast tests

- **3-second test**: show only the first viewport for three seconds. What is this? What can I do? If either answer is unclear, the hero failed.
- **Squint test**: blur your eyes / view at 25% zoom. Is there a clear hierarchy, or does everything weigh the same?
- **Swap test**: replace the logo with a competitor's. Does the design still fit perfectly? Then it was not designed for this product.
- **Scroll test**: screenshot the whole page. Do sections vary in rhythm, or is it one template repeated?
- **Chanel rule**: remove one accessory. If nothing is lost, it was decoration - remove more.
- **Stranger test**: read the copy aloud. Would someone who knows nothing about the product understand it?
- **Ugly content test**: longest title, zero items, 10,000 items, emoji, RTL text. Does it survive?
- **Keyboard-only test**: unplug the mouse. Can you complete the main task?

## The rubric (score each 1-5, fix anything below 4)

### 1. Subject fit
- Does the visual language come from this subject's world, or from a generic "modern web" shelf?
- Would a domain expert find it credible (vocabulary, density, tone)?

### 2. Distinctiveness
- What is the one memorable thing? Can you name it?
- Where does it match the generic answer to a similar prompt? Is that overlap justified?
- Is the personality in more than just the hero?

### 3. Hierarchy
- One focal point per viewport?
- Does size/weight/space order match importance?
- Is there a clear primary action on every screen that needs one?

### 4. Typography
- Families chosen for the subject? Max two?
- Scale with clear steps; line-heights and measure correct?
- Any leftover anti-tells (single italic word, eyebrows, ALL-CAPS labels)?

### 5. Color & contrast
- Named palette, accent with a job, neutrals tinted with intent?
- All contrast pairs pass - including states and dark mode?
- Color not used as the only carrier of meaning?

### 6. Space & rhythm
- Spacing from a scale; grouping via proximity?
- Section rhythm varies deliberately?
- Mobile margins not an afterthought?

### 7. States & components
- Hover / focus / active / disabled / loading / error / empty / success covered?
- Radius, shadow and accent languages consistent?

### 8. Responsiveness
- 320px, 360px, 768px, 1280px, 1920px sane at 200% zoom? No horizontal scroll, no clipped text?
- Breakpoints content-driven? Touch targets >= 44px?

### 9. Motion
- Does motion explain change or direct attention, or is it decoration?
- Reduced motion honored? Performance (transform/opacity only)?

### 10. Copy
- Specific, active, consistent vocabulary? Errors explain recovery?
- Any filler or marketing voice where an interface voice belongs?

### 11. Accessibility
- Keyboard complete, focus visible, semantics correct, labels and errors associated, media alternatives?

### 12. Craft
- No overflowing elements, misaligned baselines, inconsistent gaps, console errors, broken images, layout shift?
- Fonts loading cleanly? Icons consistent?

## Per-mode emphasis

| Mode | Weight these heavier |
| --- | --- |
| Persuade | Distinctiveness, hierarchy, copy, first viewport |
| Operate | States, consistency, density, accessibility |
| Read | Typography, measure, structure, copy |
| Experience | The work in viewport one, motion restraint, identity |

## Verdicts

Classify the work honestly:

- **Broken** - a stranger cannot use or read it. Fix structure first.
- **Bland** - usable but forgettable: it survives the swap test only because it fits everything equally. Fix distinctiveness: change the signature, the palette, or the typography - one decisively.
- **Brilliant** - usable and unmistakably for this product. Then stop and polish details.

## Output format for a real critique

```
VERDICT: bland | 43/60
STRONGEST: the two-tone ribbon headline + work-order tag (subject fit 5)
WEAKEST:  copy - "Explore services" says nothing (copy 2)
FIX FIRST:
  1. Replace CTA labels with verbs (Explore services -> See what we fix)
  2. Section rhythm: three identical two-column blocks in a row
  3. Focus ring on paper section drops under 3:1
LEAVE:    typography scale, accent discipline
```

Findings first, praise second - and always end with the smallest next step.

## How to iterate

1. Fix broken -> bland -> brilliant, in that order. Never polish a broken layout.
2. Change one thing at a time and re-screenshot.
3. Keep a scratch note of what you changed and why.
4. Stop when the remaining nits are below the cost of another pass - but never stop at the first "looks fine".

## Evidence beats intention

If the environment can screenshot, screenshot. If it can run a browser, check console errors, network failures, and the 360px width. Your mental image of the page is always 10% better than the page.
