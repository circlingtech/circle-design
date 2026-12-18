# Dialog: Component Deep Dive

The job: focus attention on one decision without losing the user's place. Anatomy: overlay, container,
title (labelledby), description (describedby), close control, content slot, actions.

## State matrix

| State | Behavior |
| --- | --- |
| closed | Not in the a11y tree; the trigger keeps focus history. |
| opening | Focus moves to the first meaningful control or the dialog itself. |
| open | Focus trapped; background inert; Escape closes; scroll locked on the body. |
| submitting | Actions show progress; double submit prevented; focus stays on the action. |
| error | Error renders inside the dialog with focus moved to the summary. |
| closing | Focus returns to the exact trigger element. |

## Keyboard behavior

- Tab / Shift+Tab cycle within the dialog
- Escape closes (unless a destructive submit is in flight)
- Enter submits when a single-line input owns focus
- Focus never escapes to the background

## ARIA contract

role=dialog with aria-modal=true, aria-labelledby on the title, aria-describedby on the description; the
background gets inert so AT cannot wander into it.

## Content rules

- Title names the decision: 'Cancel the payout?', not 'Confirm'.
- Description states the consequence and reversibility in one sentence.
- Actions: safe action first or left, destructive last with explicit wording.
- Never stack two dialogs; route to a page instead.

## Responsive behavior

Full-height sheet on small screens with the actions pinned above the safe area; content scrolls inside
the dialog, not the page.

## Test plan

- [ ] Keyboard: open, cycle focus, Escape, focus restored to trigger.
- [ ] Screen reader: title and description announced on open.
- [ ] 320px screenshot with the longest realistic content.
- [ ] Reduced motion: no scale/fade, instant appearance.

## Failure modes

- Focus lost to the body after close.
- Background scrollable behind the overlay.
- Title as an unlabelled close X only.
- Nested dialogs and stacked overlays.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --component dialog --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

- **Recorded design decisions** - Recording rejected alternatives prevents accidental drift back to
                                  defaults. Verify: Read the plan
                                  after implementation and point to
                                  the visible consequence of each
                                  decision. Fails when: The mood board
                                  changes daily and no one remembers
                                  why.
- **One orchestrated motion moment** - One purposeful transition can explain a change better than many
                                       small effects. Verify:
                                       Name the single state
                                       change that motion
                                       clarifies and remove the
                                       rest. Fails when: Every
                                       section fades, lifts, and
                                       parallaxes independently.
- **One focal point per viewport** - Give one region the job of carrying the primary meaning; everything
                                     else is support. Verify:
                                     Squint at the rendered view;
                                     one region should still own
                                     attention. Fails when: A
                                     headline, illustration, badge,
                                     and CTA all compete for the
                                     first glance.
- **A named spacing scale** - A small set of named steps makes grouping consistent and reduces arbitrary
                              margins. Verify: Map every gap to a token;
                              inspect the longest and empty cases. Fails
                              when: Every section invents a new 13px or
                              27px gap.
- **A single accent with one job** - Scarcity lets the accent point to the one action or state that
                                     matters. Verify: Count accent
                                     uses in one viewport; each
                                     should share the same meaning.
                                     Fails when: The same color
                                     marks links, borders, icons,
                                     charts, and decoration.

## Anti-patterns to sweep for

- **Typographic polish as the only identity** - Typography alone rarely creates specificity. Fix: Write
                                                a claim
                                                that
                                                names
                                                the
                                                subject,
                                                mechanis
                                                m, or co
                                                nsequenc
                                                e.
                                                Guard:
                                                The
                                                headline
                                                still
                                                makes
                                                sense
                                                read
                                                aloud
                                                without
                                                styling.
- **Emoji as interface icons** - Emoji render differently across platforms and carry unintended tone.
                                 Fix: Use one accessible icon set with
                                 consistent labels. Guard: Every icon
                                 has a text alternative where needed.
- **Fade-up on every section** - Repeated entrance motion slows reading and signals no state change.
                                 Fix: Animate one meaningful transition
                                 and keep the rest static. Guard:
                                 Reduced motion leaves the reading path
                                 intact.
- **Hover lift on every card** - Universal lift makes every item seem interactive and equally important.
                                 Fix: Use hover feedback only on real
                                 controls and links. Guard: Pointer and
                                 keyboard behavior agree.
- **Invented 99.9% proof** - Unsupported precision destroys trust instantly. Fix: Replace with a
                             sourced, dated, and scoped claim or remove it.
                             Guard: A reviewer can find the denominator and
                             source.

## Critique questions

- What evidence would falsify this direction? Lever: Run the named test before defending the direction.
- Which accessory can be removed? Lever: Apply the Chanel rule and remove one decorative element.
- Is the chosen library justified by this brief? Lever: Shortlist three catalog entries and record
                                                 licens
                                                 e,
                                                 a11y,
                                                 and
                                                 bundle
                                                 fit.
- Are native elements doing the accessibility work? Lever: Replace custom roles with semantic HTML where
                                                    p
                                                    o
                                                    s
                                                    s
                                                    i
                                                    b
                                                    l
                                                    e
                                                    .
- Is the contrast checked on hover? Lever: Calculate the hover and focus pairs, not just the resting
                                    pair.
