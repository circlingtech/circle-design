# Fintech Dashboard: Domain Guide

A deep dive for a business banking and treasury product. The surface mode is Operate; the job is make
money movement safe, legible, and reversible. The audience is finance operators who fear irreversible
mistakes. Success looks like this: every amount, counterparty, and consequence is verifiable before
anything is submitted.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Operate |
| Primary job | make money movement safe, legible, and reversible |
| Audience | finance operators who fear irreversible mistakes |
| Success condition | every amount, counterparty, and consequence is verifiable before anything is submitted |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **amounts as the hero** - Balances and movements use large tabular figures with currency and account
   context attached. Verify: Cover the labels; the numbers must still say whose money and when.
2. **two-step confirmation** - Irreversible actions show a review step with the exact delta, not a modal
   warning. Verify: Submit flow: the review screen names amount, counterparty, and effect.
3. **audit trail in the UI** - Every state change leaves a visible, timestamped entry the operator can
   read. Verify: After any action, the trail shows what happened without leaving the page.
4. **risk as hierarchy** - Risk level is carried by position and wording, not by alarming color. Verify:
   Screenshot in grayscale; the riskiest item still reads first.

## Color direction

Near-neutral surfaces; one accent for the primary safe action; semantic status for
pending/cleared/failed. Danger states use wording plus icon, with red reserved for confirmed loss. Dark
mode re-derives every pair from tokens.

## Typography direction

Tabular numerals everywhere money appears; aligned decimal columns. Labels name the account and
currency. Small text never below 12px, and every amount keeps >= 4.5:1 contrast including muted history
rows.

## Layout concept

Overview answers what needs approval today. Detail views keep the amount rail sticky while the
transaction list scrolls. Approve and reject sit at the end of a review column, never floating over the
data.

```
+--------+-------------------------------+
| nav    | balances (tabular figures)    |
|        | approvals queue (risk order)  |
|        | review column: amount, delta, |
|        | counterparty, [approve][reject]|
+--------+-------------------------------+
```

## Motion direction

Status transitions are the only motion: pending to cleared slides one row. Number changes tween only
when delta is small; otherwise they swap. No celebratory animation after transfers. Reduced motion is
instant.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| data-table | Sortable, filterable transaction ledger | `--component data-table --mode operate` |
| dialog | Review-and-confirm for irreversible actions | `--component dialog` |
| date-picker | Statement ranges and schedule dates | `--component date-picker` |
| tabs | Accounts, cards, beneficiaries views | `--component tabs` |
| command-palette | Jump to account, payee, or action | `--component command-palette` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| pending | Shown as pending with expected clear time, never as done. |
| failed | Names the failure reason and the safe next step; funds shown where they are. |
| limit | Explains which limit was hit, the number, and how to raise it. |
| mfa | Step-up prompt preserves the in-progress action. |
| stale-balance | Timestamp on the balance; refresh offered, never silent. |
| disputed | Dispute state is distinct from failed with its own trail entry. |

## Content patterns

- Amounts always carry currency and account nickname.
- Counterparty names are the stored legal name, not a nickname, at confirm.
- Fees are broken out before submission, not netted silently.
- Dates show timezone for anything scheduled.
- Plain-language explanations of holds and pending windows.
- Confirmation copy states reversibility: 'Cannot be undone' where true.

## Accessibility floor

- Review steps are real forms with fieldsets, not div dialogs.
- Amount changes announce politely; no auto-focus on destructive controls.
- Error summaries link to fields and appear before the field list.
- Status is never color-only: icon, text, and color together.
- Keyboard approval flow completes without a mouse, including step-up.
- Statements remain readable at 200% zoom without clipped figures.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component data-table --mode operate --limit 5
python3 scripts/query_catalog.py --component dialog --stack react --limit 5
python3 scripts/query_catalog.py --query "date picker" --stack react --limit 5
```

## Workflow

1. Ground: name the money movement, the fear, and the verification that calms it.
2. Plan: amount-first layout, two-step confirm, audit trail in the UI.
3. Challenge: default-dependency test on the confirm modal; justify or replace.
4. Build: transfer flow end to end including limit, MFA, and failed states.
5. Critique: keyboard-only transfer, grayscale risk test, 320px amount check.
6. Iterate: remove every place where an amount could be misread.

## Critique checklist

- [ ] Does every amount show currency and account context?
- [ ] Is the review step before every irreversible action?
- [ ] Does the audit trail update without a page reload?
- [ ] Is risk legible in grayscale?
- [ ] Do failure states name cause and next step?
- [ ] Are focus and live regions correct through step-up MFA?
- [ ] Do tabular figures keep decimal columns aligned at 320px?
- [ ] Would a competitor's logo swap fail this layout?

## Common failures

- A warning modal as the only review before a transfer.
- Amounts in proportional figures that shift columns.
- Green/red as the only status cue.
- Silent fee netting at the confirm step.
- A spinner replacing the whole form on validation errors.

## Copy examples

| Weak | Better |
| --- | --- |
| Are you sure? | Send $12,400 to Northwind Ltd? Arrives Dec 19. Cannot be undone. |
| Something failed | Transfer declined: exceeds your $10,000 single-payment limit. Raise the limit or split the payment. |
| Success | Sent $12,400 to Northwind Ltd - reference TX-8841, visible in Activity. |
| Pending | Pending: expected to clear by Dec 19, 5:00 PM UTC |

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

- Ship the transfer flow with fixture-driven limit and MFA states.
- Record reversibility rules for each action type in the design plan.
- Hand over number formatting with the tabular-numeral spec.
- Keep audit-trail copy reviewable in the repo.
