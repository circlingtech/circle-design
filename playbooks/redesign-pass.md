# Redesign Pass: End-to-End Playbook

Surface mode: Persuade. The outcome this playbook drives: a shipped interface improved measurably
without a risky big-bang rewrite. Work the phases in order; do not skip the challenge step because the
plan feels good.

## Ground

1. Baseline first: screenshots, task timings, error rates, and the current complaints.
2. Name the one job the redesign must improve - not everything.
3. Collect constraints: brand, deadlines, tech debt, the politics of change.

## Plan

1. Sequence the work: highest-friction flow first, cosmetics last.
2. Token migration before component changes so themes follow.
3. Define the signature: what will be visibly different in one screenshot.
4. Write the stop conditions: what will NOT change in this pass.

## Challenge

1. Similar-prompt test: make sure the new direction is not just a different default.
2. Risk audit: which flows can break revenue or accessibility - those get extra tests.
3. Scope audit: every item needs an owner and a done definition.

## Build

1. Ship behind flags; measure each increment against the baseline.
2. Carry the quality floor into every touched component.
3. Keep a scratch note of what was tried - memory is for humans, notes are for agents.

## Critique

1. Compare screenshots against the baseline, not against intentions.
2. Re-run the original task timings; improvement must be measurable.
3. Accessibility regression pass on everything touched.
4. Chanel rule: remove one accessory from the new design before shipping.

## Handoff

- Archive the baseline so the next pass can prove its own improvement.
- Record which components were touched and which tests cover them.
- Update the design system docs to match what actually shipped.

## Playbook critique

- [ ] Did the plan change after the challenge step? Record what changed.
- [ ] Is the signature visible in the first viewport of the built result?
- [ ] Did every phase produce an artifact (note, sketch, screenshot, or test)?
- [ ] Does the result survive the swap test against a competitor?
- [ ] Is the smallest next fix identified before handoff?

## Patterns to apply here

- **Persistent visible labels** - A visible label survives autofill, translation, and error correction.
                                  Verify: Fill the field and re-read
                                  it without focusing. Fails when:
                                  Placeholder-only labeling vanishes
                                  as soon as the user types.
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

## Anti-patterns to sweep for

- **A purple-to-indigo gradient wash** - A trend gradient often replaces a color decision tied to the
                                         subject. Fix: Derive a
                                         palette from real
                                         materials, artifacts,
                                         or semantic states.
                                         Guard: Each hue has a
                                         named job in the
                                         brief.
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

## Critique questions

- Which spacing step groups related content? Lever: Map gaps to the named scale so grouping is
                                             consistent.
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
