# Nonprofit Campaign: Domain Guide

A deep dive for a single-issue advocacy campaign with donation and petition actions. The surface mode is
Persuade; the job is convert concern into one concrete action. The audience is sympathetic visitors with
limited time and trust to spend. Success looks like this: a visitor donates or signs within two minutes
and receives an immediate, honest confirmation.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Persuade |
| Primary job | convert concern into one concrete action |
| Audience | sympathetic visitors with limited time and trust to spend |
| Success condition | a visitor donates or signs within two minutes and receives an immediate, honest confirmation |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **one action above all** - The first viewport offers one primary action; secondary paths wait below
   the fold. Verify: Squint at the hero; exactly one action reads as the thing to do.
2. **impact with receipts** - Every impact claim carries a figure, its source, and its date. Verify:
   Check any number; the denominator and date are present.
3. **trust adjacent to payment** - Financial accountability and refund policy sit beside the donate
   form. Verify: Screenshot the payment step; trust evidence is in frame.
4. **dignity in imagery** - Photographs show agency and context, not helplessness. Verify: Read the
   caption; the subject is named with agency, not pity.

## Color direction

One accent for the action path; neutrals everywhere else; status colors only for form states. Dark mode
re-derives surfaces; donation amounts never rely on color to show selection.

## Typography direction

Strong display for the ask; highly legible body for the case. Amounts use tabular figures. Body measure
stays 60-70ch so the case reads quickly on a phone.

## Layout concept

Mobile-first: case, impact proof, action form. Desktop pairs the case column with a sticky action card.
The form is short: amount, payment, confirmation - nothing else before the ask.

```
+----------------+------------------------+
| headline (ask) | action card (sticky)   |
| case in three  | amounts (radios)       |
| proof points   | payment                |
| impact figures | [ give now ]           |
|                | trust row              |
+----------------+------------------------+
```

## Motion direction

Amount selection updates the impact line instantly; the confirmation draws a single check. No autoplay
video. Reduced motion removes the check animation.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| form | Donation and petition forms | `--component form` |
| tabs | One-time / monthly giving | `--component tabs` |
| dialog | Payment review with the exact amount | `--component dialog` |
| accordion | Where the money goes, accountability | `--component accordion` |
| toast | Signed/donated confirmation with receipt link | `--component notification` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| amount-selected | Impact line restates what the amount funds, sourced. |
| payment-declined | Inline retry with card reason; form keeps all input. |
| already-signed | Recognizes a returning signer; offers share instead. |
| processing | Button shows progress; double-submit prevented. |
| goal-progress | Progress states the goal, raised, and date - never fake urgency. |
| offline | Form saves locally and states that it will submit when back. |

## Content patterns

- The ask is a verb: 'Sign the petition', 'Give $25'.
- Impact claims carry figure, source, date - no orphan percentages.
- Privacy copy states exactly what happens to the email.
- Receipts restate amount, date, and tax status where applicable.
- Update emails are promised with a cadence, not 'newsletters'.
- Urgency is real (deadline) or absent - never manufactured.

## Accessibility floor

- Amount choices are a radio group with a visible selected state.
- Form errors are field-level with a summary that receives focus.
- Impact updates are polite live regions, not focus stealers.
- The sticky action card never covers focused fields at 200% zoom.
- All controls meet 44px targets with visible focus rings.
- Petition success moves focus to the confirmation heading.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component form --stack react --limit 5
python3 scripts/query_catalog.py --query "donation" --limit 5
python3 scripts/query_catalog.py --component accordion --stack react --limit 5
```

## Workflow

1. Ground: name the cause, the skeptic's objection, and the proof that answers it.
2. Plan: one-action hero, sourced impact, trust beside payment.
3. Challenge: similar-prompt test against five campaign templates.
4. Build: donate flow end to end including declined payment and already-signed states.
5. Critique: two-minute mobile donation walk, grayscale amount test, keyboard sign.
6. Iterate: cut every field and claim that does not serve the action.

## Critique checklist

- [ ] Is exactly one primary action in the first viewport?
- [ ] Does every impact claim carry figure, source, and date?
- [ ] Is trust evidence beside the payment form?
- [ ] Do amount radios expose selection without color alone?
- [ ] Does declined payment preserve all input?
- [ ] Is urgency real or absent - never manufactured?
- [ ] Does the confirmation move focus and offer a receipt?
- [ ] Would a competitor's logo swap fail this page?

## Common failures

- Manufactured countdown timers over the donate button.
- Orphan statistics with no source.
- A six-field form before the ask.
- Pity imagery with no agency or naming.
- Color-only amount selection that fails grayscale.

## Copy examples

| Weak | Better |
| --- | --- |
| Donate now | Give $25 - funds one week of legal aid for one family (source: 2026 impact report) |
| Sign up | Sign: your name joins 48,213 others. We email only campaign updates, twice a month. |
| Urgence | The vote is scheduled Dec 20 - signatures close Dec 19, 11:59 PM. |
| Thanks | Signed. Here is your receipt and the three things happening next. |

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

## Handoff notes

- Ship the donate and petition flows with all payment states.
- Record the sourced-claim rule in the content model.
- Hand over the amount radio group with its grayscale-safe selected state.
- Keep trust-copy templates reviewable in the repo.
