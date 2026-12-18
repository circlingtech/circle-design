# E-commerce Storefront: Domain Guide

A deep dive for a direct-to-consumer store for a single product line. The surface mode is Persuade; the
job is move a hesitant visitor from interest to a confident purchase. The audience is first-time buyers
comparing options on a phone. Success looks like this: the buyer understands the offer, trusts the
terms, and completes checkout without surprises.

## Facts at a glance

| Field | Value |
| --- | --- |
| Mode | Persuade |
| Primary job | move a hesitant visitor from interest to a confident purchase |
| Audience | first-time buyers comparing options on a phone |
| Success condition | the buyer understands the offer, trusts the terms, and completes checkout without surprises |

## Signature directions

Each direction is one memorable decision. Pick one and keep everything else quiet around it.

1. **product-first hero** - The product in use owns the viewport; copy states the one differentiator,
   not three claims. Verify: Squint at 320px; the product must still be recognizable.
2. **honest comparison** - Specs and fit are compared in aligned rows, not three equal marketing cards.
   Verify: Ask a reader to find one attribute across options; it takes one glance.
3. **trust near the decision** - Shipping, returns, and warranty sit beside the buy button, not in the
   footer. Verify: Screenshot the add-to-cart moment; terms are visible without scrolling.
4. **one accent path** - The buy action is the only filled accent button on the page. Verify: Count
   filled accent buttons in the viewport; the answer must be one.

## Color direction

Neutral canvas so product photography carries color. One accent reserved for purchase actions and stock
status. Sale styling uses text + badge, never a second accent. Contrast pairs are checked on image
overlays with the lightest approved photo.

## Typography direction

Display face only for the product name; everything else one UI face. Prices use tabular numerals. Body
measure stays tight for mobile scanning; spec tables get mono figures for alignment.

## Layout concept

Mobile-first single column: product, proof, variants, terms, related. Desktop adds a sticky media
gallery left, decision column right. The buy bar pins to the bottom on mobile once the inline CTA
scrolls away - one persistent action, not two competing ones.

```
+----------------+------------------------+
| media gallery  | title, price, variants |
| (sticky on     | stock + terms inline   |
|  desktop)      | [ add to cart ]        |
|                | trust row              |
+----------------+------------------------+
| proof: reviews, specs table, shipping    |
+------------------------------------------+
```

## Motion direction

Variant switches crossfade the image in 120ms; the cart count nudges once on add. No carousels auto-
advance. Reduced motion makes variant swaps instant. Page transitions stay native.

## Component strategy

Query the offline catalog for these roles rather than loading 1,000+ entries into context. Record the
chosen id, license, and one-sentence reason in the design plan.

| Component | Why it matters here | Catalog query |
| --- | --- | --- |
| image-gallery | Thumb strip, zoom, keyboard arrows | `--component carousel` |
| select | Size/variant pickers with stock state | `--component select` |
| accordion | Shipping, returns, size guide | `--component accordion` |
| toast | Add-to-cart confirmation with a link to cart | `--component notification` |
| data-table | Spec comparison at desktop widths | `--component data-table` |

## States and edge cases

Ship these with the feature, not after it.

| State | What the user sees |
| --- | --- |
| loading | Reserve image aspect-ratio; text and price render first. |
| out-of-stock | Variant disables with a restock notice, not a dead button. |
| sale | Original price struck through with the discount stated in text. |
| cart-empty | Show the last viewed product and one continue-shopping path. |
| payment-error | Inline on the field with the issuer's reason; form keeps input. |
| promo-invalid | Explain which code failed and why; keep the cart intact. |

## Content patterns

- Lead with the specific difference: material, fit, or guarantee.
- Sizes link to a real guide with measurements, not 'true to size'.
- Shipping estimate states a date range before checkout, not after.
- Reviews show rating distribution and verified-purchase marks.
- Stock messages are honest: '3 left' only when the data says so.
- Fine print is readable at 14px; contrast never sacrificed for style.

## Accessibility floor

- Variant radios are a real radio group with fieldset and legend.
- Price changes announce via polite live region on variant switch.
- Images have alt text describing the product, not 'image1.jpg'.
- The mobile buy bar does not cover focused inputs at 200% zoom.
- Focus moves to the cart confirmation, not nowhere.
- All controls meet 44px touch targets with visible focus.

## Catalog queries

```bash
python3 scripts/query_catalog.py --component select --stack react --limit 5
python3 scripts/query_catalog.py --query "product gallery" --limit 5
python3 scripts/query_catalog.py --component form --stack react --limit 5
```

## Workflow

1. Ground: name the product, the buyer's doubt, and the proof that resolves it.
2. Plan: product-first hero, aligned spec rows, trust-near-decision.
3. Challenge: similar-prompt test against the default store template.
4. Build: PDP end to end including variant, stock, and payment-error states.
5. Critique: 320px purchase walk, contrast on image overlays, keyboard variant test.
6. Iterate: fix the biggest surprise between add-to-cart and order review.

## Critique checklist

- [ ] Is exactly one filled accent button visible per viewport?
- [ ] Do shipping and returns appear beside the buy action?
- [ ] Does the spec comparison survive a grayscale screenshot?
- [ ] Are variant controls real radios with visible focus?
- [ ] Does the payment-error state preserve all input?
- [ ] Is the mobile buy bar out of the way at 200% zoom?
- [ ] Do prices and totals use tabular numerals?
- [ ] Would a competitor's logo swap fail this page?

## Common failures

- Three equal feature cards replacing the actual product story.
- Auto-advancing carousels hiding the buy action.
- Placeholder-only variant labels that vanish when selected.
- Trust badges in the footer, far from the decision.
- Rainbow sale styling that fails contrast on photography.

## Copy examples

| Weak | Better |
| --- | --- |
| Free shipping! | Free standard shipping on orders over $50 - arrives Dec 18-20 |
| Hurry! | 3 left in Slate/M - restock expected Jan 4 |
| Buy now | Add to cart - $128, ships free, 30-day returns |
| Error | Card declined (do_not_honor). Your cart is saved - try another card. |

## Patterns to apply here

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
- **A single accent with one job** - Scarcity lets the accent point to the one action or state that
                                     matters. Verify: Count accent
                                     uses in one viewport; each
                                     should share the same meaning.
                                     Fails when: The same color
                                     marks links, borders, icons,
                                     charts, and decoration.
- **Real content before decoration** - Actual strings, numbers, and states reveal whether the structure
                                       works. Verify: Replace
                                       lorem text with long,
                                       empty, error, and
                                       translated content. Fails
                                       when: The layout collapses
                                       as soon as a realistic
                                       title appears.

## Anti-patterns to sweep for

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
- **Invented 99.9% proof** - Unsupported precision destroys trust instantly. Fix: Replace with a
                             sourced, dated, and scoped claim or remove it.
                             Guard: A reviewer can find the denominator and
                             source.
- **Placeholder text used as a label** - Placeholder labels vanish and fail autofill and translation.
                                         Fix: Use a persistent
                                         label plus concise
                                         helper text. Guard:
                                         The field remains
                                         understandable when
                                         filled.

## Critique questions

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
- Is the contrast checked on hover? Lever: Calculate the hover and focus pairs, not just the resting
                                    pair.
- Does the dark mode re-derive elevation? Lever: Rebuild surfaces, borders, and shadows from the
                                          semantic token
                                          layer.

## Handoff notes

- Ship the PDP with all variant and payment states wired to fixtures.
- Record the trust-copy placement in the design plan.
- Hand over the price formatting helper with the tabular-numeral spec.
- Keep the spec-table alignment rules in the design system doc.
