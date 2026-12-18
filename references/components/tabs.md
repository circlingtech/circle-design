# Tabs: Component Deep Dive

The job: switch between peer views without losing context or scroll position. Anatomy: tablist, tabs,
tabpanels, active indicator.

## State matrix

| State | Behavior |
| --- | --- |
| active | Selected tab: aria-selected=true, one tab stop with roving tabindex. |
| inactive | Not in the tab order; reachable with arrows. |
| disabled | aria-disabled with a reason in a tooltip or help text. |
| loading-panel | Panel keeps its geometry; a small progress note, not a blank. |
| error-panel | Inline retry inside the panel; tabs stay usable. |

## Keyboard behavior

- Left/Right arrows move focus between tabs
- Home/End jump to first/last
- Enter/Space activates (activation follows focus for automatic tabs)
- Tab from the tablist enters the active panel

## ARIA contract

role=tablist/tab/tabpanel with aria-controls and aria-labelledby; only the active tab is in the tab
sequence (roving tabindex).

## Content rules

- Tab labels are short nouns; the panel heading repeats the full context.
- Two levels of tabs are a sign the information architecture needs work.

## Responsive behavior

Scrollable tablist with edge fades; never wrap to two rows unless the count is tiny.

## Test plan

- [ ] Arrow-key walkthrough with focus visible on each tab.
- [ ] Panel content is reachable and announced after activation.
- [ ] 320px: tablist scrolls without page-level horizontal scroll.

## Failure modes

- Every tab in the tab sequence (no roving tabindex).
- Tabs used as an accordion substitute for sequential content.
- Selected state by color only.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --component tabs --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

- **Wireframes before CSS** - A cheap sketch exposes hierarchy and content stress before CSS locks it
                              in. Verify: Compare two wireframes against
                              the primary job and longest content case.
                              Fails when: The first layout idea is
                              implemented without a counter-proposal.
- **Content-driven breakpoints** - A breakpoint should fire when the content fails, not at a device
                                   cliche. Verify: Resize slowly and
                                   record the exact width where line
                                   length or alignment breaks. Fails
                                   when: Three media queries are
                                   copied from a framework with no
                                   observed failure.
- **Designed empty states** - Zero data is the first real experience for many users. Verify: Load a
                              fresh account and read the first-run screen
                              without explanation. Fails when: The
                              workspace shows a blank rectangle and a
                              generic illustration.
- **Errors that explain recovery** - An error is useful only if it names what happened and what to do
                                     next. Verify: Force a failed
                                     submit and check the copy,
                                     focus, and preserved input.
                                     Fails when: Something went
                                     wrong replaces the user's work
                                     and offers no path.
- **Reduced motion as a design** - The non-animated version must still explain the state change. Verify:
                                   Enable reduced motion and repeat
                                   the primary interaction. Fails
                                   when: Only durations shrink;
                                   transforms, parallax, and autoplay
                                   remain.

## Anti-patterns to sweep for

- **Fake browser chrome as decoration** - It presents an illustration as evidence without a real
                                          artifact. Fix: Show
                                          a real, captioned
                                          product screenshot
                                          or an honest
                                          diagram. Guard: The
                                          visual can be traced
                                          to a shipped or
                                          specified behavior.
- **Sticky header, sticky sidebar, and sticky CTA together** - Competing fixed layers steal space from the
                                                               c
                                                               o
                                                               n
                                                               t
                                                               e
                                                               n
                                                               t
                                                               .
                                                               F
                                                               i
                                                               x
                                                               :
                                                               K
                                                               e
                                                               e
                                                               p
                                                               a
                                                               t
                                                               m
                                                               o
                                                               s
                                                               t
                                                               o
                                                               n
                                                               e
                                                               p
                                                               e
                                                               r
                                                               s
                                                               i
                                                               s
                                                               t
                                                               e
                                                               n
                                                               t
                                                               n
                                                               a
                                                               v
                                                               i
                                                               g
                                                               a
                                                               t
                                                               i
                                                               o
                                                               n
                                                               a
                                                               i
                                                               d
                                                               .
                                                               G
                                                               u
                                                               a
                                                               r
                                                               d
                                                               :
                                                               T
                                                               h
                                                               e
                                                               p
                                                               r
                                                               i
                                                               m
                                                               a
                                                               r
                                                               y
                                                               c
                                                               o
                                                               n
                                                               t
                                                               e
                                                               n
                                                               t
                                                               s
                                                               t
                                                               i
                                                               l
                                                               l
                                                               f
                                                               i
                                                               t
                                                               s
                                                               a
                                                               t
                                                               3
                                                               2
                                                               0
                                                               p
                                                               x
                                                               a
                                                               n
                                                               d
                                                               2
                                                               0
                                                               0
                                                               %
                                                               z
                                                               o
                                                               o
                                                               m
                                                               .
- **A modal for a lightweight menu** - A modal interrupts the task for a few links. Fix: Use an inline
                                       disclosure, navigation
                                       region, or non-modal
                                       popover. Guard: Focus and
                                       context are not trapped
                                       unnecessarily.
- **A toast for every success** - Transient messages hide outcomes and create announcement noise. Fix:
                                  Change the underlying view and
                                  reserve live regions for status.
                                  Guard: The result is visible after
                                  the toast disappears.
- **Disabled submit as the only validation** - Users cannot discover what is wrong or recover. Fix: Keep
                                               submit
                                               available,
                                               validate
                                               at a
                                               sensible
                                               moment,
                                               and
                                               explain
                                               errors.
                                               Guard:
                                               Keyboard
                                               and
                                               screen-
                                               reader
                                               users get
                                               the same
                                               error
                                               detail.

## Critique questions

- Which choice came from the subject's world? Lever: Replace a decorative cue with a real artifact,
                                              unit, or
                                              vocabulary.
- What did the generic answer to this prompt look like? Lever: Name the default and remove at least one
                                                        o
                                                        f
                                                        i
                                                        t
                                                        s
                                                        t
                                                        e
                                                        l
                                                        l
                                                        s
                                                        .
- What is the smallest change that makes it specific? Lever: Make one precise content or structure
                                                      c
                                                      h
                                                      a
                                                      n
                                                      g
                                                      e
                                                      ,
                                                      t
                                                      h
                                                      e
                                                      n
                                                      r
                                                      e
                                                      -
                                                      r
                                                      u
                                                      n
                                                      t
                                                      h
                                                      e
                                                      s
                                                      w
                                                      a
                                                      p
                                                      t
                                                      e
                                                      s
                                                      t
                                                      .
- Which state is missing from the component? Lever: Add the missing state, copy, focus behavior, and
                                             recovery path.
- Does every error explain recovery? Lever: Rewrite errors with cause, preserved data, and one next
                                     step.
