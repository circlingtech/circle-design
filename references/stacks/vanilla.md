# Vanilla HTML/CSS/JS: Stack Guide

Implementation guidance for Vanilla HTML/CSS/JS. The job: the smallest correct implementation with zero
dependency risk. Choose this stack when: static sites, prototypes, embedded widgets, and any project
where a framework is not justified.

## Principles

- Start from semantic HTML; JavaScript enhances, it does not define.
- Custom properties are the design system; a tokens.css file is the source of truth.
- Progressive enhancement keeps the primary task working without JS.
- One small module per behavior; no framework-shaped abstractions in vanilla code.

## Token and theme strategy

| Concern | Approach |
| --- | --- |
| Theming | tokens.css with light/dark under prefers-color-scheme and a [data-theme] override. |
| Spacing | Numeric scale in :root; utility classes only where they pay rent. |
| Motion | Custom properties for duration/easing; one @media (prefers-reduced-motion) block rules them all. |
| Breakpoints | @container for components, @media for the page shell, both content-driven. |

## Forms and validation

- Native validation with custom messages via setCustomValidity, or custom messages after submit.
- The form works without JS; enhancements add inline validation.

## Accessibility integration

- Focus styles defined once in tokens.css for the whole site.
- Dialogs use <dialog> with its native focus behavior where possible.
- Skip link, landmarks, and heading order come from the HTML itself.

## Motion

- CSS transitions by default; Web Animations API for one orchestrated sequence if needed.
- The reduced-motion block sets duration to 0.01ms and disables scroll timelines.

## Testing expectations

- No build step: test in the browser with keyboard only first.
- HTML validation and a contrast check in CI.

## Known gotchas

- Inline styles recreating a token system with worse governance.
- DOMContentLoaded handlers that run before the parser is done.
- Vendor-prefixed properties left in without the unprefixed version.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --stack vanilla --limit 5
```

## Stack-specific critique

- [ ] Does any component bypass the semantic token layer with a raw value?
- [ ] Is focus management centralized and tested by keyboard?
- [ ] Does reduced motion disable transforms, autoplay, and scroll timelines?
- [ ] Are the gotchas above searched for in this codebase before review?
- [ ] Would the swap test fail for a competitor using this same stack setup?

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
