# Health Portal: Domain Guide

A deep dive for a patient portal for appointments, records, and messaging. The surface mode is Operate;
the job is reduce anxiety by making the next health action obvious. The audience is patients of varying
ability, often stressed or in a hurry. Success looks like this: a patient finds the next appointment,
the needed record, or the right message thread in under a minute.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Operate |
| Primary job | reduce anxiety by making the next health action obvious |
| Audience | patients of varying ability, often stressed or in a hurry |
| Success condition | a patient finds the next appointment, the needed record, or the right message thread in under a minute |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **next-action card** - The top of every screen shows the single most time-sensitive action with its
   deadline. Verify: Squint at the first viewport; one action must read as 'now'.
2. **plain-language records** - Clinical terms are paired with everyday wording, never replaced by
   jargon. Verify: Read any lab row aloud; a non- clinician should understand the direction.
3. **calm status system** - Status uses icon, text, and a restrained color so nothing screams. Verify:
   Screenshot in grayscale; urgency still reads correctly.
4. **human contact path** - Every screen keeps one visible path to a real person. Verify: On any page,
   the route to help is visible without scrolling.

## Color direction

Soft neutral surfaces; one accent for primary actions; status colors desaturated and always paired with
text. No red floods. Contrast checked for body, muted, and disabled text in both themes.

## Typography direction

Highly legible UI face at generous sizes; body never below 16px on mobile. Numbers (dates, dosages) use
tabular figures. Reading measure stays 60-70ch for instructions.

## Layout concept

Mobile-first single column ordered by urgency: next action, upcoming, recent results, messages. Desktop
adds a quiet left nav. Forms group by task with persistent labels; error recovery stays in place.

```
+----------+-------------------------------+
| nav      | NEXT ACTION (deadline visible)|
| (quiet)  | upcoming appointment           |
|          | recent results (plain words)  |
|          | messages                      |
+----------+-------------------------------+
```

## Motion direction

Minimal. Status changes are instant; the only motion is a 120ms disclosure for record details. No
pulsing urgent badges. Reduced motion removes even the disclosures' transition.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| dialog | Confirmations for cancel/reschedule with consequences | `--component dialog` |
| form | Intake forms with save-and-resume | `--component form` |
| tabs | Appointments / Records / Messages | `--component tabs` |
| accordion | Record details and instructions disclosure | `--component accordion` |
| toast | Save confirmations with a link to the item | `--component notification` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Reserve rows; never blank the next-action card. |
| no-appointments | Offer booking plus phone scheduling. |
| message-unread | Unread marked with weight and text, not color alone. |
| record-pending | State who ordered it and when it is expected. |
| form-error | Summary links to fields; entered data persists. |
| session-expiring | Warn with time remaining and a continue action. |

## Content patterns

- Pair clinical terms with plain words: 'Hemoglobin A1C (blood sugar average)'.
- Dates always include day of week for appointments.
- Instructions use numbered steps with the action verb first.
- Consent and privacy copy is short, linked, and never pre-checked.
- Cost estimates state what is included and what may change.
- Urgent symptoms route to emergency wording, not a portal message.

## Accessibility floor

- Forms use persistent labels, autocomplete tokens, and field-level errors.
- Error summaries appear before the form and move focus on submit.
- Status announcements are polite; urgent ones are assertive and rare.
- Touch targets are 44px minimum; phone numbers are tel: links.
- Instructions remain readable at 200% zoom with no horizontal scroll.
- Every icon-only control has an accessible name.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component form --stack react --limit 5
python3 scripts/query_catalog.py --component dialog --stack react --limit 5
python3 scripts/query_catalog.py --query "calendar" --stack react --limit 5
```

## Workflow

1. Ground: name the patient's anxious moment and the action that resolves it.
2. Plan: next-action card, plain-language pairing, one help path per screen.
3. Challenge: anti-slop sweep - remove decorative wellness imagery.
4. Build: appointments view end to end including cancel and session-expiry states.
5. Critique: keyboard booking walk, grayscale status test, 320px form check.
6. Iterate: simplify whatever required a second read.

## Critique checklist

- [ ] Is the next action obvious in the first viewport?
- [ ] Are clinical terms paired with plain words?
- [ ] Does every status survive grayscale?
- [ ] Is the help path visible on every screen?
- [ ] Do forms preserve input through errors?
- [ ] Are touch targets 44px on mobile?
- [ ] Does 200% zoom keep instructions readable?
- [ ] Would a competitor's logo swap fail this portal?

## Common failures

- Decorative wellness photography replacing the next action.
- Red alert banners for non-urgent results.
- Jargon-only lab names with no plain-language pairing.
- Session expiry that silently discards a half-filled form.
- Icon-only buttons with no accessible name.

## Copy examples

| Weak | Better |
| --- | --- |
| Lab result abnormal | A1C: 7.2% (high) - above your 7.0% target. Your care team has been notified. |
| Appointment cancelled | Cancelled: Dr. Rao, Dec 18, 9:30 AM. Rebook? Next opening is Dec 19. |
| Error | We could not save this page. Your answers are still here - try again. |
| Urgent | If this is an emergency, call your local emergency number now. Do not wait for a message reply. |

## Patterns to apply here

- **Errors that explain recovery** - An error is useful only if it names what happened and what to do
                                     next. Verify: Force a failed
                                     submit and check the copy,
                                     focus, and preserved input.
                                     Fails when: Something went
                                     wrong replaces the user's work
                                     and offers no path.
- **Reduced motion as a design** - The non-animated version must still explain the state change. Verify:
                                   Enable reduced motion and repeat
                                   the primary interaction. Fails
                                   when: Only durations shrink;
                                   transforms, parallax, and autoplay
                                   remain.
- **Native elements first** - Native elements supply behavior, focus, and accessibility for free.
                              Verify: Inspect the rendered element before
                              adding roles or attributes. Fails when: A
                              div with role=button reimplements keyboard
                              behavior badly.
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

## Anti-patterns to sweep for

- **A toast for every success** - Transient messages hide outcomes and create announcement noise. Fix:
                                  Change the underlying view and
                                  reserve live regions for status.
                                  Guard: The result is visible after
                                  the toast disappears.
- **Disabled submit as the only validation** - Users cannot discover what is wrong or recover. Fix: Keep
                                               submit
                                               available,
                                               validate
                                               at a
                                               sensible
                                               moment,
                                               and
                                               explain
                                               errors.
                                               Guard:
                                               Keyboard
                                               and
                                               screen-
                                               reader
                                               users get
                                               the same
                                               error
                                               detail.
- **Arbitrary Tailwind values everywhere** - One-off values erode the token system and make themes
                                             brittle. Fix:
                                             Promote
                                             repeated
                                             values to
                                             semantic
                                             tokens or a
                                             small scale.
                                             Guard: A theme
                                             swap changes
                                             roles, not
                                             hundreds of
                                             classes.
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

## Critique questions

- Which state is missing from the component? Lever: Add the missing state, copy, focus behavior, and
                                             recovery path.
- Does every error explain recovery? Lever: Rewrite errors with cause, preserved data, and one next
                                     step.
- Is focus visible on every control? Lever: Add a high-contrast :focus-visible style and re-run the
                                     keyboard walk.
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

## Handoff notes

- Ship intake forms with save-and-resume wired to fixtures.
- Record the plain-language pairing rule in the design plan.
- Hand over the status icon set with its text labels.
- Keep urgent-wording templates reviewable in the repo.
