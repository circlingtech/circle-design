# Select / Combobox: Component Deep Dive

The job: choose one value from a list with search when the list is long. Anatomy: label, control,
listbox, options, optional group headers, selected value, clear.

## State matrix

| State | Behavior |
| --- | --- |
| closed | Selected value visible; caret indicates disclosure. |
| open | Listbox positioned without clipping; active option aria-activedescendant. |
| searching | Results update politely; count announced. |
| empty | No matches message with a way to clear the filter. |
| disabled | Reason available; not focusable but described in context. |
| error | Field error below with aria-describedby; value preserved. |

## Keyboard behavior

- Enter/Space or ArrowDown opens
- Arrows move the active option
- Enter selects; Escape closes and restores the previous value
- Type-ahead filters for native selects

## ARIA contract

Native <select> first; custom listbox follows the combobox pattern with aria-expanded, aria-controls,
and aria-activedescendant.

## Content rules

- Options use full, unambiguous labels; abbreviations are expanded in the panel.
- Selected value is never placeholder text.
- Counts shown for filtered results: '12 of 480'.

## Responsive behavior

Full-width on mobile with a bottom sheet pattern; option rows at least 44px for touch.

## Test plan

- [ ] Keyboard-only selection including type-ahead.
- [ ] Screen reader announces expansion, active option, and selection.
- [ ] Long option labels wrap without clipping at 320px.

## Failure modes

- Custom div dropdowns with no keyboard support.
- Placeholder used as the only label.
- Listbox clipped by overflow containers.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --component select --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

- **Reduced motion as a design** - The non-animated version must still explain the state change. Verify:
                                   Enable reduced motion and repeat
                                   the primary interaction. Fails
                                   when: Only durations shrink;
                                   transforms, parallax, and autoplay
                                   remain.
- **Native elements first** - Native elements supply behavior, focus, and accessibility for free.
                              Verify: Inspect the rendered element before
                              adding roles or attributes. Fails when: A
                              div with role=button reimplements keyboard
                              behavior badly.
- **One icon drawing system** - A consistent drawing system keeps small controls legible as a family.
                                Verify: Place all icons at 16px and
                                compare terminals, corners, and optical
                                weight. Fails when: Mixed filled and
                                outline icons make equal actions look
                                unequal.
- **Tabular numerals for data** - Fixed-width digits let values align and changes stay readable. Verify:
                                  Replace 1 with 10,000 and compare
                                  the column edge. Fails when: A live
                                  counter shifts the row on every
                                  update.
- **Semantic color naming** - Naming colors after their role and subject keeps choices intentional.
                              Verify: Explain each hue from the brief, not
                              from a trend list. Fails when: Every project
                              starts with the same purple gradient.

## Anti-patterns to sweep for

- **Disabled submit as the only validation** - Users cannot discover what is wrong or recover. Fix: Keep
                                               submit
                                               available,
                                               validate
                                               at a
                                               sensible
                                               moment,
                                               and
                                               explain
                                               errors.
                                               Guard:
                                               Keyboard
                                               and
                                               screen-
                                               reader
                                               users get
                                               the same
                                               error
                                               detail.
- **Arbitrary Tailwind values everywhere** - One-off values erode the token system and make themes
                                             brittle. Fix:
                                             Promote
                                             repeated
                                             values to
                                             semantic
                                             tokens or a
                                             small scale.
                                             Guard: A theme
                                             swap changes
                                             roles, not
                                             hundreds of
                                             classes.
- **Unlabeled icon-only buttons** - The control's purpose is invisible to assistive technology and often
                                    to sighted users. Fix: Add an
                                    accessible name and consider a
                                    visible label for high-risk
                                    actions. Guard: A screen reader
                                    says what the control does.
- **A chart with a rainbow and no lightness discipline** - Many hues without an ordering cue make
                                                           c
                                                           o
                                                           m
                                                           p
                                                           a
                                                           r
                                                           i
                                                           s
                                                           o
                                                           n
                                                           h
                                                           a
                                                           r
                                                           d
                                                           e
                                                           r
                                                           .
                                                           F
                                                           i
                                                           x
                                                           :
                                                           U
                                                           s
                                                           e
                                                           l
                                                           i
                                                           g
                                                           h
                                                           t
                                                           n
                                                           e
                                                           s
                                                           s
                                                           ,
                                                           o
                                                           n
                                                           e
                                                           a
                                                           c
                                                           c
                                                           e
                                                           n
                                                           t
                                                           ,
                                                           d
                                                           i
                                                           r
                                                           e
                                                           c
                                                           t
                                                           l
                                                           a
                                                           b
                                                           e
                                                           l
                                                           s
                                                           ,
                                                           a
                                                           n
                                                           d
                                                           a
                                                           t
                                                           a
                                                           b
                                                           l
                                                           e
                                                           f
                                                           a
                                                           l
                                                           l
                                                           b
                                                           a
                                                           c
                                                           k
                                                           .
                                                           G
                                                           u
                                                           a
                                                           r
                                                           d
                                                           :
                                                           A
                                                           g
                                                           r
                                                           a
                                                           y
                                                           s
                                                           c
                                                           a
                                                           l
                                                           e
                                                           p
                                                           r
                                                           i
                                                           n
                                                           t
                                                           s
                                                           t
                                                           i
                                                           l
                                                           l
                                                           r
                                                           e
                                                           v
                                                           e
                                                           a
                                                           l
                                                           s
                                                           t
                                                           h
                                                           e
                                                           t
                                                           r
                                                           e
                                                           n
                                                           d
                                                           .
- **A table forced into horizontal scroll on mobile** - Hidden columns destroy comparison and often hide
                                                        t
                                                        h
                                                        e
                                                        p
                                                        r
                                                        i
                                                        m
                                                        a
                                                        r
                                                        y
                                                        a
                                                        c
                                                        t
                                                        i
                                                        o
                                                        n
                                                        .
                                                        F
                                                        i
                                                        x
                                                        :
                                                        C
                                                        h
                                                        o
                                                        o
                                                        s
                                                        e
                                                        k
                                                        e
                                                        y
                                                        c
                                                        o
                                                        l
                                                        u
                                                        m
                                                        n
                                                        s
                                                        ,
                                                        r
                                                        e
                                                        f
                                                        l
                                                        o
                                                        w
                                                        r
                                                        o
                                                        w
                                                        s
                                                        ,
                                                        o
                                                        r
                                                        p
                                                        r
                                                        o
                                                        v
                                                        i
                                                        d
                                                        e
                                                        a
                                                        d
                                                        e
                                                        l
                                                        i
                                                        b
                                                        e
                                                        r
                                                        a
                                                        t
                                                        e
                                                        d
                                                        e
                                                        t
                                                        a
                                                        i
                                                        l
                                                        v
                                                        i
                                                        e
                                                        w
                                                        .
                                                        G
                                                        u
                                                        a
                                                        r
                                                        d
                                                        :
                                                        T
                                                        h
                                                        e
                                                        t
                                                        a
                                                        s
                                                        k
                                                        c
                                                        a
                                                        n
                                                        b
                                                        e
                                                        c
                                                        o
                                                        m
                                                        p
                                                        l
                                                        e
                                                        t
                                                        e
                                                        d
                                                        a
                                                        t
                                                        3
                                                        2
                                                        0
                                                        p
                                                        x
                                                        .

## Critique questions

- Does every error explain recovery? Lever: Rewrite errors with cause, preserved data, and one next
                                     step.
- Is focus visible on every control? Lever: Add a high-contrast :focus-visible style and re-run the
                                     keyboard walk.
- What happens at 320px and 200% zoom? Lever: Reflow the failing region and remove clipped or hidden
                                       actions.
- Is motion explaining a change or decorating one? Lever: Delete decorative transitions and keep one
                                                   st
                                                   at
                                                   e-
                                                   ex
                                                   pl
                                                   ai
                                                   ni
                                                   ng
                                                   mo
                                                   ti
                                                   on
                                                   .
- What did reduced motion remove? Lever: Remove transforms and autoplay rather than shortening duration.
