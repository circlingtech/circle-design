# Accordion: Component Deep Dive

The job: disclose detail on demand without hiding the primary task. Anatomy: header button, panel,
optional badge, chevron with rotation.

## State matrix

| State | Behavior |
| --- | --- |
| collapsed | Header states what is inside; panel out of the a11y tree. |
| expanded | Panel content is regular document content. |
| single-open | Optional policy: opening one closes siblings (state exposed). |
| loading | Header shows progress; panel reserves height. |

## Keyboard behavior

- Header is a button: Enter/Space toggles
- Tab moves between headers only (panels are not in the tab order when collapsed)
- Optional arrow keys between headers if using the accordion pattern

## ARIA contract

Button carries aria-expanded and aria-controls; the panel is labelled by the header. Native
<details>/<summary> is the first choice when styling allows.

## Content rules

- Header labels are questions or tasks: 'How do refunds work?'.
- Expanded by default only for the content most readers need.
- Never accordion away required information (fees, eligibility).

## Responsive behavior

Full-width headers; generous hit area (44px+); chevron rotates under reduced motion as an instant swap.

## Test plan

- [ ] Toggle by keyboard; aria-expanded updates.
- [ ] Collapsed content is not reachable by Tab (or is, if intentionally in flow - be consistent).
- [ ] 320px: longest header wraps without clipping.

## Failure modes

- Accordion wrapping the entire page's primary content.
- Headers as divs with click handlers.
- Multiple panels open with no exposed state.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --component accordion --limit 5
```

## Definition of done

- [ ] Every row of the state matrix renders with real copy.
- [ ] The keyboard path in this document completes without a mouse.
- [ ] The ARIA contract matches the rendered accessibility tree.
- [ ] 320px and 200% zoom keep every action reachable.
- [ ] Reduced motion leaves every state change understandable.

## Patterns to apply here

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
- **State change, not just a toast** - Completion should alter the interface, not merely announce
                                       itself. Verify: Finish the
                                       primary action and observe
                                       the resulting object or
                                       status. Fails when: A
                                       toast disappears and the
                                       user cannot tell what
                                       changed.

## Anti-patterns to sweep for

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
- **Glassmorphism on every panel** - Transparency reduces contrast and makes elevation inconsistent.
                                     Fix: Use opaque surfaces with
                                     one elevation language. Guard:
                                     Text remains legible over
                                     every approved background.

## Critique questions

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
- Is the primary action unique in this view? Lever: Demote competing actions and keep one clear next
                                             step.
