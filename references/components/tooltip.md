# Tooltip: Component Deep Dive

The job: explain a control's purpose without becoming its only label. Anatomy: trigger, popover,
optional shortcut hint.

## State matrix

| State | Behavior |
| --- | --- |
| closed | Trigger carries an accessible name independently. |
| hover | Shows after a short delay (~300-500ms). |
| focus | Shows immediately on keyboard focus. |
| dismissed | Escape hides it; it does not reappear until blur/refocus. |

## Keyboard behavior

- Shown on focus, hidden on blur
- Escape dismisses while focus remains
- Never contains the only interactive content

## ARIA contract

The trigger has its own accessible name (aria-label or visible text); the tooltip is aria-describedby.
Never aria-label on the trigger pointing at the tooltip as its name.

## Content rules

- One sentence; it explains, it does not market.
- Icons get a name in the tooltip AND an accessible name - both, always.
- Do not put essential instructions here; they belong inline.

## Responsive behavior

Repositions to stay on screen; on touch, shows on tap of an info affordance, not on every tap of the
control.

## Test plan

- [ ] Keyboard focus shows it; Escape dismisses it.
- [ ] Screen reader reads the trigger name, then the description.
- [ ] No tooltip content is required to complete the task.

## Failure modes

- Using title attribute as the accessible name.
- Tooltips that appear only on hover (no keyboard path).
- Multi-paragraph tooltips containing links.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --query tooltip --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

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
- **Logical DOM order** - DOM order is the interaction order for keyboard and assistive technology.
                          Verify: Tab through the primary task without using a
                          mouse. Fails when: Visual reordering sends focus to
                          an unrelated control.

## Anti-patterns to sweep for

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
- **Five shadow recipes in one page** - Multiple shadows make elevation impossible to interpret. Fix:
                                        Define one or two
                                        elevation steps tied to
                                        real layers. Guard: A
                                        user can tell what is
                                        above what.

## Critique questions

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
- What is the one thing a stranger understands in three seconds? Lever: Rewrite the first viewport around one
                                                                 s
                                                                 u
                                                                 b
                                                                 j
                                                                 e
                                                                 c
                                                                 t
                                                                 a
                                                                 n
                                                                 d
                                                                 o
                                                                 n
                                                                 e
                                                                 a
                                                                 c
                                                                 t
                                                                 i
                                                                 o
                                                                 n
                                                                 .
