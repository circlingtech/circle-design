# Refactor Prompts

Improve an existing interface without breaking what works. Each prompt is written to be copied as-is;
replace the braces with the brief's specifics.

## Baseline first

Capture the current state: screenshots at 320px and 1280px, the primary task timing, and the top three
complaints. A refactor without a baseline cannot prove improvement.

## Tell inventory

Walk references/anti-slop.md and list every tell present in the current UI, with file and line. Order by
how visible it is to a first-time user.

## Token promotion

Find repeated raw values (colors, spacing, radii, durations) in the code. Propose the semantic token
each becomes and the migration order that avoids visual drift.

## State completion

List components missing loading, empty, error, or focus states. For each, specify the exact copy and
behavior the state needs - then implement.

## Safe sequence

Order the refactor so each step is shippable: tokens, then primitives, then composition. State the
verification for each step before starting the next.

## Expected output

A refactor plan with a baseline, a prioritized tell list, token migrations, state completions, and a
safe shipping sequence.

## Usage rules

- Run one prompt per pass; do not blend two prompts into one vague request.
- Keep the output as a dated note in the workspace so the next pass can see what was tried.
- If an answer could apply to any project, it is not specific enough - re-run with the subject's
  artifacts in view.

## Patterns to apply here

- **A single accent with one job** - Scarcity lets the accent point to the one action or state that
                                     matters. Verify: Count accent
                                     uses in one viewport; each
                                     should share the same meaning.
                                     Fails when: The same color
                                     marks links, borders, icons,
                                     charts, and decoration.
- **Real content before decoration** - Actual strings, numbers, and states reveal whether the structure
                                       works. Verify: Replace
                                       lorem text with long,
                                       empty, error, and
                                       translated content. Fails
                                       when: The layout collapses
                                       as soon as a realistic
                                       title appears.
- **A signature that survives the swap test** - A specific structural or material choice makes the work
                                                hard to
                                                rebrand.
                                                Verify:
                                                Swap the
                                                logo and
                                                product
                                                name;
                                                the sign
                                                ature
                                                should
                                                stop
                                                fitting.
                                                Fails
                                                when:
                                                Only the
                                                palette
                                                and copy
                                                distingu
                                                ish it
                                                from a c
                                                ompetito
                                                r.
- **Explicit states for every component** - Loading, empty, error, and success are part of the component
                                            contract, not
                                            cleanup work.
                                            Verify: Render
                                            every state from
                                            the same API
                                            with real copy.
                                            Fails when: The
                                            happy path is
                                            polished and the
                                            error path is an
                                            afterthought.
- **Contrast checked in every state** - Hover, focus, disabled, error, and dark surfaces change the pair
                                        being judged. Verify:
                                        Calculate each pair and
                                        screenshot the component
                                        in each state. Fails
                                        when: Only resting body
                                        text passes while the
                                        muted error text fails.

## Anti-patterns to sweep for

- **Invented 99.9% proof** - Unsupported precision destroys trust instantly. Fix: Replace with a
                             sourced, dated, and scoped claim or remove it.
                             Guard: A reviewer can find the denominator and
                             source.
- **Placeholder text used as a label** - Placeholder labels vanish and fail autofill and translation.
                                         Fix: Use a persistent
                                         label plus concise
                                         helper text. Guard:
                                         The field remains
                                         understandable when
                                         filled.
- **Color as the only state cue** - Color vision, forced colors, and low-contrast displays can erase the
                                    meaning. Fix: Pair color with
                                    text, icon, shape, or position.
                                    Guard: A grayscale screenshot
                                    still communicates state.
- **Outline:none with no replacement** - It removes the keyboard user's location. Fix: Style :focus-
                                         visible with a high-
                                         contrast outline or
                                         ring. Guard: Tab
                                         reaches every control
                                         visibly.
- **Pure black dark mode with neon glow** - Extreme contrast and bloom cause halation and fatigue. Fix:
                                            Re-derive
                                            surfaces and
                                            accents with
                                            measured
                                            contrast. Guard:
                                            Body, muted, and
                                            disabled text
                                            all pass.

## Critique questions

- Is the contrast checked on hover? Lever: Calculate the hover and focus pairs, not just the resting
                                    pair.
- Does the dark mode re-derive elevation? Lever: Rebuild surfaces, borders, and shadows from the
                                          semantic token
                                          layer.
- Is the page close an actual ending? Lever: Add a conclusion, summary, or decision point instead of
                                      infinite scroll.
- What is the smallest next fix? Lever: Stop summarizing and implement one observable change.
- Which action would be most costly to take by mistake? Lever: Add confirmation, undo, or clearer
                                                        c
                                                        o
                                                        n
                                                        s
                                                        e
                                                        q
                                                        u
                                                        e
                                                        n
                                                        c
                                                        e
                                                        c
                                                        o
                                                        p
                                                        y
                                                        t
                                                        o
                                                        t
                                                        h
                                                        a
                                                        t
                                                        a
                                                        c
                                                        t
                                                        i
                                                        o
                                                        n
                                                        .
