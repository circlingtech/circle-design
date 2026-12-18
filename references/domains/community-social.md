# Community / Social: Domain Guide

A deep dive for a niche community network around a shared craft. The surface mode is Experience; the job
is help members give and receive useful feedback. The audience is craft practitioners who value signal
over noise. Success looks like this: a member posts work, gets specific feedback, and returns to respond
within a day.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Experience |
| Primary job | help members give and receive useful feedback |
| Audience | craft practitioners who value signal over noise |
| Success condition | a member posts work, gets specific feedback, and returns to respond within a day |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **critique-first composer** - Posting asks for the feedback wanted, shaping replies before they
   arrive. Verify: Open the composer; the question field comes before the upload.
2. **signal-ranked feed** - Ranking favors substantive replies and the author's own threads over raw
   engagement. Verify: Inspect a feed; the top item is useful, not merely popular.
3. **context beside every post** - Work-in-progress status, tools, and constraints sit with the post,
   not in a bio. Verify: Read any post; the making context is in frame.
4. **calm moderation** - Moderation states explain the rule and the path back, without public shaming.
   Verify: Trigger a removal; the notice names the rule and the appeal.

## Color direction

Neutral base so member work carries color; one accent for the primary post action and unread; moderation
states use text plus icon. Dark mode re-derives all pairs.

## Typography direction

Legible UI face; member work keeps its own typography inside posts. Handles and timestamps use tabular
figures. Long-form posts keep a 60-70ch measure.

## Layout concept

Feed is a single stable column; detail views open beside it on desktop, full-screen on mobile. The
composer docks at the bottom on mobile without covering focused inputs.

```
+------------+-------------------------------+
| nav /      | feed: post, context, replies   |
| filters    | composer (docked on mobile)   |
|            |                               |
+------------+-------------------------------+
| detail pane (desktop): thread + critique  |
+-------------------------------------------+
```

## Motion direction

New replies insert without shifting the reading position; the unread marker moves once. No like-count
animations. Reduced motion makes inserts instant.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| rich-text-editor | Composer with critique prompt fields | `--component rich-text-editor` |
| dialog | Report and moderation confirmations | `--component dialog` |
| tabs | Latest / Following / Critique queue | `--component tabs` |
| toast | Post submitted with a link to the thread | `--component notification` |
| accordion | Rule disclosure inside moderation notices | `--component accordion` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| empty-feed | Suggest three members to follow and one prompt to post. |
| no-replies | Author sees 'no critiques yet' plus share and save prompts. |
| under-review | Post shows review state to the author only. |
| removed | Rule cited with appeal path; thread structure preserved. |
| rate-limited | Explain the limit and the exact time it lifts. |
| offline | Draft saved locally with sync state visible. |

## Content patterns

- The composer asks: what feedback do you want on this piece?
- Replies are structured: what works, what to try, one question.
- Engagement counts are secondary to critique depth in ranking.
- Every moderation notice cites the specific rule with a link.
- Handles are stable; display names change with history preserved.
- Notifications state the reason: 'replied to your critique', not just a badge.

## Accessibility floor

- The feed is a labeled region; each post is an article with a heading.
- Unread state is exposed with text, not color alone.
- The composer announces reply counts politely.
- Report and moderation dialogs trap and restore focus.
- Focus remains visible on member-uploaded imagery (scrim or ring).
- The full post-and-reply flow works by keyboard alone.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component rich-text-editor --limit 5
python3 scripts/query_catalog.py --query "feed" --stack react --limit 5
python3 scripts/query_catalog.py --component dialog --stack react --limit 5
```

## Workflow

1. Ground: name the craft, the feedback that helps, and the noise that ruins it.
2. Plan: critique-first composer, signal ranking, context beside posts.
3. Challenge: default-dependency test on engagement metrics as ranking.
4. Build: feed plus thread end to end including removed and rate-limited states.
5. Critique: post-and-critique round trip by keyboard, 320px composer check.
6. Iterate: remove whatever rewards volume over substance.

## Critique checklist

- [ ] Does the composer ask what feedback is wanted first?
- [ ] Does ranking favor substance over raw engagement?
- [ ] Is making context visible with every post?
- [ ] Do moderation notices cite the rule and an appeal path?
- [ ] Is unread state exposed as text, not color alone?
- [ ] Does focus stay visible on member imagery?
- [ ] Does the full flow work by keyboard alone?
- [ ] Would a competitor's logo swap fail this product?

## Common failures

- Engagement-bait ranking with vanity counts in bold.
- A composer that starts with the image, not the question.
- Removals that vanish threads without explanation.
- Unread dots that fail grayscale.
- A docked composer covering focused inputs at 200% zoom.

## Copy examples

| Weak | Better |
| --- | --- |
| No comments yet | No critiques yet. Share the thread, or save it and come back after the studio session. |
| Removed | Removed: off-topic promotion (rule 3). Your draft is saved. Appeal within 14 days. |
| Notify | Aria replied to your critique on 'Night glaze test' - open the thread |
| Rate limit | You have posted 5 times in an hour. New posts open at 14:20. |

## Patterns to apply here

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
- **A named spacing scale** - A small set of named steps makes grouping consistent and reduces arbitrary
                              margins. Verify: Map every gap to a token;
                              inspect the longest and empty cases. Fails
                              when: Every section invents a new 13px or
                              27px gap.

## Anti-patterns to sweep for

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
- **Hover lift on every card** - Universal lift makes every item seem interactive and equally important.
                                 Fix: Use hover feedback only on real
                                 controls and links. Guard: Pointer and
                                 keyboard behavior agree.

## Critique questions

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
- Are native elements doing the accessibility work? Lever: Replace custom roles with semantic HTML where
                                                    p
                                                    o
                                                    s
                                                    s
                                                    i
                                                    b
                                                    l
                                                    e
                                                    .

## Handoff notes

- Ship feed and thread with all moderation states wired.
- Record the critique structure in the content model.
- Hand over the ranking signals with their moderation rules.
- Keep notice templates reviewable in the repo.
