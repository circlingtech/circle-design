# Design System: End-to-End Playbook

Surface mode: Operate. The outcome this playbook drives: a team ships consistent UI from shared tokens,
primitives, and rules. Work the phases in order; do not skip the challenge step because the plan feels
good.

## Ground

1. Inventory what exists: colors in use, one-off spacing, duplicate components.
2. Name the consumers: which teams, which frameworks, which products.
3. Collect the failures consistency should prevent (the real mandate).

## Plan

1. Token layers: primitive -> semantic -> component; components consume semantic only.
2. Primitives: button, input, field, dialog, table, toast - each with a full state matrix.
3. Documentation template: purpose, anatomy, states, a11y, do/don't, code.
4. Signature: one - either the naming discipline or the theming model; not both at once.

## Challenge

1. Default-dependency test: every library choice recorded with license and a11y notes.
2. Adoption test: can a new engineer build a form without reading the source?
3. Escape-hatch audit: private overrides are bugs, not features.

## Build

1. Tokens as CSS custom properties; themes swap values, not names.
2. Each primitive ships with keyboard tests and contrast pairs in CI.
3. Quality floor applied to the system itself: focus, contrast, reduced motion, 320px.

## Critique

1. Build one real screen from the system with no private CSS.
2. Theme swap test: light to dark with zero component edits.
3. Screen-reader pass over every primitive's states.
4. Version the system; record breaking changes with migration notes.

## Handoff

- Publish the token JSON and the component contract together.
- Keep the contribution guide and the deprecation policy in the repo.
- Run the validator and the accessibility suite on every release.

## Playbook critique

- [ ] Did the plan change after the challenge step? Record what changed.
- [ ] Is the signature visible in the first viewport of the built result?
- [ ] Did every phase produce an artifact (note, sketch, screenshot, or test)?
- [ ] Does the result survive the swap test against a competitor?
- [ ] Is the smallest next fix identified before handoff?

## Patterns to apply here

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
- **Bounded line length** - A bounded measure keeps long-form reading comfortable. Verify: Measure the
                            body column at the widest supported width. Fails
                            when: A paragraph spans the full 1600px
                            viewport.
- **Reflow at 320 pixels** - A narrow CSS width exposes overflow, hidden actions, and weak hierarchy.
                             Verify: Screenshot at 320px, 200% zoom, and
                             with a long unbroken string. Fails when: The
                             primary action moves offscreen or text is
                             clipped.

## Anti-patterns to sweep for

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
- **Decorative numbers with no sequence** - Numbers imply measurement but supply no scale, source, or
                                            order. Fix: Use
                                            real values with
                                            units and
                                            sources or
                                            replace with a
                                            structural
                                            index. Guard: A
                                            reader can tell
                                            what the numbers
                                            mean.
- **A carousel that hides the primary action** - Auto-advancing content buries the decision and fights
                                                 keyboa
                                                 rd
                                                 focus.
                                                 Fix:
                                                 Use a 
                                                 static
                                                 , orde
                                                 red pr
                                                 esenta
                                                 tion
                                                 with
                                                 one vi
                                                 sible 
                                                 action
                                                 .
                                                 Guard:
                                                 The
                                                 action
                                                 is pre
                                                 sent w
                                                 ithout
                                                 waitin
                                                 g or g
                                                 uessin
                                                 g.

## Critique questions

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
- Which number needs a source? Lever: Add source, unit, and time window or delete the number.
- Which label uses system vocabulary instead of user vocabulary? Lever: Rewrite it with the user's noun and a
                                                                 c
                                                                 o
                                                                 n
                                                                 c
                                                                 r
                                                                 e
                                                                 t
                                                                 e
                                                                 v
                                                                 e
                                                                 r
                                                                 b
                                                                 .
