# SaaS Dashboard: Domain Guide

A deep dive for a subscription analytics product for operations teams. The surface mode is Operate; the
job is surface the top exception and the next safe action. The audience is returning operators who scan
daily, not prospects. Success looks like this: an operator spots the outlier, understands its cause, and
acts without leaving the view.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Operate |
| Primary job | surface the top exception and the next safe action |
| Audience | returning operators who scan daily, not prospects |
| Success condition | an operator spots the outlier, understands its cause, and acts without leaving the view |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **exception rail** - A persistent left rail lists what needs attention now; charts explain causes
   rather than decorate the shell. Verify: Screenshot the first viewport; the rail must be the first
   thing the eye lands on.
2. **one chart language** - Every chart shares one accent, one grid rhythm, and one annotation style so
   cross-reading is instant. Verify: Overlay two charts; their grids and labels should align without
   adjustment.
3. **live numbers with tabular figures** - KPI values use tabular numerals and stable widths so updates
   never shift the row. Verify: Change 1 to 10,000 in the DOM; no neighbor may move.
4. **calm density** - Information density is high but grouping is carried by spacing tokens and
   hairlines, not boxes. Verify: Squint at the view; groups should still read without any card
   borders.

## Color direction

Neutral surfaces carry 90% of the screen; the accent marks only the selected series and the primary
action. Status colors are semantic (ok / warn / critical) and never decorative. Dark mode re-derives
elevation from surfaces, not shadows.

## Typography direction

One grotesque for UI plus tabular numerals for data. KPI scale uses clamp() so 320px and 1440px share
one ratio. Labels sit at 12-13px with >= 4.5:1 contrast; never below 12px for anything actionable.

## Layout concept

Shell grid: fixed nav, flexible content, optional detail drawer. The first viewport answers what
changed, what needs me, and what is safe to ignore. Charts sit above tables; tables keep a pinned
identity column.

```
+------------------+--------------------------------------+
| nav  | exception  |  KPI row (tabular numerals)          |
|      | rail       |  trend chart (one accent, annotated) |
|      | needs now  |  breakdown table (pinned column)     |
|      | ---------- |  secondary panels (hairline rules)   |
+------------------+--------------------------------------+
```

## Motion direction

Only data changes animate: numbers tween with tabular figures, chart series morph, the exception rail
inserts with a single 120ms slide. No entrance animation on load. Reduced motion swaps all of it for
instant updates.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| data-table | Pinned identity column, semantic headers, keyboard sort/filter | `--component data-table --mode operate` |
| chart | One accent, direct labels, table fallback | `--component chart` |
| command-palette | Keyboard jump between views and saved queries | `--component command-palette` |
| date-picker | Relative ranges (7d/30d/QTD) as the default | `--component date-picker` |
| toast | Only for completed background jobs, never for data state | `--component notification` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Reserve final geometry; skeleton rows match column widths; no centered spinner. |
| empty | Name the missing connection or window; one action to fix it. |
| stale | Show last-updated time and a refresh control; never imply live data when it is not. |
| partial | Render what loaded and label the failed slice instead of blanking the panel. |
| error | Inline in the panel with retry; the shell keeps working. |
| zero-result | Say which filter excluded everything; offer to clear it. |

## Content patterns

- Use operator vocabulary (payout, retry, mismatch), not marketing nouns.
- Every metric carries unit, window, and comparison basis.
- Annotations name causes in one line: 'Retry volume up after 14:02 deploy'.
- Timestamps show local time with a tooltip for UTC.
- Money uses tabular numerals and a fixed decimal policy per currency.
- Destructive row actions confirm with the object name, not 'Are you sure?'.

## Accessibility floor

- Charts have a table fallback with the same numbers and a text summary of the trend.
- The exception rail is a labeled nav region; each item is a link, not a div.
- Live updates use polite live regions only for job completion, not every tick.
- Color-blind safe status: icon plus text plus color on every state.
- Keyboard order follows visual order: rail, KPIs, chart controls, table.
- 200% zoom keeps the KPI row wrapping without horizontal scroll.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component data-table --stack react --mode operate --limit 5
python3 scripts/query_catalog.py --component chart --license MIT --limit 5
python3 scripts/query_catalog.py --query "date picker" --stack react --limit 5
```

## Workflow

1. Ground: name the operator, the exception they fear, and the action they take next.
2. Plan: exception rail + KPI row + one annotated chart; write the three principles.
3. Challenge: swap test against a generic analytics template; change the most default chart.
4. Build: shell first with real data shapes, then the rail, then one chart end to end.
5. Critique: squint test, keyboard walk, 320px screenshot, contrast on every status pair.
6. Iterate: fix the one thing the stranger noticed; re-run the critique.

## Critique checklist

- [ ] Does the first viewport answer what changed and what needs me?
- [ ] Is exactly one series/accent carrying meaning per chart?
- [ ] Do KPI numbers stay put when values change width?
- [ ] Is every status readable in grayscale (icon + text)?
- [ ] Does the table work at 320px without hiding the identity column?
- [ ] Are loading, empty, stale, partial, error, and zero-result all designed?
- [ ] Does reduced motion leave every state change understandable?
- [ ] Would a competitor's logo swap fail this layout?

## Common failures

- Twelve equal KPI cards with no reading order.
- Rainbow charts whose colors mean nothing.
- Tables that scroll horizontally on mobile with the action column offscreen.
- Spinners that replace the whole shell on every filter change.
- Toasts for every row update, burying the exception rail.

## Copy examples

| Weak | Better |
| --- | --- |
| Something went wrong | Retry failed: payout service timed out at 14:02 UTC. Your data is safe. |
| No data | No payouts in the last 7 days. Connect a source or widen the range. |
| Are you sure? | Cancel the $4,120 payout to Northwind? This cannot be undone. |
| Updated | Synced 2 minutes ago - 14 accounts, 0 errors |

## Patterns to apply here

- **Real loading shapes** - A shape that mirrors the final view prevents jumps and sets expectations.
                            Verify: Compare loading and loaded screenshots
                            at the same scroll position. Fails when: A
                            spinner gives no clue whether a title, list, or
                            chart is coming.
- **Controlled contrast over imagery** - Text over unpredictable imagery needs a controlled luminance
                                         relationship. Verify:
                                         Swap in the lightest
                                         and darkest approved
                                         image. Fails when:
                                         White text lands on a
                                         pale photograph and
                                         fails contrast.
- **Sourced numbers** - Quantities, dates, and claims need provenance to be credible. Verify: Ask what
                        dataset, time window, and unit produced each number.
                        Fails when: 99.9% appears with no denominator or source.
- **Recorded design decisions** - Recording rejected alternatives prevents accidental drift back to
                                  defaults. Verify: Read the plan
                                  after implementation and point to
                                  the visible consequence of each
                                  decision. Fails when: The mood board
                                  changes daily and no one remembers
                                  why.
- **One orchestrated motion moment** - One purposeful transition can explain a change better than many
                                       small effects. Verify:
                                       Name the single state
                                       change that motion
                                       clarifies and remove the
                                       rest. Fails when: Every
                                       section fades, lifts, and
                                       parallaxes independently.

## Anti-patterns to sweep for

- **All-caps eyebrows above every heading** - Repeated caps add noise without adding information. Fix:
                                              Use the
                                              eyebrow only
                                              where it
                                              names a
                                              category or
                                              step. Guard:
                                              Removing it
                                              does not
                                              make a
                                              section
                                              unclear.
- **Middle-dot meta strings everywhere** - Decorative separators imitate editorial density without real
                                           metadata. Fix: Use
                                           structured
                                           metadata only when
                                           date, author, or
                                           source changes a
                                           decision. Guard:
                                           Each item answers
                                           a reader question.
- **An arrow on every link** - The arrow stops signaling direction and becomes visual stutter. Fix:
                               Reserve directional marks for navigation
                               or a real next step. Guard: Inline text
                               links read cleanly.
- **Typographic polish as the only identity** - Typography alone rarely creates specificity. Fix: Write
                                                a claim
                                                that
                                                names
                                                the
                                                subject,
                                                mechanis
                                                m, or co
                                                nsequenc
                                                e.
                                                Guard:
                                                The
                                                headline
                                                still
                                                makes
                                                sense
                                                read
                                                aloud
                                                without
                                                styling.
- **Emoji as interface icons** - Emoji render differently across platforms and carry unintended tone.
                                 Fix: Use one accessible icon set with
                                 consistent labels. Guard: Every icon
                                 has a text alternative where needed.

## Critique questions

- What happens with zero items and 10,000 items? Lever: Design the empty path, paging or virtualization,
                                                 and
                                                 stable
                                                 totals
                                                 .
- Is the longest title survivable? Lever: Set wrapping, min-width: 0, and a longest-case screenshot.
- Did the plan change after the challenge step? Lever: Record the critique-driven revision in the design
                                                plan.
- What evidence would falsify this direction? Lever: Run the named test before defending the direction.
- Which accessory can be removed? Lever: Apply the Chanel rule and remove one decorative element.

## Handoff notes

- Ship the state matrix with the component, not after it.
- Record which catalog entries were chosen and why in the design plan.
- Pin the chart annotation style in the design system doc.
- Keep the exception rail copy in the repo so it can be reviewed as content.
