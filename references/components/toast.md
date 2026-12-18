# Toast: Component Deep Dive

The job: confirm a completed background action without hiding the result. Anatomy: message, optional
action link, dismiss, timing policy.

## State matrix

| State | Behavior |
| --- | --- |
| info | Neutral confirmation; auto-dismiss after ~5s. |
| success | Names the object that changed, with a link to it. |
| error | Persists until dismissed; includes retry or explanation. |
| stacked | Queue limited (e.g., 3); older toasts collapse, never cover content. |
| paused | Timer pauses on hover/focus so links are clickable. |

## Keyboard behavior

- Dismiss is a real button in the tab order
- Action link is reachable before auto-dismiss
- Focus is never moved to the toast

## ARIA contract

role=status (polite) for success/info; role=alert only for urgent failures; the toast container is an
aria-live region, not each toast individually.

## Content rules

- State the outcome and the object: 'Payout TX-8841 scheduled'.
- Never the only place a result appears - the view must also change.
- One action max per toast; more means a different pattern.

## Responsive behavior

Bottom edge on mobile above the safe area; width fits content with a max; never covers primary actions.

## Test plan

- [ ] Announced once by a screen reader without focus theft.
- [ ] Action clickable before auto-dismiss; timer pauses on focus.
- [ ] Reduced motion: appear/disappear instantly.

## Failure modes

- Toasts as the only success signal.
- Stacks covering the primary action.
- Auto-dismiss on error messages.
- Focus moved into the toast.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --component notification --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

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
- **Persistent visible labels** - A visible label survives autofill, translation, and error correction.
                                  Verify: Fill the field and re-read
                                  it without focusing. Fails when:
                                  Placeholder-only labeling vanishes
                                  as soon as the user types.

## Anti-patterns to sweep for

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
- **A purple-to-indigo gradient wash** - A trend gradient often replaces a color decision tied to the
                                         subject. Fix: Derive a
                                         palette from real
                                         materials, artifacts,
                                         or semantic states.
                                         Guard: Each hue has a
                                         named job in the
                                         brief.

## Critique questions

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
- Which spacing step groups related content? Lever: Map gaps to the named scale so grouping is
                                             consistent.
