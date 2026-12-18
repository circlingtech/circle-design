# Svelte: Stack Guide

Implementation guidance for Svelte. The job: compiled simplicity where the framework cost approaches
zero. Choose this stack when: lightweight apps and sites that want rich interaction with minimal
runtime.

## Principles

- Let the compiler handle reactivity; keep derived values as reactive statements.
- Actions encapsulate focus, outside-click, and media-query integration.
- Styles stay scoped; tokens stay global on :root.
- Transitions and animations are declared with reduced-motion branches built in.

## Token and theme strategy

| Concern | Approach |
| --- | --- |
| Theming | Global token file imported in the layout; scoped styles consume the vars. |
| Spacing | Scale tokens only; no component-local magic numbers. |
| Motion | transition: and animate: gated by the motion media query. |
| Breakpoints | Container queries in styles; stores only for behavior changes. |

## Forms and validation

- bind:value on native inputs with clear error slots.
- Submit handlers keep the native form semantics and novalidate only when custom messages render.

## Accessibility integration

- Focus management via actions reused across dialogs and menus.
- Announce route and status changes through a single store.
- Scoped styles never remove outlines without :focus-visible replacements.

## Motion

- Use transitions for one orchestrated moment; disable via the shared media query.
- Prefer transform/opacity; avoid animating layout properties.

## Testing expectations

- Testing Library-style queries against roles.
- Keyboard-path tests for each interactive primitive.

## Known gotchas

- Reactivity statements depending on values they also assign - split them.
- Hydration mismatches from browser-only reads in onMount.
- Store subscriptions leaking - tidy up in component teardown.

## Catalog entry point

```bash
python3 scripts/query_catalog.py --stack svelte --limit 5
```

## Stack-specific critique

- [ ] Does any component bypass the semantic token layer with a raw value?
- [ ] Is focus management centralized and tested by keyboard?
- [ ] Does reduced motion disable transforms, autoplay, and scroll timelines?
- [ ] Are the gotchas above searched for in this codebase before review?
- [ ] Would the swap test fail for a competitor using this same stack setup?

## Patterns to apply here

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
- **Wireframes before CSS** - A cheap sketch exposes hierarchy and content stress before CSS locks it
                              in. Verify: Compare two wireframes against
                              the primary job and longest content case.
                              Fails when: The first layout idea is
                              implemented without a counter-proposal.
- **Content-driven breakpoints** - A breakpoint should fire when the content fails, not at a device
                                   cliche. Verify: Resize slowly and
                                   record the exact width where line
                                   length or alignment breaks. Fails
                                   when: Three media queries are
                                   copied from a framework with no
                                   observed failure.
- **Designed empty states** - Zero data is the first real experience for many users. Verify: Load a
                              fresh account and read the first-run screen
                              without explanation. Fails when: The
                              workspace shows a blank rectangle and a
                              generic illustration.

## Anti-patterns to sweep for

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
- **Fake browser chrome as decoration** - It presents an illustration as evidence without a real
                                          artifact. Fix: Show
                                          a real, captioned
                                          product screenshot
                                          or an honest
                                          diagram. Guard: The
                                          visual can be traced
                                          to a shipped or
                                          specified behavior.
- **Sticky header, sticky sidebar, and sticky CTA together** - Competing fixed layers steal space from the
                                                               c
                                                               o
                                                               n
                                                               t
                                                               e
                                                               n
                                                               t
                                                               .
                                                               F
                                                               i
                                                               x
                                                               :
                                                               K
                                                               e
                                                               e
                                                               p
                                                               a
                                                               t
                                                               m
                                                               o
                                                               s
                                                               t
                                                               o
                                                               n
                                                               e
                                                               p
                                                               e
                                                               r
                                                               s
                                                               i
                                                               s
                                                               t
                                                               e
                                                               n
                                                               t
                                                               n
                                                               a
                                                               v
                                                               i
                                                               g
                                                               a
                                                               t
                                                               i
                                                               o
                                                               n
                                                               a
                                                               i
                                                               d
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
                                                               p
                                                               r
                                                               i
                                                               m
                                                               a
                                                               r
                                                               y
                                                               c
                                                               o
                                                               n
                                                               t
                                                               e
                                                               n
                                                               t
                                                               s
                                                               t
                                                               i
                                                               l
                                                               l
                                                               f
                                                               i
                                                               t
                                                               s
                                                               a
                                                               t
                                                               3
                                                               2
                                                               0
                                                               p
                                                               x
                                                               a
                                                               n
                                                               d
                                                               2
                                                               0
                                                               0
                                                               %
                                                               z
                                                               o
                                                               o
                                                               m
                                                               .
- **A modal for a lightweight menu** - A modal interrupts the task for a few links. Fix: Use an inline
                                       disclosure, navigation
                                       region, or non-modal
                                       popover. Guard: Focus and
                                       context are not trapped
                                       unnecessarily.

## Critique questions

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
- Which choice came from the subject's world? Lever: Replace a decorative cue with a real artifact,
                                              unit, or
                                              vocabulary.
- What did the generic answer to this prompt look like? Lever: Name the default and remove at least one
                                                        o
                                                        f
                                                        i
                                                        t
                                                        s
                                                        t
                                                        e
                                                        l
                                                        l
                                                        s
                                                        .
- What is the smallest change that makes it specific? Lever: Make one precise content or structure
                                                      c
                                                      h
                                                      a
                                                      n
                                                      g
                                                      e
                                                      ,
                                                      t
                                                      h
                                                      e
                                                      n
                                                      r
                                                      e
                                                      -
                                                      r
                                                      u
                                                      n
                                                      t
                                                      h
                                                      e
                                                      s
                                                      w
                                                      a
                                                      p
                                                      t
                                                      e
                                                      s
                                                      t
                                                      .
