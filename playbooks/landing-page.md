# Landing Page: End-to-End Playbook

Surface mode: Persuade. The outcome this playbook drives: a stranger converts after understanding the
mechanism in one viewport. Work the phases in order; do not skip the challenge step because the plan
feels good.

## Ground

1. Name the product, the single visitor, and the one conversion that counts.
2. Collect the proof you actually have: screenshots, numbers with sources, quotes with names.
3. Write the three-second test sentence: 'This is X for Y - it does Z.'

## Plan

1. First viewport: mechanism (product in use) + claim + one CTA; nothing else competes.
2. Sequence: mechanism, consequence, proof, objection handling, secondary action.
3. Palette: neutral base, one accent for the CTA path only; type: one display for the claim, one UI
   face.
4. Signature: pick one - the claim typography, the product shot treatment, or the proof layout.

## Challenge

1. Swap test: replace the name with a competitor - the page must stop fitting.
2. Similar-prompt test: name the generic answer (hero + two buttons + gradient) and remove its tells.
3. Proof audit: every number carries source and date; every quote carries a name and role.

## Build

1. Real content first: longest headline, real screenshot, actual price.
2. States: loading, form error, success, and the slow-network path for the hero image.
3. Quality floor: 320px reflow, focus visible, reduced motion, contrast on every pair, 44px targets.

## Critique

1. Squint test: one focal point survives blur.
2. 3-second test with a stranger (or a fresh screenshot at arm's length).
3. Chanel rule: remove one accessory and keep the clearer version.
4. Form walk: keyboard-only submit including the error path.

## Handoff

- Record the swap-test result and what changed after critique in the plan.
- Ship the form with its error and success states, not just the happy path.
- Pin the proof sources next to the claims they support.

## Playbook critique

- [ ] Did the plan change after the challenge step? Record what changed.
- [ ] Is the signature visible in the first viewport of the built result?
- [ ] Did every phase produce an artifact (note, sketch, screenshot, or test)?
- [ ] Does the result survive the swap test against a competitor?
- [ ] Is the smallest next fix identified before handoff?

## Patterns to apply here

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

## Anti-patterns to sweep for

- **Hover lift on every card** - Universal lift makes every item seem interactive and equally important.
                                 Fix: Use hover feedback only on real
                                 controls and links. Guard: Pointer and
                                 keyboard behavior agree.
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

## Critique questions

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
- Does the dark mode re-derive elevation? Lever: Rebuild surfaces, borders, and shadows from the
                                          semantic token
                                          layer.
- Is the page close an actual ending? Lever: Add a conclusion, summary, or decision point instead of
                                      infinite scroll.
- What is the smallest next fix? Lever: Stop summarizing and implement one observable change.
