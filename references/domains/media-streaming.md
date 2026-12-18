# Media Streaming: Domain Guide

A deep dive for a video streaming product's browse and detail experience. The surface mode is
Experience; the job is get a viewer watching the right thing within one minute. The audience is evening
viewers deciding, often on a TV or phone. Success looks like this: a viewer starts an appropriate title,
or finds the saved one, without browsing loops.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Experience |
| Primary job | get a viewer watching the right thing within one minute |
| Audience | evening viewers deciding, often on a TV or phone |
| Success condition | a viewer starts an appropriate title, or finds the saved one, without browsing loops |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **art that tells the story** - Hero art is the title's real key art at generous scale; copy states
   the hook. Verify: Squint at the hero; the title and its genre must be readable instantly.
2. **rows with reasons** - Every row is named by a reason to watch it, not 'Recommended'. Verify: Read
   the row titles alone; each is a distinct reason.
3. **continue is king** - Continue Watching is the first row for returning viewers, with progress.
   Verify: Open the app; resume is one click from anywhere.
4. **quiet chrome** - Navigation disappears when playback starts and returns on intent. Verify: During
   playback, only the controls that matter are present.

## Color direction

Near-black base so artwork carries color; one accent for play and progress; rating/maturity marks use
text plus icon. All overlays on art are scrimmed to keep >= 4.5:1.

## Typography direction

One UI face; title treatments may use the show's own logo as an image with a text fallback. Progress and
durations use tabular figures. Body stays 16px minimum on TV and mobile.

## Layout concept

Browse: hero plus horizontally scrollable named rows. Detail: hero, metadata strip, episodes or related.
Player: full-bleed with controls that fade but never trap focus. 10-foot UI scales targets for remote
navigation.

```
+------------------------------------------------+
| hero: key art, title, hook, [ play ]           |
+------------------------------------------------+
| > continue watching (progress bars)            |
| > because you watched X                        |
| > new this week                                |
+------------------------------------------------+
| detail: metadata, episodes, related            |
+------------------------------------------------+
```

## Motion direction

Hero art may crossfade once; rows never auto-scroll; progress bars update smoothly. Playback transitions
are instant under reduced motion. Nothing animates that delays a play action.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| carousel | Named content rows with keyboard paging | `--component carousel` |
| dialog | Profile gate, maturity confirm | `--component dialog` |
| tabs | Episodes / extras / details | `--component tabs` |
| accordion | Episode synopsis disclosure | `--component accordion` |
| command-palette | Search across titles and people | `--component command-palette` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Hero and first row geometry reserved; no layout jump. |
| no-results | Suggest a genre browse and the full catalog path. |
| unavailable | Title states region or rights limit with an alternative row. |
| playback-error | Inline retry with the failed timestamp preserved. |
| downloaded | Offline badge with storage size and expiry. |
| expired-profile | Kids profile gate with a plain explanation. |

## Content patterns

- Row titles are reasons: 'Because you watched ...', not 'More like this' alone.
- Maturity ratings show the standard mark plus a plain-language summary.
- Episode cards state season, episode number, and duration.
- Descriptions are one hook paragraph, expandable for the full synopsis.
- Availability notes (leaving Dec 31) appear before the play button.
- Search results name why they matched (title, person, genre).

## Accessibility floor

- Rows are labeled regions; items are links with full titles in the name.
- The player's controls are operable by keyboard and remote; focus is visible on dark art.
- Progress has a text equivalent (time remaining) for AT.
- Autoplay is off by default; previews respect reduced motion.
- Captions and audio-description controls are first-class in the player.
- TV targets are at least 44px with a clear focused state.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component carousel --limit 5
python3 scripts/query_catalog.py --query "video player" --limit 5
python3 scripts/query_catalog.py --component dialog --stack react --limit 5
```

## Workflow

1. Ground: name the viewer, the moment (evening, tired), and the decision friction.
2. Plan: real key art, reason-named rows, continue-first for returners.
3. Challenge: similar-prompt test against three streaming homepages.
4. Build: browse plus one detail page including playback-error and unavailable states.
5. Critique: remote/keyboard walk, scrim contrast on art, 320px row paging.
6. Iterate: cut whatever delays the play action by one click.

## Critique checklist

- [ ] Is Continue Watching the first row for returners?
- [ ] Does every row title state a reason?
- [ ] Is text over art scrimmed to >= 4.5:1?
- [ ] Are player controls keyboard and remote operable?
- [ ] Does reduced motion remove previews and autoplay?
- [ ] Do availability notes precede the play button?
- [ ] Do rows page horizontally without trapping focus?
- [ ] Would a competitor's logo swap fail this layout?

## Common failures

- Infinite undifferentiated recommendation rows.
- White text on untreated key art.
- Auto-advancing hero carousels over the play button.
- Focus that vanishes on dark surfaces.
- Ratings as color-only dots.

## Copy examples

| Weak | Better |
| --- | --- |
| Recommended for you | Because you watched 'Harbor Lights' - slow-burn mysteries |
| Play | Play S2 E1 - 48 min, subtitles available |
| Unavailable | Not available in your region. Similar titles are in this row. |
| Leaving | Leaving Dec 31 - add to My List to get a reminder |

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

- Ship browse and detail with all availability states wired.
- Record the row-naming taxonomy in the content model.
- Hand over the player control pattern with its focus spec on dark art.
- Keep scrim contrast pairs in assets/contrast-pairs.json.
