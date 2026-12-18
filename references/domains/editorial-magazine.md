# Editorial Magazine: Domain Guide

A deep dive for an independent digital magazine with long-form reporting. The surface mode is Read; the
job is earn and hold deep reading attention. The audience is readers who arrive for one story and stay
for the voice. Success looks like this: a reader finishes the piece, understands the argument, and
reaches the next-story recommendation.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Read |
| Primary job | earn and hold deep reading attention |
| Audience | readers who arrive for one story and stay for the voice |
| Success condition | a reader finishes the piece, understands the argument, and reaches the next-story recommendation |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **typographic masthead** - The publication's voice is carried by one display treatment used once per
   page. Verify: Remove the logo; the type treatment alone should still say who published this.
2. **argument-first lede** - The standfirst states the piece's claim before any image or decoration.
   Verify: Read only the first three lines; the thesis must be clear.
3. **margin as apparatus** - Pull quotes, captions, and sources live in a real margin, not floating
   boxes. Verify: At desktop width, the margin carries apparatus only - no ads mid-sentence.
4. **quiet recirculation** - Next-story links appear at the natural ending, not as infinite scroll.
   Verify: Reach the end; a deliberate choice of what to read next is offered.

## Color direction

Paper-like neutral background; ink for text; one accent for links and the section marker. Photography
carries color. Dark mode is a warm charcoal, not pure black, with measured contrast on every pair.

## Typography direction

Serif for body at 18-21px with 1.55-1.7 line height; one sans or grotesque for furniture (nav, captions,
labels). Measure 60-70ch. Drop cap only where the house style calls for it.

## Layout concept

Article page: full-bleed opener, then a stable reading column with an optional margin apparatus above
1100px. Below that, apparatus inlines after the referencing paragraph. Sticky share controls collapse to
one button.

```
+------------------------------------------------+
| masthead / section nav                          |
+------------------------------------------------+
| headline + standfirst (the claim)              |
| byline, date, reading time                     |
+-------------------+----------------------------+
| reading column    | margin: captions, quotes,  |
| (60-70ch)         | sources                    |
+-------------------+----------------------------+
| ending: author note + next-story choice        |
+------------------------------------------------+
```

## Motion direction

Only functional: reading progress indicator, image fade on load, share menu disclosure. No parallax, no
scroll-jacking. Reduced motion disables the progress animation.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| rich-text-editor | Authoring side of the same typography | `--component rich-text-editor` |
| accordion | Methodology and correction disclosures | `--component accordion` |
| tabs | Print / web / audio versions of a piece | `--component tabs` |
| newsletter-form | Inline signup at the natural ending | `--component form` |
| data-table | Data journalism tables with sources | `--component data-table` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Reserve headline and image aspect ratios; no layout jump. |
| paywall | Show the standfirst and first paragraphs, then a clear offer. |
| correction | Dated correction note attached to the paragraph it fixes. |
| no-results | Search suggests section pages and the archive. |
| slow-network | Text renders first; images lazy-load with dimensions reserved. |
| archived | Banner with original publication date and update history. |

## Content patterns

- Standfirst states the claim; deck copy never repeats the headline.
- Captions name who and where, with credit lines.
- Sources are linked at the point of claim, not dumped at the end only.
- Bylines carry role (reported by / edited by) where it matters.
- Correction language is plain: what was wrong, what is right, when.
- Related-story modules use editorial judgment, not pure engagement rank.

## Accessibility floor

- Article body is one h1 with logical h2/h3 structure.
- Figure/figcaption pairs; decorative images get empty alt.
- Reading progress has a non-visual equivalent (section list).
- Share controls are labeled buttons, not icon soup.
- Contrast checked for body, captions, and pull quotes in both themes.
- Keyboard players for any audio/video have visible focus.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component rich-text-editor --limit 5
python3 scripts/query_catalog.py --query "newsletter" --limit 5
python3 scripts/query_catalog.py --component accordion --stack react --limit 5
```

## Workflow

1. Ground: name the reader, the section voice, and the claim of the sample piece.
2. Plan: masthead type treatment, argument-first lede, margin apparatus.
3. Challenge: swap test against a generic news template.
4. Build: one article page end to end including correction and paywall states.
5. Critique: 3-second test, long-read scroll at 320px, contrast on captions.
6. Iterate: remove whatever competes with the sentence being read.

## Critique checklist

- [ ] Does the standfirst state the piece's claim?
- [ ] Is the type treatment used once, not everywhere?
- [ ] Does the margin apparatus inline cleanly below 1100px?
- [ ] Is the ending a deliberate next-story choice?
- [ ] Do captions and credits meet contrast in both themes?
- [ ] Are corrections attached to the fixed paragraph?
- [ ] Does reduced motion leave reading uninterrupted?
- [ ] Would a competitor's logo swap fail this page?

## Common failures

- Infinite scroll with no natural ending.
- Three unrelated 'recommended' modules mid-article.
- Parallax hero that fights the headline.
- Caption text below 4.5:1 on photography.
- Share widgets that steal focus on load.

## Copy examples

| Weak | Better |
| --- | --- |
| Breaking!!! | Correction, Dec 18: an earlier version misstated the vote count as 214; it was 241. |
| You may also like | Next in this investigation: How the zoning vote was scheduled |
| Read more | 8 min read - reported from Lucknow |
| Subscribe now | One email each Sunday: the week's three best reads. Unsubscribe anytime. |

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

## Handoff notes

- Ship the article template with correction and paywall states.
- Record the type hierarchy and measure in the design system doc.
- Hand over the caption/credit pattern with the figure component.
- Keep related-story rules (editorial, not pure rank) in the plan.
