# Documentation Site: End-to-End Playbook

Surface mode: Read. The outcome this playbook drives: a reader finds a working answer and leaves without
a ticket. Work the phases in order; do not skip the challenge step because the plan feels good.

## Ground

1. List the top ten questions support actually receives.
2. Identify the reader's moment: mid-task, mid-error, scanning.
3. Collect the version matrix: what is current, what is legacy, what is next.

## Plan

1. Answer-first article template; three-column shell (nav, article, TOC).
2. Version banner, last-verified date, prerequisites above the first command.
3. Type: UI face + mono; measure 65-75ch; headings mirror the TOC outline.
4. Signature: the answer-first layout or the persistent map - one of them.

## Challenge

1. Similar-prompt test against the default docs template.
2. Snippet audit: every block runs as shown in a clean environment.
3. Dead-link audit: prev/next, in-page anchors, cross-references.

## Build

1. One complete article end to end, including 404, outdated, and offline states.
2. Search with an empty state that offers rephrasing and a starting page.
3. Quality floor: skip link, heading order, scrollable code regions, focus under sticky header.

## Critique

1. Task-completion walk with a first-time reader.
2. Copy/paste every snippet; verify expected output.
3. Keyboard: skip link, search combobox, TOC current section.
4. 320px: code blocks scroll inside themselves, never the page.

## Handoff

- Ship the article template with its states as a component.
- Keep the snippet inventory in the repo for CI.
- Hand over the search index format with the UI.

## Playbook critique

- [ ] Did the plan change after the challenge step? Record what changed.
- [ ] Is the signature visible in the first viewport of the built result?
- [ ] Did every phase produce an artifact (note, sketch, screenshot, or test)?
- [ ] Does the result survive the swap test against a competitor?
- [ ] Is the smallest next fix identified before handoff?

## Patterns to apply here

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
- **A clear ending to the page** - A clear ending gives the visitor a decision point. Verify: Reach the
                                   end and find a conclusion,
                                   summary, or next action. Fails
                                   when: The page just keeps
                                   generating sections with no close.

## Anti-patterns to sweep for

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
- **Three font families for no reason** - Extra faces add requests and dilute voice. Fix: Choose one
                                          text face and, only
                                          if needed, one
                                          display or mono
                                          face. Guard: Each
                                          family has a
                                          specific job and
                                          fallback.

## Critique questions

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
- Which element owns the viewport? Lever: Reduce competing accents until one region wins the squint
                                   test.
