# Command Palette: Component Deep Dive

The job: jump anywhere or run anything from the keyboard in one step. Anatomy: input, result list, group
labels, selected row, empty state, hint footer.

## State matrix

| State | Behavior |
| --- | --- |
| closed | Not rendered; focus history preserved. |
| open-empty | Shows recent or suggested commands, not a blank list. |
| results | One row preselected; aria-activedescendant tracks the active row. |
| no-results | Suggests a reformulation or the browse path. |
| executing | Row shows progress; Enter does not double-fire. |
| permission-denied | Explains the missing role and where to request it. |

## Keyboard behavior

- Cmd/Ctrl+K opens from anywhere
- Arrows move the active row
- Enter runs; Escape closes and restores focus
- Tab is trapped inside the palette

## ARIA contract

Combobox pattern: aria-expanded, aria-controls, aria-activedescendant on the input; results are a
listbox; groups are labelled.

## Content rules

- Rows state action and object: 'Create invoice - Northwind'.
- Destructive rows are visually and textually distinct and confirm on run.
- Show the shortcut hint right-aligned in a stable column.

## Responsive behavior

Full-width sheet on mobile with the input pinned; result rows at least 44px.

## Test plan

- [ ] Open, type, arrow, Enter - full run by keyboard.
- [ ] Focus returns to the invoking element on close.
- [ ] No-results and permission states screenshot at 320px.

## Failure modes

- Focus not restored on close.
- Results announced entirely on every keystroke (no debounce, no count).
- Destructive commands indistinguishable from safe ones.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --component command-palette --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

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
- **Structure over ornament** - Rows, rules, sequence, and grouping can carry information without extra
                                ornament. Verify: Remove decorative
                                chrome and see whether the content
                                relationships remain clear. Fails when:
                                Everything is a card, so comparison and
                                hierarchy disappear.

## Anti-patterns to sweep for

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
- **A centered hero with two buttons by default** - The default layout avoids deciding what the product
                                                    a
                                                    c
                                                    t
                                                    u
                                                    a
                                                    l
                                                    l
                                                    y
                                                    d
                                                    o
                                                    e
                                                    s
                                                    .
                                                    F
                                                    i
                                                    x
                                                    :
                                                    L
                                                    e
                                                    t
                                                    t
                                                    h
                                                    e
                                                    p
                                                    r
                                                    o
                                                    d
                                                    u
                                                    c
                                                    t
                                                    m
                                                    e
                                                    c
                                                    h
                                                    a
                                                    n
                                                    i
                                                    s
                                                    m
                                                    d
                                                    e
                                                    t
                                                    e
                                                    r
                                                    m
                                                    i
                                                    n
                                                    e
                                                    t
                                                    h
                                                    e
                                                    f
                                                    i
                                                    r
                                                    s
                                                    t
                                                    v
                                                    i
                                                    e
                                                    w
                                                    p
                                                    o
                                                    r
                                                    t
                                                    .
                                                    G
                                                    u
                                                    a
                                                    r
                                                    d
                                                    :
                                                    A
                                                    s
                                                    t
                                                    r
                                                    a
                                                    n
                                                    g
                                                    e
                                                    r
                                                    c
                                                    a
                                                    n
                                                    n
                                                    a
                                                    m
                                                    e
                                                    t
                                                    h
                                                    e
                                                    p
                                                    r
                                                    o
                                                    d
                                                    u
                                                    c
                                                    t
                                                    '
                                                    s
                                                    j
                                                    o
                                                    b
                                                    i
                                                    n
                                                    t
                                                    h
                                                    r
                                                    e
                                                    e
                                                    s
                                                    e
                                                    c
                                                    o
                                                    n
                                                    d
                                                    s
                                                    .

## Critique questions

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
- Would this still fit a competitor after a logo swap? Lever: Change the signature, structure, or
                                                       d
                                                       o
                                                       m
                                                       a
                                                       i
                                                       n
                                                       -
                                                       s
                                                       p
                                                       e
                                                       c
                                                       i
                                                       f
                                                       i
                                                       c
                                                       a
                                                       r
                                                       t
                                                       i
                                                       f
                                                       a
                                                       c
                                                       t
                                                       .
