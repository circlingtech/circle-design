# React: Stack Guide

Implementation guidance for React. The job: composable stateful UI without leaking accessibility into
effects. Choose this stack when: apps with rich interaction, teams already on React, projects that need
a component ecosystem.

## Principles

- Let semantic HTML render the interaction; add ARIA only where the platform has no equivalent.
- Keep design tokens in CSS custom properties; React owns state, CSS owns presentation.
- One source of truth per UI fact; derive the rest instead of syncing two states.
- Server data belongs in a data layer, not in component state.
- Effects are for integrating with external systems, not for computing render output.

## Token and theme strategy

| Concern | Approach |
| --- | --- |
| Theming | CSS custom properties on :root and [data-theme]; components read roles, never hex values. |
| Spacing | A named scale (--space-1..--space-9) mapped from a rhythm; no one-off margins in JSX. |
| Motion | Tokens for duration and easing; one orchestrated moment per view. |
| Breakpoints | Content-driven media/container queries in CSS; JS breakpoints only when behavior truly changes. |

## Forms and validation

- Controlled inputs keep value in state; validation runs on blur and submit, with errors linked by aria-
  describedby.
- Native <form> submit works without JS first; enhance after.
- File and date inputs start native; custom UI only when the native one fails the brief.

## Accessibility integration

- Focus management on route and dialog changes lives in one hook, tested by keyboard.
- Live regions are declarative components, not scattered aria-live attributes.
- Headings and landmarks come from the layout components, so every page inherits them.

## Motion

- Prefer CSS transitions on transform/opacity; use the Web Animations API only for orchestration.
- Gate every animation behind prefers-reduced-motion in the token layer, not per component.
- View transitions: enable with a feature check and a reduced-motion fallback.

## Testing expectations

- Test behavior with user-centric queries (getByRole), not test ids on everything.
- Every dialog, menu, and form gets a keyboard-path test in CI.
- Visual checks: 320px and 1280px screenshots for each primary view.

## Known gotchas

- Hydration mismatch from Date.now() or locale differences - compute consistently on both passes.
- useEffect chains that mirror derived state - replace with useMemo or direct derivation.
- Index keys on reordering lists - use stable ids.
- Context spread causing full-tree re-renders - split contexts by change frequency.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --stack react --component dialog --limit 5
```

## Stack-specific critique

- [ ] Does any component bypass the semantic token layer with a raw value?
- [ ] Is focus management centralized and tested by keyboard?
- [ ] Does reduced motion disable transforms, autoplay, and scroll timelines?
- [ ] Are the gotchas above searched for in this codebase before review?
- [ ] Would the swap test fail for a competitor using this same stack setup?

## Patterns to apply here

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

## Anti-patterns to sweep for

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
- **Emoji as interface icons** - Emoji render differently across platforms and carry unintended tone.
                                 Fix: Use one accessible icon set with
                                 consistent labels. Guard: Every icon
                                 has a text alternative where needed.
- **Fade-up on every section** - Repeated entrance motion slows reading and signals no state change.
                                 Fix: Animate one meaningful transition
                                 and keep the rest static. Guard:
                                 Reduced motion leaves the reading path
                                 intact.

## Critique questions

- Is the longest title survivable? Lever: Set wrapping, min-width: 0, and a longest-case screenshot.
- Did the plan change after the challenge step? Lever: Record the critique-driven revision in the design
                                                plan.
- What evidence would falsify this direction? Lever: Run the named test before defending the direction.
- Which accessory can be removed? Lever: Apply the Chanel rule and remove one decorative element.
- Is the chosen library justified by this brief? Lever: Shortlist three catalog entries and record
                                                 licens
                                                 e,
                                                 a11y,
                                                 and
                                                 bundle
                                                 fit.
