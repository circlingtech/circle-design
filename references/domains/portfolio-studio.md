# Portfolio / Studio Site: Domain Guide

A deep dive for a design studio's portfolio of client work. The surface mode is Persuade; the job is
prove the studio's judgment, not just its output. The audience is prospective clients scanning for fit
and rigor. Success looks like this: a visitor can name the studio's specialty and the decision-making
behind one project within a minute.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Persuade |
| Primary job | prove the studio's judgment, not just its output |
| Audience | prospective clients scanning for fit and rigor |
| Success condition | a visitor can name the studio's specialty and the decision-making behind one project within a minute |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **artifact-first grid** - Work leads with real artifacts at generous size; metadata sits beneath,
   quiet. Verify: Squint at the index; the work, not the chrome, should own the grid.
2. **decision annotations** - Case studies annotate the choice made and the alternative rejected.
   Verify: Read one case study; the 'why' is as visible as the 'what'.
3. **one signature transition** - A single shared-element move connects index to case study. Verify:
   With reduced motion on, navigation is instant and still clear.
4. **voice in the margins** - Studio principles appear as short margin notes, not a manifesto page.
   Verify: A visitor can quote one principle after a single scroll.

## Color direction

Gallery-neutral background so project imagery carries all color. One accent for links and the active
filter. Project-specific palettes live inside case studies only.

## Typography direction

One display treatment for project titles, one UI face for everything else. Captions are small but >=
4.5:1. Titles wrap without clipping at 320px.

## Layout concept

Index: two-column artifact grid on desktop, single column on mobile, with filters as a quiet toolbar.
Case study: full-bleed opener, then a stable narrative column with image breakouts. Contact is one
scroll away from anywhere.

```
+------------------------------------------------+
| studio name            work / about / contact  |
+------------------------------------------------+
| filter toolbar (quiet)                         |
+----------------------+-------------------------+
| artifact        meta | artifact           meta |
| artifact        meta | artifact           meta |
+----------------------+-------------------------+
| case study: opener, narrative column, breakout |
+------------------------------------------------+
```

## Motion direction

One shared-element transition index to case study; image reveal on scroll is opacity-only. Filter
changes reflow without animation. Reduced motion makes navigation instant.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| tabs | Work filters by discipline | `--component tabs` |
| dialog | Lightbox for artifact detail | `--component dialog` |
| accordion | Services and engagement details | `--component accordion` |
| form | Project inquiry with budget range | `--component form` |
| command-palette | Jump to project or discipline | `--component command-palette` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Reserve artifact aspect ratios; titles render first. |
| filter-empty | Explain the filter combination and offer to clear it. |
| case-study-missing | Honest placeholder with expected publication, not a 404. |
| inquiry-sent | Confirmation restates what was sent and the reply window. |
| image-error | Project title and meta still render with a neutral placeholder. |
| offline | Cached index with a stale marker and working case-study text. |

## Content patterns

- Project titles name the client and the outcome, not a mood.
- Each case study states the constraint that made the work interesting.
- Metrics carry source and window; no invented percentages.
- Services copy describes engagements, not adjectives.
- Contact states response time and fit criteria honestly.
- Captions credit collaborators where credit is due.

## Accessibility floor

- Filter toolbar is a labeled group with aria-pressed states.
- Grid items are links with descriptive accessible names.
- Lightbox traps focus, closes on Escape, and restores focus.
- Decorative motion respects prefers-reduced-motion.
- All imagery has meaningful alt or empty alt when decorative.
- Contact form errors are linked and announced.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component dialog --stack react --limit 5
python3 scripts/query_catalog.py --query "masonry" --limit 5
python3 scripts/query_catalog.py --component form --stack react --limit 5
```

## Workflow

1. Ground: name the studio's specialty and the skepticism of the visitor.
2. Plan: artifact-first grid, decision annotations, one signature transition.
3. Challenge: similar-prompt test against five other studio sites.
4. Build: index plus one full case study including filter-empty and lightbox states.
5. Critique: 3-second specialty test, 320px grid, keyboard lightbox walk.
6. Iterate: strengthen the one decision that makes the studio recognizable.

## Critique checklist

- [ ] Can a stranger name the specialty in three seconds?
- [ ] Does every case study show the decision, not just the deliverable?
- [ ] Is there exactly one signature transition?
- [ ] Do filters expose their state to assistive tech?
- [ ] Does the lightbox restore focus on close?
- [ ] Are project images' aspect ratios reserved (no CLS)?
- [ ] Is contact reachable from every page in one action?
- [ ] Would a competitor's logo swap fail this site?

## Common failures

- A grid of identical thumbnails with no hierarchy.
- Case studies that only show final renders.
- Three competing hover treatments across the grid.
- Muted gray captions below 4.5:1.
- A contact page that is a dead end instead of a form.

## Copy examples

| Weak | Better |
| --- | --- |
| We craft beautiful experiences | We design checkout systems for grocery retailers - see 3 rebuilds |
| Learn more | Read the case study: cutting checkout abandonment by redesigning address entry |
| Get in touch | New projects: reply within 2 business days. Fit: product teams of 5-50. |
| Coming soon | Case study publishing Jan 2027 - the product ships in Q4. |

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

## Handoff notes

- Ship index and one case study as the reference implementation.
- Record the signature transition spec with its reduced-motion fallback.
- Hand over the filter state model with the toolbar component.
- Keep collaborator credits in the content model, not hardcoded.
