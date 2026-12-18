# Critique Prompts

Review your own output like a stranger seeing it for the first time. Each prompt is written to be copied
as-is; replace the braces with the brief's specifics.

## Three-second test

Look at the first viewport for three seconds. Write what you think this is, what you can do, and what
you'd do next - then compare with the brief's intent and list the gaps.

## Squint hierarchy

Blur the view. List the first, second, and third things you notice. If the order does not match the
content's priority, name the specific change that fixes it.

## Stranger pass

Write five questions a stranger would ask while scanning. Answer each from what is on the screen alone.
Every 'it depends' is a design failure - locate it.

## Chanel rule

List every decorative element. Remove the one that serves the brief least. Describe the result in one
sentence and decide whether to keep the removal.

## State sweep

For each interactive element, list its default, hover, focus, active, disabled, loading, error, and
empty states as shipped. Mark every gap as a defect.

## Floor audit

Verify the quality floor: 320px, 200% zoom, focus visible, reduced motion, contrast pairs, 44px targets,
real content. Report pass/fail per item with evidence.

## Expected output

A critique note: what a stranger saw, hierarchy order, unanswered questions, removed accessories, state
gaps, and floor results - each with a concrete fix.

## Usage rules

- Run one prompt per pass; do not blend two prompts into one vague request.
- Keep the output as a dated note in the workspace so the next pass can see what was tried.
- If an answer could apply to any project, it is not specific enough - re-run with the subject's
  artifacts in view.

## Patterns to apply here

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
- **Visible focus everywhere** - Keyboard users need a persistent answer to where am I. Verify: Tab
                                 across every surface, including media
                                 and dark sections. Fails when:
                                 outline:none removes the only visible
                                 focus cue.
- **Aligned attribute rows** - Aligned rows make attributes and tradeoffs inspectable. Verify: Ask a
                               reader to find one attribute across all
                               options. Fails when: Three cards repeat
                               the same prose and hide the differences.

## Anti-patterns to sweep for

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
- **A signature copied from a trend list** - A borrowed signature makes the work generic despite polish.
                                             Fix: Derive
                                             one memorable
                                             decision from
                                             the subject's
                                             artifacts or
                                             constraints.
                                             Guard: The
                                             swap test
                                             fails for a
                                             competitor.
- **Three equal feature cards as the whole argument** - Equal cards flatten cause, consequence, and
                                                        p
                                                        r
                                                        o
                                                        o
                                                        f
                                                        i
                                                        n
                                                        t
                                                        o
                                                        i
                                                        n
                                                        t
                                                        e
                                                        r
                                                        c
                                                        h
                                                        a
                                                        n
                                                        g
                                                        e
                                                        a
                                                        b
                                                        l
                                                        e
                                                        c
                                                        l
                                                        a
                                                        i
                                                        m
                                                        s
                                                        .
                                                        F
                                                        i
                                                        x
                                                        :
                                                        S
                                                        e
                                                        q
                                                        u
                                                        e
                                                        n
                                                        c
                                                        e
                                                        t
                                                        h
                                                        e
                                                        a
                                                        r
                                                        g
                                                        u
                                                        m
                                                        e
                                                        n
                                                        t
                                                        :
                                                        m
                                                        e
                                                        c
                                                        h
                                                        a
                                                        n
                                                        i
                                                        s
                                                        m
                                                        ,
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
                                                        ,
                                                        e
                                                        v
                                                        i
                                                        d
                                                        e
                                                        n
                                                        c
                                                        e
                                                        ,
                                                        t
                                                        h
                                                        e
                                                        n
                                                        a
                                                        c
                                                        t
                                                        i
                                                        o
                                                        n
                                                        .
                                                        G
                                                        u
                                                        a
                                                        r
                                                        d
                                                        :
                                                        A
                                                        r
                                                        e
                                                        a
                                                        d
                                                        e
                                                        r
                                                        c
                                                        a
                                                        n
                                                        e
                                                        x
                                                        p
                                                        l
                                                        a
                                                        i
                                                        n
                                                        w
                                                        h
                                                        y
                                                        o
                                                        n
                                                        e
                                                        p
                                                        o
                                                        i
                                                        n
                                                        t
                                                        f
                                                        o
                                                        l
                                                        l
                                                        o
                                                        w
                                                        s
                                                        a
                                                        n
                                                        o
                                                        t
                                                        h
                                                        e
                                                        r
                                                        .

## Critique questions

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
- Where is the accent doing a second job? Lever: Reclaim scarcity by removing the nonessential accent
                                          use.
- Which border encodes meaning? Lever: Name the state the border represents or remove it as decoration.
