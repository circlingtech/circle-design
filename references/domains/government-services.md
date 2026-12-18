# Government Services: Domain Guide

A deep dive for a civic services portal for permits and renewals. The surface mode is Operate; the job
is let a resident complete a bureaucratic task without a help desk call. The audience is residents of
every ability, often on old devices and slow connections. Success looks like this: a resident submits a
correct application and knows its status without phoning anyone.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Operate |
| Primary job | let a resident complete a bureaucratic task without a help desk call |
| Audience | residents of every ability, often on old devices and slow connections |
| Success condition | a resident submits a correct application and knows its status without phoning anyone |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **plain-language first** - Every service page states who is eligible and what happens next in plain
   words. Verify: Read the first paragraph aloud; a non-citizen should follow it.
2. **status you can trust** - Application status shows the stage, the expected wait, and who to contact.
   Verify: Check any application; stage and wait are visible together.
3. **save and resume** - Long forms save progress and return the resident exactly where they stopped.
   Verify: Close mid-form; reopening restores every field.
4. **documents as design** - Required documents are listed with formats, sizes, and samples before the
   form starts. Verify: Start a service; the document checklist precedes the first field.

## Color direction

Official neutral palette; one accent for primary actions; status colors paired with text always. No
decorative color anywhere. Both themes checked for every text pair.

## Typography direction

Highly legible UI face; body at 16-18px; measure 60-70ch. Legal terms are glossed inline. Dates and
reference numbers use tabular figures.

## Layout concept

Single column, task-ordered: eligibility, documents, form, review, confirmation. Desktop adds a quiet
step indicator. Nothing is behind hover; every action has a text label.

```
+------------------------------------------------+
| service name        language | help | search   |
+------------------------------------------------+
| step indicator: eligible > docs > form > done  |
+------------------------------------------------+
| current step content (single column, 60-70ch)  |
| [ back ]                      [ continue ]     |
+------------------------------------------------+
```

## Motion direction

Step transitions are instant; the only motion is a 100ms progress fill. No decorative animation at all.
Reduced motion changes nothing visible - the design assumes it is off.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| form | Multi-step applications with save/resume | `--component form` |
| accordion | Eligibility and requirement disclosure | `--component accordion` |
| tabs | Related services grouped by task | `--component tabs` |
| dialog | Withdraw and delete confirmations | `--component dialog` |
| data-table | Application history with status | `--component data-table` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| draft | Saved with timestamp; resume button on the service home. |
| submitted | Reference number immediately, with what happens next. |
| in-review | Stage plus expected wait from published SLAs. |
| action-needed | What is missing, how to supply it, and the deadline. |
| approved | The document itself, downloadable, plus validity dates. |
| rejected | The reason in plain words and the appeal path. |

## Content patterns

- Eligibility is a checklist, not a paragraph of qualifiers.
- Fees are stated before the form with the payment methods accepted.
- Every acronym is expanded on first use on the page.
- Wait times come from published data with a 'last updated' stamp.
- Rejection reasons cite the specific rule, linked.
- Confirmation pages state the reference number in text, selectable.

## Accessibility floor

- Forms use persistent labels, autocomplete, and field-level errors.
- Error summary precedes the form and receives focus on failed submit.
- The step indicator exposes current step to AT with aria-current.
- Language of the page is declared; translated pages declare theirs.
- Works at 200% zoom and 320px with no horizontal scroll.
- Every action is reachable and operable by keyboard alone.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component form --stack react --limit 5
python3 scripts/query_catalog.py --component accordion --stack vanilla --limit 5
python3 scripts/query_catalog.py --component data-table --limit 5
```

## Workflow

1. Ground: name the resident, the task, and the failure that sends them to the phone.
2. Plan: plain-language first, save/resume, documents before forms.
3. Challenge: anti-slop sweep - remove anything decorative from the flow.
4. Build: one complete service including action-needed and rejected states.
5. Critique: keyboard-only submission, 320px walk, screen-reader status check.
6. Iterate: cut every field that validation can derive or that another agency holds.

## Critique checklist

- [ ] Is eligibility a plain checklist?
- [ ] Do documents precede the first form field?
- [ ] Does save/resume restore every field exactly?
- [ ] Do status stages show expected wait from published SLAs?
- [ ] Are rejection reasons specific and linked to rules?
- [ ] Does the error summary receive focus on failed submit?
- [ ] Does everything work at 200% zoom and 320px?
- [ ] Would a competitor's logo swap fail - and should it?

## Common failures

- Jargon-first service pages with eligibility buried.
- Forms that lose data on session timeout.
- Status shown as an opaque 'In progress'.
- Document requirements discovered after the form.
- Decorative civic imagery pushing the task down the page.

## Copy examples

| Weak | Better |
| --- | --- |
| In progress | In review since Dec 12 - published wait is 10 business days. Reference PERM-2026-04412. |
| Error | We could not submit: proof of address is missing (page 2). Your answers are saved. |
| Rejected | Not approved: the lot survey is older than 6 months (rule 14(b)). Appeal within 30 days. |
| Approved | Approved - permit PERM-2026-04412 is valid until Jun 30, 2027. Download the PDF. |

## Patterns to apply here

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
- **One focal point per viewport** - Give one region the job of carrying the primary meaning; everything
                                     else is support. Verify:
                                     Squint at the rendered view;
                                     one region should still own
                                     attention. Fails when: A
                                     headline, illustration, badge,
                                     and CTA all compete for the
                                     first glance.

## Anti-patterns to sweep for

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
- **Fade-up on every section** - Repeated entrance motion slows reading and signals no state change.
                                 Fix: Animate one meaningful transition
                                 and keep the rest static. Guard:
                                 Reduced motion leaves the reading path
                                 intact.

## Critique questions

- Is the longest title survivable? Lever: Set wrapping, min-width: 0, and a longest-case screenshot.
- Did the plan change after the challenge step? Lever: Record the critique-driven revision in the design
                                                plan.
- What evidence would falsify this direction? Lever: Run the named test before defending the direction.
- Which accessory can be removed? Lever: Apply the Chanel rule and remove one decorative element.
- Is the chosen library justified by this brief? Lever: Shortlist three catalog entries and record
                                                 licens
                                                 e,
                                                 a11y,
                                                 and
                                                 bundle
                                                 fit.

## Handoff notes

- Ship one full service as the reference flow with all states.
- Record the plain-language review step in the content model.
- Hand over the status pattern with its published-SLA source.
- Keep error and rejection templates reviewable in the repo.
