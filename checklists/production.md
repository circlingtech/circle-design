# Production Checklist

Run this checklist run before merge and before release - the last gate. Every item is verifiable: if you
cannot show evidence, it is not done.

## Quality floor

- [ ] 320px reflow and 200% zoom verified on primary views.
- [ ] Contrast pairs pass, including hover/focus/disabled and dark theme.
- [ ] Reduced motion removes transforms, parallax, autoplay, scroll timelines.
- [ ] Loading and font strategies avoid layout shift; media dimensions reserved.

## Content and states

- [ ] Real content in every view; no lorem, no placeholder-only labels.
- [ ] Empty, error, loading, and success states shipped with the feature.
- [ ] Error copy names cause, preserved data, and next step.

## Accessibility

- [ ] Keyboard walkthrough of the primary flow, including failure paths.
- [ ] Screen-reader spot-check of the main view and one dialog.
- [ ] Focus visible everywhere; no focus lost after navigation or overlays.

## Dependencies and data

- [ ] Catalog choices recorded: id, version, license, reason.
- [ ] No new dependency without an a11y and maintenance note.
- [ ] Remote data (manifests, APIs) validated; failures degrade gracefully.

## Engineering hygiene

- [ ] Validator and unit tests pass: python3 scripts/validate_skill.py.
- [ ] Generated files are current if the generator ran.
- [ ] CHANGELOG updated for user-visible changes.
- [ ] Screenshots of primary views at 320px and 1280px attached to the PR.

## Sign-off

- All items above are checked, with evidence attached (screenshot, test output, or file path).
- Any skipped item has a written reason and an owner for follow-up.
- The validator passes: `python3 scripts/validate_skill.py`.

## Patterns to apply here

- **State change, not just a toast** - Completion should alter the interface, not merely announce
                                       itself. Verify: Finish the
                                       primary action and observe
                                       the resulting object or
                                       status. Fails when: A
                                       toast disappears and the
                                       user cannot tell what
                                       changed.
- **Real loading shapes** - A shape that mirrors the final view prevents jumps and sets expectations.
                            Verify: Compare loading and loaded screenshots
                            at the same scroll position. Fails when: A
                            spinner gives no clue whether a title, list, or
                            chart is coming.
- **Controlled contrast over imagery** - Text over unpredictable imagery needs a controlled luminance
                                         relationship. Verify:
                                         Swap in the lightest
                                         and darkest approved
                                         image. Fails when:
                                         White text lands on a
                                         pale photograph and
                                         fails contrast.
- **Sourced numbers** - Quantities, dates, and claims need provenance to be credible. Verify: Ask what
                        dataset, time window, and unit produced each number.
                        Fails when: 99.9% appears with no denominator or source.
- **Recorded design decisions** - Recording rejected alternatives prevents accidental drift back to
                                  defaults. Verify: Read the plan
                                  after implementation and point to
                                  the visible consequence of each
                                  decision. Fails when: The mood board
                                  changes daily and no one remembers
                                  why.

## Anti-patterns to sweep for

- **Glassmorphism on every panel** - Transparency reduces contrast and makes elevation inconsistent.
                                     Fix: Use opaque surfaces with
                                     one elevation language. Guard:
                                     Text remains legible over
                                     every approved background.
- **All-caps eyebrows above every heading** - Repeated caps add noise without adding information. Fix:
                                              Use the
                                              eyebrow only
                                              where it
                                              names a
                                              category or
                                              step. Guard:
                                              Removing it
                                              does not
                                              make a
                                              section
                                              unclear.
- **Middle-dot meta strings everywhere** - Decorative separators imitate editorial density without real
                                           metadata. Fix: Use
                                           structured
                                           metadata only when
                                           date, author, or
                                           source changes a
                                           decision. Guard:
                                           Each item answers
                                           a reader question.
- **An arrow on every link** - The arrow stops signaling direction and becomes visual stutter. Fix:
                               Reserve directional marks for navigation
                               or a real next step. Guard: Inline text
                               links read cleanly.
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

## Critique questions

- Is the primary action unique in this view? Lever: Demote competing actions and keep one clear next
                                             step.
- What happens with zero items and 10,000 items? Lever: Design the empty path, paging or virtualization,
                                                 and
                                                 stable
                                                 totals
                                                 .
- Is the longest title survivable? Lever: Set wrapping, min-width: 0, and a longest-case screenshot.
- Did the plan change after the challenge step? Lever: Record the critique-driven revision in the design
                                                plan.
- What evidence would falsify this direction? Lever: Run the named test before defending the direction.
