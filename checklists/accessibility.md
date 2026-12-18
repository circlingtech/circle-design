# Accessibility Checklist

Run this checklist run on every PR that touches interactive UI - accessibility is design material. Every
item is verifiable: if you cannot show evidence, it is not done.

## Perceivable

- [ ] Body text contrast >= 4.5:1; large text and meaningful UI boundaries >= 3:1.
- [ ] Hover, focus, disabled, and dark-surface pairs all checked, not just the resting pair.
- [ ] Color is never the only cue for status, selection, or error.
- [ ] Images have meaningful alt, or empty alt when decorative.
- [ ] Media has captions or a transcript as appropriate.

## Operable

- [ ] Every task completes with the keyboard alone, including dialogs and menus.
- [ ] Focus order follows visual order; focus is never lost after overlays close.
- [ ] Focus-visible style exists and passes contrast on every surface.
- [ ] No keyboard traps; Escape closes overlays and returns focus to the trigger.
- [ ] Touch targets >= 44px; no hover-only affordances for essential actions.
- [ ] Timing: no unexpected timeouts, or a way to extend.

## Understandable

- [ ] Labels are persistent and programmatically associated.
- [ ] Errors identify the field, the problem, and the fix - announced on submit.
- [ ] Language of the page and of changed passages is declared.
- [ ] Navigation and controls behave consistently across views.

## Robust

- [ ] Semantic HTML first; ARIA only where native falls short.
- [ ] Landmarks and heading levels are correct on every page.
- [ ] Live regions announce async results politely without focus theft.
- [ ] Works at 200% zoom and at 320px without loss of content or function.
- [ ] Tested with at least one screen reader on the primary flow.

## Sign-off

- All items above are checked, with evidence attached (screenshot, test output, or file path).
- Any skipped item has a written reason and an owner for follow-up.
- The validator passes: `python3 scripts/validate_skill.py`.

## Patterns to apply here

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
- **Native elements first** - Native elements supply behavior, focus, and accessibility for free.
                              Verify: Inspect the rendered element before
                              adding roles or attributes. Fails when: A
                              div with role=button reimplements keyboard
                              behavior badly.
- **One icon drawing system** - A consistent drawing system keeps small controls legible as a family.
                                Verify: Place all icons at 16px and
                                compare terminals, corners, and optical
                                weight. Fails when: Mixed filled and
                                outline icons make equal actions look
                                unequal.
- **Tabular numerals for data** - Fixed-width digits let values align and changes stay readable. Verify:
                                  Replace 1 with 10,000 and compare
                                  the column edge. Fails when: A live
                                  counter shifts the row on every
                                  update.

## Anti-patterns to sweep for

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
- **Arbitrary Tailwind values everywhere** - One-off values erode the token system and make themes
                                             brittle. Fix:
                                             Promote
                                             repeated
                                             values to
                                             semantic
                                             tokens or a
                                             small scale.
                                             Guard: A theme
                                             swap changes
                                             roles, not
                                             hundreds of
                                             classes.
- **Unlabeled icon-only buttons** - The control's purpose is invisible to assistive technology and often
                                    to sighted users. Fix: Add an
                                    accessible name and consider a
                                    visible label for high-risk
                                    actions. Guard: A screen reader
                                    says what the control does.
- **A chart with a rainbow and no lightness discipline** - Many hues without an ordering cue make
                                                           c
                                                           o
                                                           m
                                                           p
                                                           a
                                                           r
                                                           i
                                                           s
                                                           o
                                                           n
                                                           h
                                                           a
                                                           r
                                                           d
                                                           e
                                                           r
                                                           .
                                                           F
                                                           i
                                                           x
                                                           :
                                                           U
                                                           s
                                                           e
                                                           l
                                                           i
                                                           g
                                                           h
                                                           t
                                                           n
                                                           e
                                                           s
                                                           s
                                                           ,
                                                           o
                                                           n
                                                           e
                                                           a
                                                           c
                                                           c
                                                           e
                                                           n
                                                           t
                                                           ,
                                                           d
                                                           i
                                                           r
                                                           e
                                                           c
                                                           t
                                                           l
                                                           a
                                                           b
                                                           e
                                                           l
                                                           s
                                                           ,
                                                           a
                                                           n
                                                           d
                                                           a
                                                           t
                                                           a
                                                           b
                                                           l
                                                           e
                                                           f
                                                           a
                                                           l
                                                           l
                                                           b
                                                           a
                                                           c
                                                           k
                                                           .
                                                           G
                                                           u
                                                           a
                                                           r
                                                           d
                                                           :
                                                           A
                                                           g
                                                           r
                                                           a
                                                           y
                                                           s
                                                           c
                                                           a
                                                           l
                                                           e
                                                           p
                                                           r
                                                           i
                                                           n
                                                           t
                                                           s
                                                           t
                                                           i
                                                           l
                                                           l
                                                           r
                                                           e
                                                           v
                                                           e
                                                           a
                                                           l
                                                           s
                                                           t
                                                           h
                                                           e
                                                           t
                                                           r
                                                           e
                                                           n
                                                           d
                                                           .

## Critique questions

- Which state is missing from the component? Lever: Add the missing state, copy, focus behavior, and
                                             recovery path.
- Does every error explain recovery? Lever: Rewrite errors with cause, preserved data, and one next
                                     step.
- Is focus visible on every control? Lever: Add a high-contrast :focus-visible style and re-run the
                                     keyboard walk.
- What happens at 320px and 200% zoom? Lever: Reflow the failing region and remove clipped or hidden
                                       actions.
- Is motion explaining a change or decorating one? Lever: Delete decorative transitions and keep one
                                                   st
                                                   at
                                                   e-
                                                   ex
                                                   pl
                                                   ai
                                                   ni
                                                   ng
                                                   mo
                                                   ti
                                                   on
                                                   .
