# Components & States

A component is not finished when it looks right - it is finished when every state is designed.

## The state matrix

For every interactive element, design at minimum:

| State | Notes |
| --- | --- |
| Default | The resting look |
| Hover | Subtle, 1-2 property change; never the only affordance |
| Focus-visible | Visible ring, 3:1 contrast, consistent across the app |
| Active/pressed | Quick, tactile feedback |
| Disabled | Recognizable, not just faint; explain why when possible |
| Loading | Preserve layout; disable the action in flight |
| Error | Specific message near the field/component |
| Success | Confirm what happened |
| Empty | Invitation with one clear action |
| Read-only | Distinct from disabled |

Non-interactive content also has states: empty lists, zero results, first-run, offline, partial data, long content, very long content, media that fails to load.

## Buttons

- Hierarchy: one primary per view; secondary, ghost, and destructive as needed. Never two primaries.
- Labels are verbs + object: "Save changes", "Create project" - not "Submit" or "OK".
- Destructive actions are visually distinct and confirmed with the consequence named ("Delete 3 files - this cannot be undone").
- Loading keeps the button size stable (spinner replaces label or sits beside it).
- Icon-only buttons need an accessible label and a 44px hit area.

## Forms

- Single column by default; labels above fields (always visible - placeholders are not labels).
- Constraints near the field ("8+ characters"), not only in error messages.
- Validate on blur / on submit, not on every keystroke (except positive feedback like password strength).
- Error text says what happened and how to fix it, programmatically associated (`aria-describedby`, `aria-invalid`).
- Autofill: test it, don't fight it; style `:-webkit-autofill` deliberately.
- Group related fields with fieldsets and legends; mark optional vs required consistently.
- Never disable submit as the only validation strategy - let people submit and see errors.
- Long forms: chunk into steps with a visible progress model, or one scroll with a summary.

## Navigation

- Current location always visible (active state with more than color).
- Mobile: one clear pattern (drawer, tab bar, or collapsible) - not three.
- Links for navigation, buttons for actions - and style them accordingly.
- Breadcrumbs when depth > 2 levels.
- Sticky nav is a choice - weigh the vertical budget, especially on mobile.

## Tabs

- Roles + roving tabindex (`role="tablist"`, arrow keys, Home/End), or native alternative.
- Active tab distinct by more than color; panel announced.
- Tabs for parallel views, not sequential steps (use a stepper for steps).

## Accordions / disclosure

- `<details>/<summary>` when semantics are enough; custom only when you need animation/ARIA control.
- Summary is a clear label + state indicator (chevron rotates, not plays).
- One-open vs many-open is a content decision, not a style one.

## Tooltips

- Hover/focus, never the only home for essential info.
- 150-250ms delay in, fast out; never interactive content inside.
- Accessible: associate the tooltip with `aria-describedby` and show it on focus as well as hover. Do not use `title` as the accessible fallback; it is unreliable on touch, keyboard, and many screen readers.

## Dropdowns / menus

- Trigger with `aria-haspopup` + `aria-expanded`; arrows navigate, Escape closes, focus returns.
- Menu items are actions, not navigation disguised as buttons.
- Use native `<select>` when it is genuinely a select.

## Cards and containers

- Only use a card when the content is genuinely a discrete unit that could be moved, sorted, or tapped.
- Vary containers by content: card for media, row for a list item, table for comparison.
- One border-radius language: e.g. 4-6px inputs, 10-14px cards, pill only for tags/avatars.
- Shadows: one or two recipes max, layered, soft, tinted toward the background hue rather than pure black.

```css
--shadow-card: 0 1px 2px oklch(0.2 0.02 var(--hue) / 0.06),
               0 8px 24px oklch(0.2 0.02 var(--hue) / 0.08);
```

## Modals, drawers, popovers

- Modal for focused decisions; drawer for contextual detail; popover for lightweight menus.
- Focus trapped inside (native `<dialog>` gets much of this), Escape closes, focus returns to the trigger, background inert.
- Scroll lock without layout shift (compensate scrollbar width).
- Animate with restraint (200-300ms), honor reduced motion.

## Tables

- Alignment: text left, numbers right (tabular-nums), units in the header.
- Density: choose one (comfortable or compact) and be consistent.
- Sticky header for long tables; row hover for scanning; selection distinct from hover.
- Empty state with the next action; loading skeletons matching column widths.
- Responsive: collapse to cards or key columns, don't force horizontal scroll unless the data demands it.

## Badges, tags, avatars

- Badge = status (with semantic color); tag = category (neutral); avatar = identity (initials or image, always with a name nearby).
- Don't turn every label into a pill.

## Pagination / steppers

- Pagination: known page count -> numbered with range ellipsis; unknown -> "Load more" beats fake numbers.
- Steppers show where you are, what's done, what's next; back is always allowed.

## Feedback

- Toast: ephemeral, non-critical, auto-dismiss, one action max.
- Inline alert: for things needing attention in context.
- Progress: honest - determinate when you know, indeterminate when you don't, optimistic with rollback when you can.
- Success is often silence (the row appears, the state changed) - don't toast everything.

## Loading

- Skeleton matching the final layout (same widths/heights) beats a spinner.
- Spinner only for short, unknown waits.
- Never flash a loader for < 100ms - delay showing it.

## Empty states

An empty screen is an invitation:

- One sentence explaining what goes here.
- One primary action.
- Optional illustration/example only if it aids understanding.
- Zero-search-results is different from never-had-anything - write both.

## Touch and input

- Hit area >= 44px, even if the visible control is smaller.
- No drag-only interactions without a fallback.
- Hover is an enhancement, never a requirement.
- Cursor affordances (`cursor: pointer` on interactive things, not on everything).
- Keyboard shortcuts are a bonus layer, not the only way.
