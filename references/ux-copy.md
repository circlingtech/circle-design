# UX Copy

Words in an interface exist for one reason: to make it easier to understand and use. They are design content, not decoration.

## Voice principles

- Write from the user's perspective: name things by what users understand, not how the system is built ("Notifications", not "Webhook config").
- Active voice by default. A CTA says exactly what happens: "Save changes" - not "Submit".
- One name per concept through the whole flow: the button that says "Publish" produces a toast that says "Published".
- Sentence case. Plain verbs. No filler.
- Tone matches the brand and audience, but clarity always wins over cleverness.
- One job per element: a label labels, a description describes, an error explains.

## Patterns that work

**Buttons**: verb + object. "Create project", "Send invite", "Delete 3 files".
**Links**: describe the destination - "View pricing" not "Click here".
**Labels**: short noun phrases, consistent grammar across a form.
**Helper text**: the constraint or reason, before the mistake ("Used in your public URL").
**Errors**: what happened + how to fix + keep going.

> Bad: "Something went wrong."
> Better: "We couldn't save your changes - the connection dropped. Try again; your draft is kept."

**Empty states**: what this space is for + one action.
> "No invoices yet. Create your first invoice to get paid."

**Success**: brief and specific - "Invite sent to maya@studio.com".
**Destructive confirmations**: name the object and the consequence - "Delete 'Q3 report'? Shared links will stop working. This can't be undone."
**Loading**: "Saving...", "Fetching 240 rows..." - honest about what is happening.

## Microcopy matrix

| Context | Write | Avoid |
| --- | --- | --- |
| Onboarding step | "Connect your calendar" + why it helps | Feature tours with no task |
| Permission prompt | "We need camera access to scan receipts" | "Allow access?" |
| Auth error | "That password doesn't match this email." | "Invalid credentials." |
| Search no-results | "No matches for 'platen'. Try a shorter word or browse all." | "0 results found." |
| Rate limit | "You've hit today's limit. It resets at 9am." | "429 Too Many Requests" |
| Offline | "You're offline. Changes will sync when you reconnect." | "Network error." |
| Destructive | "Delete 12 files? They go to Trash for 30 days." | "Are you sure?" |
| Billing | "Your card expires 03/27 - update it to avoid interruption." | "Payment issue." |
| Success toast | "Published to staging." | "Success!" |
| Long-running | "Rendering 3 of 12 pages..." | "Please wait..." |
| Upsell | "Team plans include shared drafts. See plans" | "Upgrade now!!!" |

## Numbers, dates, units

- Format for the reader's locale; keep one format across the product.
- Use tabular figures where numbers align; include units ("1.2 GB", "3 min read").
- Relative time for recency ("2 min ago") with absolute on hover; absolute for history.
- Never invent precision ("99.9%") unless the system actually measures it.

## Tone matching

| Context | Register |
| --- | --- |
| Serious product (finance, health, legal) | Sober, precise, zero jokes in errors |
| Playful consumer app | Warm, light, wit allowed - never in blocking errors |
| Developer tool | Terse, technical, exact - developers hate marketing in docs |
| Editorial / cultural | Voice forward, but still legible |

## Internationalization

- Write for translation: short sentences, no idioms, no concatenation ("1 item" + "s").
- Leave room for long strings; never bake text into images.
- Avoid culture-specific references in errors and empty states.

## Content-first design

- Design with real content: real names, numbers, error messages, longest-case strings.
- If content is missing, write plausible, specific fiction - not lorem ipsum.
- Test with ugly content: very long titles, 0 items, 10,000 items, emoji, RTL.

## Anti-tells

- "Elevate your workflow", "Seamlessly integrate", "Unleash", "Revolutionize", "Next-gen", "AI-powered" as a feature.
- Exclamation marks in system messages.
- Apologizing errors ("Oops! Sorry :(") with no information.
- Cute empty states that don't say what to do.
- Marketing voice inside a tool ("Supercharge your settings!").
- ALL-CAPS for emphasis in running text.
- Placeholder as label; label as tooltip; tooltip as the only place a constraint lives.

## Quick checklist

- Can a new user understand every label without domain knowledge?
- Is the same concept named the same way everywhere?
- Does every error say how to recover?
- Would a senior colleague cut 30% of these words? Cut them.
