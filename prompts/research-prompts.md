# Research Prompts

Ground a design in the subject before any visual decision. Each prompt is written to be copied as-is;
replace the braces with the brief's specifics.

## Subject mining

List the ten most specific artifacts, materials, and vocabulary terms from {subject}'s world. For each,
say what visual decision it could drive. Exclude anything a competitor could also claim.

## Audience skepticism

Write the three objections the {audience} member has when they reach this page. For each objection, name
where on the page it must be answered and what evidence answers it.

## Mode classification

Classify this surface as Persuade, Operate, Read, or Experience. Write the one success sentence for that
mode, then list what a wrong mode would look like on this exact brief.

## Existing evidence

Inventory what proof already exists: screenshots, numbers with sources, named quotes, certifications.
Mark each as usable now, needs work, or missing - and what the missing ones would take.

## Constraint scan

List every hard constraint: brand, deadline, tech, legal, performance. For each, say what it forbids and
what it forces - constraints are design material, not obstacles.

## Expected output

A one-page research note with artifacts, objections, mode, proof inventory, and constraints - cited,
dated, and specific to this subject.

## Usage rules

- Run one prompt per pass; do not blend two prompts into one vague request.
- Keep the output as a dated note in the workspace so the next pass can see what was tried.
- If an answer could apply to any project, it is not specific enough - re-run with the subject's
  artifacts in view.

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
