# Hospitality Booking: Domain Guide

A deep dive for a boutique hotel direct-booking site. The surface mode is Persuade; the job is replace
the OTA habit with a confident direct booking. The audience is travelers comparing options, wary of
hidden fees. Success looks like this: a guest picks dates, sees the true total, and books without a fee
surprise.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Persuade |
| Primary job | replace the OTA habit with a confident direct booking |
| Audience | travelers comparing options, wary of hidden fees |
| Success condition | a guest picks dates, sees the true total, and books without a fee surprise |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **real rooms, real light** - Room photography shows the actual room in daylight; no wide-angle
   fiction. Verify: Compare the photo to the room list; what you see is what is bookable.
2. **total-price honesty** - The price shown includes taxes and fees before checkout. Verify: Screenshot
   any room card; the total is already there.
3. **availability as design** - Dates, occupancy, and rate plan are one compact control, not three
   modals. Verify: Book from a phone in one thumb path without a modal maze.
4. **place in the margins** - Neighborhood and house facts sit beside booking, not buried in tabs.
   Verify: On the booking card, the reason to stay is in frame.

## Color direction

Warm neutral surfaces from the property's materials; one accent for availability and the book action;
unavailable dates are muted with text, not just gray. Contrast checked on photo overlays.

## Typography direction

Editorial display for the property name; UI face for booking; tabular figures for rates and totals. Body
never below 16px on mobile.

## Layout concept

Mobile-first: hero photo, room list with inline booking bar, place facts, policy. Desktop keeps a sticky
booking bar with dates and total. Room cards are rows with aligned rates, not a grid of equal tiles.

```
+------------------------------------------------+
| hero: real room photo, property name           |
+------------------------------------------------+
| booking bar: dates | guests | total | [book]  |
+-------------------+----------------------------+
| room rows: photo  | name, bed, view, rate,     |
| (real)            | total-included, [select]   |
+-------------------+----------------------------+
| place facts + house rules (beside booking)    |
+------------------------------------------------+
```

## Motion direction

Date selection updates availability instantly; room rows expand in place for detail. No hero video
autoplay. Reduced motion makes all of it instant.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| date-picker | Range with availability baked in | `--component date-picker` |
| select | Occupancy and rate plan | `--component select` |
| accordion | Policies, breakfast, parking | `--component accordion` |
| dialog | Booking review with the true total | `--component dialog` |
| toast | Hold confirmation with expiry | `--component notification` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| available | Rate shows total incl. taxes; cancellation terms in the same row. |
| sold-out | Dates disable with an alternative suggestion. |
| rate-plan | Each plan lists what is included, not just the price. |
| hold-expiring | Room hold shows a countdown and extend action. |
| booking-error | Inline on payment; dates and room stay selected. |
| closed-for-season | Honest closure with the reopening date and waitlist. |

## Content patterns

- Rates always state what is included: breakfast, taxes, resort fee.
- Cancellation windows are plain: 'Free until 48 hours before arrival'.
- Room names match the photos; no 'deluxe' without a view description.
- House rules that matter (quiet hours, pets) appear before booking.
- Neighborhood copy names real distances and transport, not adjectives.
- Confirmation restates dates, room, total, and the change policy.

## Accessibility floor

- Date picker is keyboard-operable with clear selected/range states.
- Unavailable dates expose disabled state to AT, not color alone.
- The booking bar does not obscure focused inputs at 200% zoom.
- Room photos have alt text describing the actual room.
- Price changes announce politely when dates change.
- The hold countdown has a non-visual equivalent (text).

## Catalog queries

```bash
python3 scripts/query_catalog.py --component date-picker --limit 5
python3 scripts/query_catalog.py --component select --stack react --limit 5
python3 scripts/query_catalog.py --query "booking" --limit 5
```

## Workflow

1. Ground: name the guest, the OTA habit, and the trust that replaces it.
2. Plan: real rooms, total-price honesty, availability as one control.
3. Challenge: swap test against three chain-hotel templates.
4. Build: room list plus booking bar end to end including sold-out and hold states.
5. Critique: phone booking walk, grayscale availability test, keyboard date range.
6. Iterate: remove every fee surprise and modal between dates and book.

## Critique checklist

- [ ] Is the total shown before checkout, taxes included?
- [ ] Do photos match the actual bookable rooms?
- [ ] Is availability legible without color alone?
- [ ] Can a phone guest book in one thumb path?
- [ ] Do room rows align rates for comparison?
- [ ] Are cancellation terms in the same row as the rate?
- [ ] Does the hold countdown work without vision?
- [ ] Would a competitor's logo swap fail this site?

## Common failures

- Resort fees revealed only at checkout.
- Wide-angle room photos that lie about the space.
- Three modals between dates and confirmation.
- Grayed-out dates with no text state.
- A hero video that delays the booking bar.

## Copy examples

| Weak | Better |
| --- | --- |
| From $189/night | $189 total - taxes included, breakfast for two, free cancellation until Dec 16 |
| Book now | Hold this room for 20 minutes - no charge yet |
| Sold out | These dates are full. Nearest opening: Dec 22-24. Join the waitlist? |
| Confirm | Confirmed: Courtyard King, Dec 20-23, $567 total. Change free until Dec 18. |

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

## Handoff notes

- Ship the room list and booking bar with all availability states.
- Record the total-price rule in the pricing component.
- Hand over the date picker with its keyboard and AT behavior.
- Keep policy copy templates in the repo for review.
