# Documentation Site: Domain Guide

A deep dive for technical documentation for a developer tool. The surface mode is Read; the job is
answer one narrow question and get the reader to a working answer. The audience is developers mid-task,
scanning, often mid-error. Success looks like this: a reader finds the answer, copies a working snippet,
and leaves without opening a ticket.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Read |
| Primary job | answer one narrow question and get the reader to a working answer |
| Audience | developers mid-task, scanning, often mid-error |
| Success condition | a reader finds the answer, copies a working snippet, and leaves without opening a ticket |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **answer-first article** - The first screen states the answer; context and caveats follow beneath it.
   Verify: Hide everything below the fold; the answer must still be complete.
2. **persistent map** - A sidebar tree plus on-page TOC keeps position visible during long scrolls.
   Verify: Scroll 80% down; the sidebar must still show where you are.
3. **versioned truth** - Every page declares version, last-verified date, and prerequisites. Verify:
   Check any snippet; its version context is one glance away.
4. **copyable proof** - Every code block runs as shown, with language, filename, and copy control.
   Verify: Paste any block into a clean environment without edits.

## Color direction

One neutral ramp for chrome, one accent for links and the current nav item. Code blocks get their own
surface token so light/dark themes never invert them accidentally. Focus rings use the accent at >= 3:1
against both surfaces.

## Typography direction

UI face plus a mono face for code and inline identifiers. Body measure 65-75ch. Headings use a stepping
scale so the TOC outline matches the visual outline. Inline code gets a tinted background, not just a
font change.

## Layout concept

Three columns on wide screens: nav tree, article, on-page TOC. Below 960px the TOC collapses to a
disclosure; below 720px nav becomes a drawer. Code blocks scroll horizontally inside themselves, never
the page.

```
+------------+---------------------------+----------+
| nav tree   | article                   | on-page  |
| (sticky)   |  h1 + answer              | TOC      |
|            |  code blocks + callouts   | (sticky) |
|            |  prev/next footer         |          |
+------------+---------------------------+----------+
```

## Motion direction

Almost none. Anchor jumps smooth-scroll only when reduced motion is off; the TOC active indicator moves
instantly. Copy-button feedback is a 150ms label swap. Search results render without animation.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| tabs | Version or language switching without page reload | `--component tabs` |
| accordion | FAQ and troubleshooting disclosure | `--component accordion` |
| code-block | Filename, language, copy control, line highlights | `--query "code block"` |
| command-palette | Keyboard search across docs | `--component command-palette` |
| callout | Warning/note with icon + text, not color alone | `--query callout` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Show article chrome immediately; content streams in place. |
| empty-search | Suggest rephrased terms and link the getting-started page. |
| 404 | Explain the page moved with search and the nav tree, not a bare error. |
| outdated | Banner with last-verified date and a link to the current version. |
| snippet-error | Inline note under the block with the fix, kept in the repo. |
| offline | Serve the last cached article with a visible stale marker. |

## Content patterns

- Start with the verb-form question the reader typed: 'How do I ...'.
- Prerequisites appear before the first command, not in a footnote.
- Every command shows its expected output so readers can verify.
- Warn before irreversible steps with the exact consequence.
- Link the concept page once; repeat the snippet, not the explanation.
- Date every 'as of' claim next to the version selector.

## Accessibility floor

- Semantic article/nav/aside landmarks; heading levels never skip.
- Skip link to content is the first focusable element.
- Code blocks are scrollable regions with tabindex=0 and an accessible name.
- The on-page TOC marks the current section with aria-current.
- Search combobox follows the ARIA combobox pattern with live result counts.
- Anchor targets scroll into view without hiding under the sticky header.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component tabs --stack react --limit 5
python3 scripts/query_catalog.py --query "documentation" --limit 5
python3 scripts/query_catalog.py --query "search" --stack react --limit 5
```

## Workflow

1. Ground: list the top ten questions support actually receives.
2. Plan: answer-first template, version banner, three-column shell.
3. Challenge: similar-prompt test against the default docs template.
4. Build: one complete article end to end, including error and offline states.
5. Critique: task-completion walk with a first-time reader; copy/paste every snippet.
6. Iterate: rewrite whatever confused the reader; re-run the walk.

## Critique checklist

- [ ] Is the answer visible before any scroll on the target page?
- [ ] Does every snippet state version and prerequisites?
- [ ] Is the measure within 65-75 characters at max width?
- [ ] Does the nav show current position at every scroll depth?
- [ ] Are code blocks independently scrollable with visible focus?
- [ ] Does search empty-state offer a real next step?
- [ ] Is the 404 page a recovery path, not a dead end?
- [ ] Would the layout survive a competitor's logo swap?

## Common failures

- A hero image pushing the answer below the fold.
- Code blocks that scroll the whole page sideways.
- Version selectors that silently show wrong-version snippets.
- Dead prev/next links at the start and end of a section.
- Anchor jumps that land under the sticky header.

## Copy examples

| Weak | Better |
| --- | --- |
| Learn more | How retries work: exponential backoff after the 2nd failure |
| Coming soon | This page covers v3.2. For v3.0, see the migration guide. |
| Error 404 | That page moved. Search the docs or start with Getting started. |
| Note | Requires the CLI v2.4+ - run `tool --version` to check. |

## Patterns to apply here

- **State change, not just a toast** - Completion should alter the interface, not merely announce
                                       itself. Verify: Finish the
                                       primary action and observe
                                       the resulting object or
                                       status. Fails when: A
                                       toast disappears and the
                                       user cannot tell what
                                       changed.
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

## Anti-patterns to sweep for

- **Glassmorphism on every panel** - Transparency reduces contrast and makes elevation inconsistent.
                                     Fix: Use opaque surfaces with
                                     one elevation language. Guard:
                                     Text remains legible over
                                     every approved background.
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

## Critique questions

- Is the primary action unique in this view? Lever: Demote competing actions and keep one clear next
                                             step.
- What happens with zero items and 10,000 items? Lever: Design the empty path, paging or virtualization,
                                                 and
                                                 stable
                                                 totals
                                                 .
- Is the longest title survivable? Lever: Set wrapping, min-width: 0, and a longest-case screenshot.
- Did the plan change after the challenge step? Lever: Record the critique-driven revision in the design
                                                plan.
- What evidence would falsify this direction? Lever: Run the named test before defending the direction.

## Handoff notes

- Ship the article template with its states as a component.
- Keep the snippet inventory in the repo so CI can smoke-test commands.
- Record the version-banner policy in the design system doc.
- Hand over the search index format with the UI.
