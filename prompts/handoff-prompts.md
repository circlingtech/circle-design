# Handoff Prompts

Pass finished work to teammates or agents without losing decisions. Each prompt is written to be copied
as-is; replace the braces with the brief's specifics.

## Decision log

List the five decisions that most shape this UI, each with the alternative that was rejected and the
reason. A reviewer should be able to defend each without asking you.

## State inventory

Document every component's states with example copy and a screenshot reference. Mark which states have
fixtures in the repo.

## Token map

Publish the token names, their roles, and the values per theme. State which tokens components must never
bypass.

## Quality evidence

Attach the evidence: 320px and 1280px screenshots, keyboard walkthrough notes, contrast pairs, reduced-
motion behavior, and the test commands that verify them.

## Next actions

Write the three most likely next requests and where each would be implemented - file paths and
components, not vague areas.

## Expected output

A handoff note: decision log, state inventory, token map, quality evidence, and next actions - enough
for a teammate to continue without a meeting.

## Usage rules

- Run one prompt per pass; do not blend two prompts into one vague request.
- Keep the output as a dated note in the workspace so the next pass can see what was tried.
- If an answer could apply to any project, it is not specific enough - re-run with the subject's
  artifacts in view.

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
