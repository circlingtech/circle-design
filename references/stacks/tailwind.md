# Tailwind CSS: Stack Guide

Implementation guidance for Tailwind CSS. The job: utility velocity without letting arbitrary values
bypass the design system. Choose this stack when: teams already fluent in utility composition that want
tokens mapped to classes.

## Principles

- Configure the theme from the same token names the design system documents; no stray hex in classes.
- Arbitrary values are a smell past one occurrence - promote repeats to theme entries.
- Component classes (@apply or extracted) group repeated patterns; markup stays readable.
- Dark mode and states follow the same token contract as the rest of the system.

## Token and theme strategy

| Concern | Approach |
| --- | --- |
| Theming | tailwind.config theme extends from design tokens; semantic colors map to CSS variables. |
| Spacing | Default spacing scale; custom steps only with a documented reason. |
| Motion | transition-timing and duration from theme tokens; reduced-motion via a variant. |
| Breakpoints | Add breakpoints only at observed content failures; keep the list short. |

## Forms and validation

- Style native inputs; preserve labels and error slots with utility classes, not custom widgets by
  default.
- Focus rings come from the shared focus token (ring-offset color from theme).

## Accessibility integration

- sr-only utilities for accessible names; focus-visible variants everywhere.
- Contrast: audit text/bg pairs from the theme, not from memory.

## Motion

- transition-* on transform/opacity only; one orchestrated moment per view.
- prefers-reduced-motion variant disables transforms globally.

## Testing expectations

- Class-name snapshots catch theme drift; role-based tests catch behavior.
- Contrast audit script over the generated theme colors.

## Known gotchas

- Arbitrary values (w-[13px]) recreating the untokenized system.
- @apply chains that hide the cascade and specificity.
- Dark: variants diverging from the CSS-variable theme contract.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --stack tailwind --limit 5
```

## Stack-specific critique

- [ ] Does any component bypass the semantic token layer with a raw value?
- [ ] Is focus management centralized and tested by keyboard?
- [ ] Does reduced motion disable transforms, autoplay, and scroll timelines?
- [ ] Are the gotchas above searched for in this codebase before review?
- [ ] Would the swap test fail for a competitor using this same stack setup?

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
