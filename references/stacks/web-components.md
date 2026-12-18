# Web Components: Stack Guide

Implementation guidance for Web Components. The job: framework-agnostic widgets with encapsulated styles
and honest semantics. Choose this stack when: design systems serving multiple frameworks, or embeddable
widgets on third-party pages.

## Principles

- Custom elements extend HTML; Shadow DOM encapsulates styles, never accessibility.
- Attributes are the public API - document them like any interface.
- Slots keep content in the light DOM so the page's typography applies.
- Forms, labels, and validation integrate with the platform, not around it.

## Token and theme strategy

| Concern | Approach |
| --- | --- |
| Theming | CSS custom properties pierce Shadow DOM by design - define them on the host page. |
| Spacing | Inherit the page scale through custom properties; do not hard-code inside shadows. |
| Motion | Shared duration/easing properties consumed inside the shadow root. |
| Breakpoints | Container queries inside the component; the host page owns the shell. |

## Forms and validation

- Use ElementInternals (formAssociated) so custom inputs participate in native forms.
- Labels connect via the label element and internals labels - test with the platform validator.

## Accessibility integration

- ARIA attributes pass through slots; the component adds only what it owns.
- Focus is visible inside shadow roots via :focus-visible in the component stylesheet.
- Test each component with a screen reader in at least one browser.

## Motion

- Component-level transitions only; respect the page's reduced-motion preference via media query inside
  the shadow.

## Testing expectations

- Test in at least two host frameworks plus plain HTML.
- Platform-based tests: form participation, focus, and keyboard.

## Known gotchas

- Styles that cannot be themed because custom properties were not designed in.
- Shadow DOM used to hide inaccessible markup instead of encapsulating styles.
- Custom events without composed:true failing to cross boundaries.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --stack web-components --limit 5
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
