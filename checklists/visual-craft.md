# Visual Craft Checklist

Run this checklist run during critique, before any polish pass is called done. Every item is verifiable:
if you cannot show evidence, it is not done.

## Hierarchy

- [ ] Squint test: one focal point per viewport survives blur.
- [ ] Three-second test: what it is and what to do are clear.
- [ ] Type scale is a system: each step has a job, no orphan sizes.
- [ ] Line length sits between roughly 45 and 75 characters for body text.

## Color

- [ ] Palette derives from the subject, not a trend list.
- [ ] One accent with one job per viewport; scarcity counted.
- [ ] Dark mode re-derives elevation from surfaces, not shadows pasted on.
- [ ] OKLCH ramps check lightness steps and contrast at every step.

## Space and structure

- [ ] Every gap maps to the named spacing scale.
- [ ] Borders and rules encode meaning or are removed.
- [ ] Alignment: rows and columns share edges; tables use tabular figures.
- [ ] Cards exist only where the content is genuinely a repeated object.

## Motion and imagery

- [ ] Motion explains one state change; everything else is static.
- [ ] Images reserve aspect ratio; no layout shift on load.
- [ ] Icons come from one drawing system at one optical weight.
- [ ] Chanel rule applied: one accessory removed and the result kept.

## Sign-off

- All items above are checked, with evidence attached (screenshot, test output, or file path).
- Any skipped item has a written reason and an owner for follow-up.
- The validator passes: `python3 scripts/validate_skill.py`.

## Patterns to apply here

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

## Anti-patterns to sweep for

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

## Critique questions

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
- Is focus visible on every control? Lever: Add a high-contrast :focus-visible style and re-run the
                                     keyboard walk.
- What happens at 320px and 200% zoom? Lever: Reflow the failing region and remove clipped or hidden
                                       actions.
