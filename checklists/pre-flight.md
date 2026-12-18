# Pre-flight Checklist

Run this checklist run before every design review or PR that changes visible UI. Every item is
verifiable: if you cannot show evidence, it is not done.

## Plan and specificity

- [ ] Design plan exists: subject, mode, tokens, layout concept, signature, principles.
- [ ] Swap test run; the most obvious default was changed.
- [ ] Component/library choices recorded with id, license, and one-sentence reason.

## Content

- [ ] Real content everywhere: longest titles, real numbers, plausible copy.
- [ ] No lorem ipsum, no placeholder labels, no fake metrics.
- [ ] Every claim that is a number has a source and a date.

## Layout and responsive

- [ ] 320px screenshot with no horizontal page scroll.
- [ ] 200% zoom check; no clipped text or hidden actions.
- [ ] Breakpoints fire where content failed, not at device cliches.

## Interaction

- [ ] Keyboard path completes the primary task.
- [ ] Focus is visible on every interactive element.
- [ ] Touch targets are at least 44px including padding.

## States

- [ ] Loading, empty, error, and success designed for every async surface.
- [ ] Disabled is never the only validation signal.
- [ ] Destructive actions confirm with the object named.

## Motion and polish

- [ ] One orchestrated motion moment; no fade-up on every section.
- [ ] prefers-reduced-motion path verified.
- [ ] Chanel rule: one accessory removed.

## Sign-off

- All items above are checked, with evidence attached (screenshot, test output, or file path).
- Any skipped item has a written reason and an owner for follow-up.
- The validator passes: `python3 scripts/validate_skill.py`.

## Patterns to apply here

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
- **Real content before decoration** - Actual strings, numbers, and states reveal whether the structure
                                       works. Verify: Replace
                                       lorem text with long,
                                       empty, error, and
                                       translated content. Fails
                                       when: The layout collapses
                                       as soon as a realistic
                                       title appears.

## Anti-patterns to sweep for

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
- **Placeholder text used as a label** - Placeholder labels vanish and fail autofill and translation.
                                         Fix: Use a persistent
                                         label plus concise
                                         helper text. Guard:
                                         The field remains
                                         understandable when
                                         filled.

## Critique questions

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
- Does the dark mode re-derive elevation? Lever: Rebuild surfaces, borders, and shadows from the
                                          semantic token
                                          layer.
