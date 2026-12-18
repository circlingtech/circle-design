# Education Platform: Domain Guide

A deep dive for a course platform for self-paced technical learning. The surface mode is Read; the job
is keep a learner moving from lesson to completed exercise. The audience is motivated beginners who lose
momentum at friction points. Success looks like this: a learner finishes the current lesson, submits the
exercise, and knows exactly what is next.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Read |
| Primary job | keep a learner moving from lesson to completed exercise |
| Audience | motivated beginners who lose momentum at friction points |
| Success condition | a learner finishes the current lesson, submits the exercise, and knows exactly what is next |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **progress as map** - Progress is a persistent map showing done, current, and locked - not a percent
   bar alone. Verify: Cover the numbers; the map alone must show where the learner is.
2. **try-before-read** - Each lesson opens with the exercise the reader will complete. Verify: Read only
   the lesson opener; the goal is explicit.
3. **feedback beside work** - Exercise feedback appears next to the submitted code, not in a separate
   inbox. Verify: Submit an answer; the critique is on the same screen.
4. **streak without guilt** - Continuity is shown calmly; missed days never shame the learner. Verify:
   Skip a day; the return path is encouraging and concrete.

## Color direction

Calm neutral base; one accent for the current lesson and primary action; success styling is restrained
and text-paired. Code blocks keep their own surface in both themes.

## Typography direction

UI face plus mono for code. Lesson body at 17-19px, measure 60-70ch. Exercise prompts use weight and
spacing, not color, to stand apart.

## Layout concept

Two-pane on desktop: lesson content left, exercise and feedback right. Single column on mobile with the
exercise pinned after the concept. The map is always reachable in one tap.

```
+------------+------------------+------------+
| lesson map | lesson content   | exercise   |
| (done,     | concept + example| prompt,    |
|  current,  |                  | editor,    |
|  locked)   |                  | feedback   |
+------------+------------------+------------+
```

## Motion direction

Lesson transitions are a 150ms crossfade; completion checkmarks draw once. No confetti. Reduced motion
makes map changes instant.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| tabs | Lesson / Exercise / Discussion views | `--component tabs` |
| rich-text-editor | Exercise code input with run control | `--component rich-text-editor` |
| accordion | Hint disclosure that does not spoil | `--component accordion` |
| dialog | Destructive actions: reset exercise, leave path | `--component dialog` |
| toast | Run and submit confirmations | `--component notification` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| not-started | Lesson shows estimated time and the skill it unlocks. |
| in-progress | Resume button lands at the exact scroll and exercise state. |
| attempt-failed | Feedback names the failing expectation, keeps the attempt. |
| completed | Checkmark plus the next lesson title, one tap away. |
| locked | Shows the prerequisite lesson as the unlock path. |
| offline | Downloaded lesson works; sync state is visible. |

## Content patterns

- Every lesson states one observable outcome in verb form.
- Examples run as shown; expected output is printed beneath.
- Hints escalate: nudge, then pattern, never the full answer.
- Prerequisites link directly to the lesson, not a glossary.
- Completion copy names the skill gained, not just 'done'.
- Discussion prompts ask for the decision, not the definition.

## Accessibility floor

- Lesson map is a labeled nav with aria-current on the active lesson.
- Exercise editor is a real textarea or a labeled code editor region.
- Run/submit feedback uses polite live regions.
- Keyboard learners can complete a full lesson without a mouse.
- Contrast passes for code tokens, comments, and errors in both themes.
- 200% zoom keeps the two-pane layout stacking without loss.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component rich-text-editor --limit 5
python3 scripts/query_catalog.py --query "code editor" --limit 5
python3 scripts/query_catalog.py --component tabs --stack react --limit 5
```

## Workflow

1. Ground: name the learner, the stuck point, and the moment of momentum.
2. Plan: map-first progress, try-before-read, feedback beside work.
3. Challenge: default-dependency test on gamification badges; justify or cut.
4. Build: one lesson end to end including failed attempt and locked states.
5. Critique: complete the lesson by keyboard, 320px, reduced motion on.
6. Iterate: remove every step that does not serve finishing the exercise.

## Critique checklist

- [ ] Does the map alone show done, current, and locked?
- [ ] Does each lesson open with its exercise?
- [ ] Is feedback beside the submitted work?
- [ ] Do failed attempts keep the learner's input?
- [ ] Is completion one tap from the next lesson?
- [ ] Are hints escalating rather than spoiling?
- [ ] Does the full lesson work by keyboard alone?
- [ ] Would a competitor's logo swap fail this layout?

## Common failures

- Confetti and streaks that shame a missed day.
- Feedback in a separate notifications inbox.
- A percent bar with no map of what remains.
- Locked lessons with no visible unlock path.
- Code blocks that scroll the page sideways on mobile.

## Copy examples

| Weak | Better |
| --- | --- |
| Great job! | Lesson 4 complete: you can now trace a request through middleware. |
| Wrong answer | Not quite - your loop runs before the data loads. Try awaiting the fetch first. |
| Streak lost | Welcome back. Pick up at Lesson 4 - your progress is saved. |
| Locked | Complete 'CSS cascade' to unlock 'Specificity in the wild'. |

## Patterns to apply here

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

## Anti-patterns to sweep for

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

## Critique questions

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
- Which state is missing from the component? Lever: Add the missing state, copy, focus behavior, and
                                             recovery path.
- Does every error explain recovery? Lever: Rewrite errors with cause, preserved data, and one next
                                     step.

## Handoff notes

- Ship the lesson template with all progress states wired.
- Record the hint-escalation policy in the content model.
- Hand over the map component with its aria-current behavior.
- Keep exercise fixtures in the repo for CI smoke tests.
