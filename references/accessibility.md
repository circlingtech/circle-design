# Accessibility

Accessibility is design material, not a final audit. It shapes structure, color, motion and copy from the first decision.

## Semantic HTML first

- Use the right element: `button` for actions, `a` for navigation, `nav/main/header/footer/aside` for landmarks, `ul/ol` for lists, `table` for tabular data, `label` for labels.
- Headings in order (h1 -> h2 -> h3), one h1 per page, no skipping levels for style.
- If it needs `role="button"` + keyboard handlers + ARIA, you probably needed a `<button>`.
- ARIA only where native elements cannot express the thing - then exactly per the ARIA Authoring Practices.

## Keyboard

- Everything operable by mouse is operable by keyboard, in a logical tab order.
- Visible focus indicator always - `:focus-visible` with a ring that contrasts against the adjacent background (3:1). Never `outline: none` without a replacement.
- Skip link to main content on repeated-nav pages.
- Escape closes overlays; focus returns to the trigger; focus is trapped in modals.
- Composite widgets (tabs, menus, combobox) follow APG keyboard patterns (arrows, Home/End).
- Route changes move focus to the new heading / main region.

## Contrast

- Text: >= 4.5:1 (aim 7:1). Large text: >= 3:1.
- UI components and meaningful graphics: >= 3:1 against adjacent colors.
- Focus ring: >= 3:1 against both the component and the background.
- Test placeholder, disabled, error, and text-on-accent states too.
- Never rely on color alone: pair with text, icon, position, or pattern.

## Forms

- Every input has a programmatic label (`<label for>` or wrapping label; `aria-label` only when visually hidden is intended).
- Errors associated with `aria-describedby` and flagged `aria-invalid`; error text visible and specific.
- Required indicated in text, not just an asterisk color.
- Group radios/checkboxes in `fieldset` + `legend`.
- Instructions before the field, errors after.

## The ARIA cheatsheet

| Widget | Native? | If custom, minimum |
| --- | --- | --- |
| Button | `<button>` | `role="button"`, Enter + Space, focusable |
| Link | `<a href>` | never fake it - navigation is links |
| Checkbox | `<input type="checkbox">` | `role="checkbox"`, `aria-checked`, Space |
| Toggle | `<button aria-pressed>` | pressed state announced |
| Tabs | none | `tablist`/`tab`/`tabpanel`, roving tabindex, arrows |
| Menu | none | `menu`/`menuitem`, arrows, Escape, focus return |
| Dialog | `<dialog>` | `aria-modal`, labelled, focus trap, Escape |
| Combobox | `<datalist>` (basic) | `combobox`, `aria-expanded`, `aria-controls`, arrows + Enter |
| Accordion | `<details>` | `aria-expanded`, `aria-controls` if custom |
| Tooltip | none | `aria-describedby`, appears on focus too |
| Toast | none | `role="status"` / `aria-live="polite"` |
| Progress | `<progress>` | `role="progressbar"` + values |

Rule of thumb: if the table says "none" or "basic", prefer a proven primitive (native element, Radix, Base UI, React Aria) over hand-rolling.

## Motion & media

- `prefers-reduced-motion` respected (see `references/motion.md`).
- No flashing above 3/second.
- Audio/video: captions, transcripts, no autoplay with sound.
- Images: meaningful ones get specific alt text; decorative ones `alt=""`.

## Dynamic content

- `aria-live="polite"` for status updates (saved, sent, results count); `assertive` only for errors that interrupt.
- Loading states announced; toasts reachable/announced.
- SPA route changes announced via focus management or a live region.

## Touch and motor

- Targets >= 44px with spacing; no drag-only interactions without alternatives.
- Generous timeouts or none; no time limits on forms where avoidable.

## Zoom and reflow

- Works at 200% zoom and 320px width without loss.
- Text resizable without clipping (rem/em, not fixed px everywhere).
- Test forced-colors mode (`@media (forced-colors: active)`): don't hide essential borders/icons.

## Screen reader sanity pass

- Tab through with a screen reader on (or at least the accessibility tree in devtools).
- Check: does it say what it is, its state, and what happens if activated?
- Heading outline makes sense as a table of contents.
- No "click here", no unlabeled buttons (check icon-only buttons).

## Testing checklist

- [ ] Full keyboard walk of every flow
- [ ] Focus visible everywhere; no focus traps outside modals
- [ ] Contrast checked on all states
- [ ] Zoom 200%, width 320px
- [ ] Reduced motion on
- [ ] Screen reader spot-check of the main flow
- [ ] Forms: errors announced and explained
- [ ] Media: alt/captions present
- [ ] Landmarks + heading outline sane
