# Appendix: 540 Checkable Design Patterns

Use this as a decision vocabulary. A pattern is useful only when the brief gives it a reason; each entry
names the job to protect, a check, a failure mode, and a context-specific guard.

## A Landing Page

For a landing page, protect the product mechanism and one conversion. The stress case is a long
headline, missing screenshot, and three competing CTAs; the review evidence is a first-viewport
screenshot at 320px and 1280px plus a three-second test with a stranger.

1. **One Focal Point Per Viewport — A Landing Page**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the product mechanism and one conversion; a long headline, missing
          screenshot, and three competing CTAs should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

2. **A Named Spacing Scale — A Landing Page**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the product mechanism and one conversion; a long headline, missing
          screenshot, and three competing CTAs should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: Every section invents a new 13px or 27px gap.

3. **A Single Accent With One Job — A Landing Page**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

4. **Real Content Before Decoration — A Landing Page**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: The layout collapses as soon as a realistic title appears.

5. **A Signature That Survives The Swap Test — A Landing Page**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: Only the palette and copy distinguish it from a competitor.

6. **Explicit States For Every Component — A Landing Page**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the product mechanism and one conversion; a long headline, missing
          screenshot, and three competing CTAs should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a first-viewport screenshot at
             320px and 1280px plus a three-second test with a stranger. Context guard: let
             the product mechanism own the viewport and sequence proof beneath it.
   - Fails when: The happy path is polished and the error path is an afterthought.

7. **Contrast Checked In Every State — A Landing Page**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the product mechanism and one conversion; a long headline, missing screenshot, and
          three competing CTAs should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: Only resting body text passes while the muted error text fails.

8. **Logical Dom Order — A Landing Page**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a first-viewport screenshot at
             320px and 1280px plus a three-second test with a stranger. Context guard: let
             the product mechanism own the viewport and sequence proof beneath it.
   - Fails when: Visual reordering sends focus to an unrelated control.

9. **A Clear Ending To The Page — A Landing Page**
   - Use: A clear ending gives the visitor a decision point. Here, protect the product mechanism and one
          conversion; a long headline, missing screenshot, and three competing CTAs should not
          change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: The page just keeps generating sections with no close.

10. **Structure Over Ornament — A Landing Page**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the product mechanism and one conversion; a long headline, missing
          screenshot, and three competing CTAs should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             first-viewport screenshot at 320px and 1280px plus a three-second test with a
             stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

11. **Wireframes Before Css — A Landing Page**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a first-
             viewport screenshot at 320px and 1280px plus a three-second test with a
             stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: The first layout idea is implemented without a counter-proposal.

12. **Content-Driven Breakpoints — A Landing Page**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             first-viewport screenshot at 320px and 1280px plus a three-second test with a
             stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: Three media queries are copied from a framework with no observed failure.

13. **Designed Empty States — A Landing Page**
   - Use: Zero data is the first real experience for many users. Here, protect the product mechanism and
          one conversion; a long headline, missing screenshot, and three competing CTAs should
          not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a first-
             viewport screenshot at 320px and 1280px plus a three-second test with a
             stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

14. **Errors That Explain Recovery — A Landing Page**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: Something went wrong replaces the user's work and offers no path.

15. **Reduced Motion As A Design — A Landing Page**
   - Use: The non-animated version must still explain the state change. Here, protect the product
          mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a first-viewport screenshot
             at 320px and 1280px plus a three-second test with a stranger. Context guard:
             let the product mechanism own the viewport and sequence proof beneath it.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

16. **Native Elements First — A Landing Page**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the product
          mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

17. **One Icon Drawing System — A Landing Page**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a first-
             viewport screenshot at 320px and 1280px plus a three-second test with a
             stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

18. **Tabular Numerals For Data — A Landing Page**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the product
          mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a first-viewport screenshot at 320px
             and 1280px plus a three-second test with a stranger. Context guard: let the
             product mechanism own the viewport and sequence proof beneath it.
   - Fails when: A live counter shifts the row on every update.

19. **Semantic Color Naming — A Landing Page**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a first-viewport screenshot at
             320px and 1280px plus a three-second test with a stranger. Context guard: let
             the product mechanism own the viewport and sequence proof beneath it.
   - Fails when: Every project starts with the same purple gradient.

20. **Bounded Line Length — A Landing Page**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the product mechanism and
          one conversion; a long headline, missing screenshot, and three competing CTAs should
          not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a first-viewport screenshot at
             320px and 1280px plus a three-second test with a stranger. Context guard: let
             the product mechanism own the viewport and sequence proof beneath it.
   - Fails when: A paragraph spans the full 1600px viewport.

21. **Reflow At 320 Pixels — A Landing Page**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: The primary action moves offscreen or text is clipped.

22. **Visible Focus Everywhere — A Landing Page**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the product mechanism and
          one conversion; a long headline, missing screenshot, and three competing CTAs should
          not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: outline:none removes the only visible focus cue.

23. **Aligned Attribute Rows — A Landing Page**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the product mechanism
          and one conversion; a long headline, missing screenshot, and three competing CTAs
          should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a first-viewport screenshot at
             320px and 1280px plus a three-second test with a stranger. Context guard: let
             the product mechanism own the viewport and sequence proof beneath it.
   - Fails when: Three cards repeat the same prose and hide the differences.

24. **Persistent Visible Labels — A Landing Page**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a first-viewport screenshot at 320px
             and 1280px plus a three-second test with a stranger. Context guard: let the
             product mechanism own the viewport and sequence proof beneath it.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

25. **State Change, Not Just A Toast — A Landing Page**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the product
          mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: A toast disappears and the user cannot tell what changed.

26. **Real Loading Shapes — A Landing Page**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

27. **Controlled Contrast Over Imagery — A Landing Page**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a first-viewport screenshot at 320px
             and 1280px plus a three-second test with a stranger. Context guard: let the
             product mechanism own the viewport and sequence proof beneath it.
   - Fails when: White text lands on a pale photograph and fails contrast.

28. **Sourced Numbers — A Landing Page**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the product
          mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a first-viewport
             screenshot at 320px and 1280px plus a three-second test with a stranger.
             Context guard: let the product mechanism own the viewport and sequence proof
             beneath it.
   - Fails when: 99.9% appears with no denominator or source.

29. **Recorded Design Decisions — A Landing Page**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          product mechanism and one conversion; a long headline, missing screenshot, and three
          competing CTAs should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a first-viewport screenshot at 320px and 1280px plus a three-second test
             with a stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: The mood board changes daily and no one remembers why.

30. **One Orchestrated Motion Moment — A Landing Page**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the product mechanism and one conversion; a long headline, missing screenshot, and
          three competing CTAs should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a first-
             viewport screenshot at 320px and 1280px plus a three-second test with a
             stranger. Context guard: let the product mechanism own the viewport and
             sequence proof beneath it.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Dashboard

For a dashboard, protect the top exception and the next safe action. The stress case is a spike day with
10,000 rows and one stale value; the review evidence is a keyboard walk through the exception queue and
a screenshot with real data.

31. **One Focal Point Per Viewport — A Dashboard**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the top exception and the next safe action; a spike day with 10,000 rows and
          one stale value should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

32. **A Named Spacing Scale — A Dashboard**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the top exception and the next safe action; a spike day with 10,000 rows and
          one stale value should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a keyboard walk through
             the exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: Every section invents a new 13px or 27px gap.

33. **A Single Accent With One Job — A Dashboard**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

34. **Real Content Before Decoration — A Dashboard**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: The layout collapses as soon as a realistic title appears.

35. **A Signature That Survives The Swap Test — A Dashboard**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: Only the palette and copy distinguish it from a competitor.

36. **Explicit States For Every Component — A Dashboard**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the top exception and the next safe action; a spike day with 10,000 rows and
          one stale value should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: The happy path is polished and the error path is an afterthought.

37. **Contrast Checked In Every State — A Dashboard**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the top exception and the next safe action; a spike day with 10,000 rows and one
          stale value should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a keyboard walk through
             the exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: Only resting body text passes while the muted error text fails.

38. **Logical Dom Order — A Dashboard**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          top exception and the next safe action; a spike day with 10,000 rows and one stale
          value should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: Visual reordering sends focus to an unrelated control.

39. **A Clear Ending To The Page — A Dashboard**
   - Use: A clear ending gives the visitor a decision point. Here, protect the top exception and the
          next safe action; a spike day with 10,000 rows and one stale value should not change
          the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a keyboard walk through
             the exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: The page just keeps generating sections with no close.

40. **Structure Over Ornament — A Dashboard**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the top exception and the next safe action; a spike day with 10,000 rows and
          one stale value should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             keyboard walk through the exception queue and a screenshot with real data.
             Context guard: keep the exception rail stable and let charts explain causes
             rather than decorate the shell.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

41. **Wireframes Before Css — A Dashboard**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          top exception and the next safe action; a spike day with 10,000 rows and one stale
          value should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a keyboard
             walk through the exception queue and a screenshot with real data. Context
             guard: keep the exception rail stable and let charts explain causes rather
             than decorate the shell.
   - Fails when: The first layout idea is implemented without a counter-proposal.

42. **Content-Driven Breakpoints — A Dashboard**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             keyboard walk through the exception queue and a screenshot with real data.
             Context guard: keep the exception rail stable and let charts explain causes
             rather than decorate the shell.
   - Fails when: Three media queries are copied from a framework with no observed failure.

43. **Designed Empty States — A Dashboard**
   - Use: Zero data is the first real experience for many users. Here, protect the top exception and the
          next safe action; a spike day with 10,000 rows and one stale value should not change
          the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

44. **Errors That Explain Recovery — A Dashboard**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: Something went wrong replaces the user's work and offers no path.

45. **Reduced Motion As A Design — A Dashboard**
   - Use: The non-animated version must still explain the state change. Here, protect the top exception
          and the next safe action; a spike day with 10,000 rows and one stale value should
          not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

46. **Native Elements First — A Dashboard**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a keyboard walk through
             the exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

47. **One Icon Drawing System — A Dashboard**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a keyboard
             walk through the exception queue and a screenshot with real data. Context
             guard: keep the exception rail stable and let charts explain causes rather
             than decorate the shell.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

48. **Tabular Numerals For Data — A Dashboard**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the top exception
          and the next safe action; a spike day with 10,000 rows and one stale value should
          not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: A live counter shifts the row on every update.

49. **Semantic Color Naming — A Dashboard**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: Every project starts with the same purple gradient.

50. **Bounded Line Length — A Dashboard**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the top exception and the
          next safe action; a spike day with 10,000 rows and one stale value should not change
          the decision.
   - Verify: Measure the body column at the widest supported width. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: A paragraph spans the full 1600px viewport.

51. **Reflow At 320 Pixels — A Dashboard**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: The primary action moves offscreen or text is clipped.

52. **Visible Focus Everywhere — A Dashboard**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the top exception and the
          next safe action; a spike day with 10,000 rows and one stale value should not change
          the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a keyboard walk through
             the exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: outline:none removes the only visible focus cue.

53. **Aligned Attribute Rows — A Dashboard**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the top exception and
          the next safe action; a spike day with 10,000 rows and one stale value should not
          change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a keyboard walk through the
             exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: Three cards repeat the same prose and hide the differences.

54. **Persistent Visible Labels — A Dashboard**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a keyboard walk through the exception
             queue and a screenshot with real data. Context guard: keep the exception rail
             stable and let charts explain causes rather than decorate the shell.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

55. **State Change, Not Just A Toast — A Dashboard**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the top
          exception and the next safe action; a spike day with 10,000 rows and one stale value
          should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: A toast disappears and the user cannot tell what changed.

56. **Real Loading Shapes — A Dashboard**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          top exception and the next safe action; a spike day with 10,000 rows and one stale
          value should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

57. **Controlled Contrast Over Imagery — A Dashboard**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          top exception and the next safe action; a spike day with 10,000 rows and one stale
          value should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a keyboard walk through the exception
             queue and a screenshot with real data. Context guard: keep the exception rail
             stable and let charts explain causes rather than decorate the shell.
   - Fails when: White text lands on a pale photograph and fails contrast.

58. **Sourced Numbers — A Dashboard**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the top exception
          and the next safe action; a spike day with 10,000 rows and one stale value should
          not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a keyboard walk through
             the exception queue and a screenshot with real data. Context guard: keep the
             exception rail stable and let charts explain causes rather than decorate the
             shell.
   - Fails when: 99.9% appears with no denominator or source.

59. **Recorded Design Decisions — A Dashboard**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          top exception and the next safe action; a spike day with 10,000 rows and one stale
          value should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a keyboard walk through the exception queue and a screenshot with real
             data. Context guard: keep the exception rail stable and let charts explain
             causes rather than decorate the shell.
   - Fails when: The mood board changes daily and no one remembers why.

60. **One Orchestrated Motion Moment — A Dashboard**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the top exception and the next safe action; a spike day with 10,000 rows and one
          stale value should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a keyboard walk
             through the exception queue and a screenshot with real data. Context guard:
             keep the exception rail stable and let charts explain causes rather than
             decorate the shell.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Documentation Article

For a documentation article, protect one narrow question and a working answer. The stress case is a long
code sample, multiple versions, and a missing prerequisite; the review evidence is a task-completion
walk with a first-time reader plus copy/paste of the example.

61. **One Focal Point Per Viewport — A Documentation Article**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one narrow question and a working answer; a long code sample, multiple
          versions, and a missing prerequisite should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a task-completion
             walk with a first-time reader plus copy/paste of the example. Context guard:
             put the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

62. **A Named Spacing Scale — A Documentation Article**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one narrow question and a working answer; a long code sample, multiple
          versions, and a missing prerequisite should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: Every section invents a new 13px or 27px gap.

63. **A Single Accent With One Job — A Documentation Article**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a task-
             completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

64. **Real Content Before Decoration — A Documentation Article**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a task-completion
             walk with a first-time reader plus copy/paste of the example. Context guard:
             put the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: The layout collapses as soon as a realistic title appears.

65. **A Signature That Survives The Swap Test — A Documentation Article**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a task-completion
             walk with a first-time reader plus copy/paste of the example. Context guard:
             put the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: Only the palette and copy distinguish it from a competitor.

66. **Explicit States For Every Component — A Documentation Article**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one narrow question and a working answer; a long code sample, multiple
          versions, and a missing prerequisite should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a task-completion walk with a
             first-time reader plus copy/paste of the example. Context guard: put the
             answer first, keep navigation persistent, and attach version and prerequisite
             notes.
   - Fails when: The happy path is polished and the error path is an afterthought.

67. **Contrast Checked In Every State — A Documentation Article**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one narrow question and a working answer; a long code sample, multiple versions, and
          a missing prerequisite should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: Only resting body text passes while the muted error text fails.

68. **Logical Dom Order — A Documentation Article**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a task-completion walk with a
             first-time reader plus copy/paste of the example. Context guard: put the
             answer first, keep navigation persistent, and attach version and prerequisite
             notes.
   - Fails when: Visual reordering sends focus to an unrelated control.

69. **A Clear Ending To The Page — A Documentation Article**
   - Use: A clear ending gives the visitor a decision point. Here, protect one narrow question and a
          working answer; a long code sample, multiple versions, and a missing prerequisite
          should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: The page just keeps generating sections with no close.

70. **Structure Over Ornament — A Documentation Article**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one narrow question and a working answer; a long code sample, multiple
          versions, and a missing prerequisite should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             task-completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

71. **Wireframes Before Css — A Documentation Article**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a task-
             completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: The first layout idea is implemented without a counter-proposal.

72. **Content-Driven Breakpoints — A Documentation Article**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a task-
             completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: Three media queries are copied from a framework with no observed failure.

73. **Designed Empty States — A Documentation Article**
   - Use: Zero data is the first real experience for many users. Here, protect one narrow question and a
          working answer; a long code sample, multiple versions, and a missing prerequisite
          should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a task-
             completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

74. **Errors That Explain Recovery — A Documentation Article**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a task-completion
             walk with a first-time reader plus copy/paste of the example. Context guard:
             put the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: Something went wrong replaces the user's work and offers no path.

75. **Reduced Motion As A Design — A Documentation Article**
   - Use: The non-animated version must still explain the state change. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a task-completion walk with a
             first-time reader plus copy/paste of the example. Context guard: put the
             answer first, keep navigation persistent, and attach version and prerequisite
             notes.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

76. **Native Elements First — A Documentation Article**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

77. **One Icon Drawing System — A Documentation Article**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a task-
             completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

78. **Tabular Numerals For Data — A Documentation Article**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a task-completion walk with a first-
             time reader plus copy/paste of the example. Context guard: put the answer
             first, keep navigation persistent, and attach version and prerequisite notes.
   - Fails when: A live counter shifts the row on every update.

79. **Semantic Color Naming — A Documentation Article**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a task-completion walk with a
             first-time reader plus copy/paste of the example. Context guard: put the
             answer first, keep navigation persistent, and attach version and prerequisite
             notes.
   - Fails when: Every project starts with the same purple gradient.

80. **Bounded Line Length — A Documentation Article**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one narrow question and a
          working answer; a long code sample, multiple versions, and a missing prerequisite
          should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a task-completion walk with a
             first-time reader plus copy/paste of the example. Context guard: put the
             answer first, keep navigation persistent, and attach version and prerequisite
             notes.
   - Fails when: A paragraph spans the full 1600px viewport.

81. **Reflow At 320 Pixels — A Documentation Article**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: The primary action moves offscreen or text is clipped.

82. **Visible Focus Everywhere — A Documentation Article**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one narrow question and a
          working answer; a long code sample, multiple versions, and a missing prerequisite
          should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: outline:none removes the only visible focus cue.

83. **Aligned Attribute Rows — A Documentation Article**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one narrow question and
          a working answer; a long code sample, multiple versions, and a missing prerequisite
          should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a task-completion walk with a
             first-time reader plus copy/paste of the example. Context guard: put the
             answer first, keep navigation persistent, and attach version and prerequisite
             notes.
   - Fails when: Three cards repeat the same prose and hide the differences.

84. **Persistent Visible Labels — A Documentation Article**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a task-completion walk with a first-
             time reader plus copy/paste of the example. Context guard: put the answer
             first, keep navigation persistent, and attach version and prerequisite notes.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

85. **State Change, Not Just A Toast — A Documentation Article**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a task-completion
             walk with a first-time reader plus copy/paste of the example. Context guard:
             put the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: A toast disappears and the user cannot tell what changed.

86. **Real Loading Shapes — A Documentation Article**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a task-completion
             walk with a first-time reader plus copy/paste of the example. Context guard:
             put the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

87. **Controlled Contrast Over Imagery — A Documentation Article**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a task-completion walk with a first-
             time reader plus copy/paste of the example. Context guard: put the answer
             first, keep navigation persistent, and attach version and prerequisite notes.
   - Fails when: White text lands on a pale photograph and fails contrast.

88. **Sourced Numbers — A Documentation Article**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one narrow
          question and a working answer; a long code sample, multiple versions, and a missing
          prerequisite should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a task-completion walk
             with a first-time reader plus copy/paste of the example. Context guard: put
             the answer first, keep navigation persistent, and attach version and
             prerequisite notes.
   - Fails when: 99.9% appears with no denominator or source.

89. **Recorded Design Decisions — A Documentation Article**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          narrow question and a working answer; a long code sample, multiple versions, and a
          missing prerequisite should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a task-completion walk with a first-time reader plus copy/paste of the
             example. Context guard: put the answer first, keep navigation persistent, and
             attach version and prerequisite notes.
   - Fails when: The mood board changes daily and no one remembers why.

90. **One Orchestrated Motion Moment — A Documentation Article**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one narrow question and a working answer; a long code sample, multiple versions, and
          a missing prerequisite should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a task-
             completion walk with a first-time reader plus copy/paste of the example.
             Context guard: put the answer first, keep navigation persistent, and attach
             version and prerequisite notes.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Pricing Table

For a pricing table, protect a defensible comparison and one decision. The stress case is translated
plan names, long feature labels, and a discounted annual price; the review evidence is a side-by-side
read at 320px plus a contrast and alignment check.

91. **One Focal Point Per Viewport — A Pricing Table**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect a defensible comparison and one decision; translated plan names, long
          feature labels, and a discounted annual price should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a side-by-side read
             at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

92. **A Named Spacing Scale — A Pricing Table**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect a defensible comparison and one decision; translated plan names, long
          feature labels, and a discounted annual price should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: Every section invents a new 13px or 27px gap.

93. **A Single Accent With One Job — A Pricing Table**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a side-by-side
             read at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

94. **Real Content Before Decoration — A Pricing Table**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a side-by-side read
             at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: The layout collapses as soon as a realistic title appears.

95. **A Signature That Survives The Swap Test — A Pricing Table**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a side-by-side read
             at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: Only the palette and copy distinguish it from a competitor.

96. **Explicit States For Every Component — A Pricing Table**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect a defensible comparison and one decision; translated plan names, long
          feature labels, and a discounted annual price should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a side-by-side read at 320px plus
             a contrast and alignment check. Context guard: align plan attributes in rows,
             mark the recommended plan without color alone, and keep totals visible.
   - Fails when: The happy path is polished and the error path is an afterthought.

97. **Contrast Checked In Every State — A Pricing Table**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: Only resting body text passes while the muted error text fails.

98. **Logical Dom Order — A Pricing Table**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a side-by-side read at 320px plus a
             contrast and alignment check. Context guard: align plan attributes in rows,
             mark the recommended plan without color alone, and keep totals visible.
   - Fails when: Visual reordering sends focus to an unrelated control.

99. **A Clear Ending To The Page — A Pricing Table**
   - Use: A clear ending gives the visitor a decision point. Here, protect a defensible comparison and
          one decision; translated plan names, long feature labels, and a discounted annual
          price should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: The page just keeps generating sections with no close.

100. **Structure Over Ornament — A Pricing Table**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect a defensible comparison and one decision; translated plan names, long
          feature labels, and a discounted annual price should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             side-by-side read at 320px plus a contrast and alignment check. Context guard:
             align plan attributes in rows, mark the recommended plan without color alone,
             and keep totals visible.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

101. **Wireframes Before Css — A Pricing Table**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a side-by-side
             read at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: The first layout idea is implemented without a counter-proposal.

102. **Content-Driven Breakpoints — A Pricing Table**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a side-
             by-side read at 320px plus a contrast and alignment check. Context guard:
             align plan attributes in rows, mark the recommended plan without color alone,
             and keep totals visible.
   - Fails when: Three media queries are copied from a framework with no observed failure.

103. **Designed Empty States — A Pricing Table**
   - Use: Zero data is the first real experience for many users. Here, protect a defensible comparison
          and one decision; translated plan names, long feature labels, and a discounted
          annual price should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a side-by-side
             read at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

104. **Errors That Explain Recovery — A Pricing Table**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a side-by-side
             read at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: Something went wrong replaces the user's work and offers no path.

105. **Reduced Motion As A Design — A Pricing Table**
   - Use: The non-animated version must still explain the state change. Here, protect a defensible
          comparison and one decision; translated plan names, long feature labels, and a
          discounted annual price should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a side-by-side read at 320px
             plus a contrast and alignment check. Context guard: align plan attributes in
             rows, mark the recommended plan without color alone, and keep totals visible.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

106. **Native Elements First — A Pricing Table**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect a defensible
          comparison and one decision; translated plan names, long feature labels, and a
          discounted annual price should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

107. **One Icon Drawing System — A Pricing Table**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a side-by-
             side read at 320px plus a contrast and alignment check. Context guard: align
             plan attributes in rows, mark the recommended plan without color alone, and
             keep totals visible.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

108. **Tabular Numerals For Data — A Pricing Table**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect a defensible
          comparison and one decision; translated plan names, long feature labels, and a
          discounted annual price should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a side-by-side read at 320px plus a
             contrast and alignment check. Context guard: align plan attributes in rows,
             mark the recommended plan without color alone, and keep totals visible.
   - Fails when: A live counter shifts the row on every update.

109. **Semantic Color Naming — A Pricing Table**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a side-by-side read at 320px
             plus a contrast and alignment check. Context guard: align plan attributes in
             rows, mark the recommended plan without color alone, and keep totals visible.
   - Fails when: Every project starts with the same purple gradient.

110. **Bounded Line Length — A Pricing Table**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect a defensible comparison
          and one decision; translated plan names, long feature labels, and a discounted
          annual price should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a side-by-side read at 320px
             plus a contrast and alignment check. Context guard: align plan attributes in
             rows, mark the recommended plan without color alone, and keep totals visible.
   - Fails when: A paragraph spans the full 1600px viewport.

111. **Reflow At 320 Pixels — A Pricing Table**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: The primary action moves offscreen or text is clipped.

112. **Visible Focus Everywhere — A Pricing Table**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect a defensible comparison
          and one decision; translated plan names, long feature labels, and a discounted
          annual price should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: outline:none removes the only visible focus cue.

113. **Aligned Attribute Rows — A Pricing Table**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect a defensible comparison
          and one decision; translated plan names, long feature labels, and a discounted
          annual price should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a side-by-side read at 320px
             plus a contrast and alignment check. Context guard: align plan attributes in
             rows, mark the recommended plan without color alone, and keep totals visible.
   - Fails when: Three cards repeat the same prose and hide the differences.

114. **Persistent Visible Labels — A Pricing Table**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a side-by-side read at 320px plus a
             contrast and alignment check. Context guard: align plan attributes in rows,
             mark the recommended plan without color alone, and keep totals visible.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

115. **State Change, Not Just A Toast — A Pricing Table**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect a defensible
          comparison and one decision; translated plan names, long feature labels, and a
          discounted annual price should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a side-by-side
             read at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: A toast disappears and the user cannot tell what changed.

116. **Real Loading Shapes — A Pricing Table**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a side-by-side read
             at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

117. **Controlled Contrast Over Imagery — A Pricing Table**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a side-by-side read at 320px plus a
             contrast and alignment check. Context guard: align plan attributes in rows,
             mark the recommended plan without color alone, and keep totals visible.
   - Fails when: White text lands on a pale photograph and fails contrast.

118. **Sourced Numbers — A Pricing Table**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect a defensible
          comparison and one decision; translated plan names, long feature labels, and a
          discounted annual price should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a side-by-side read at
             320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: 99.9% appears with no denominator or source.

119. **Recorded Design Decisions — A Pricing Table**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a side-by-side read at 320px plus a contrast and alignment check. Context
             guard: align plan attributes in rows, mark the recommended plan without color
             alone, and keep totals visible.
   - Fails when: The mood board changes daily and no one remembers why.

120. **One Orchestrated Motion Moment — A Pricing Table**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect a
          defensible comparison and one decision; translated plan names, long feature labels,
          and a discounted annual price should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a side-by-side
             read at 320px plus a contrast and alignment check. Context guard: align plan
             attributes in rows, mark the recommended plan without color alone, and keep
             totals visible.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## An Onboarding Flow

For an onboarding flow, protect one meaningful first success. The stress case is an interrupted session,
invalid import, and a skipped permission; the review evidence is a fresh-account walkthrough plus a
resume-from-error test.

121. **One Focal Point Per Viewport — An Onboarding Flow**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one meaningful first success; an interrupted session, invalid import, and a
          skipped permission should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

122. **A Named Spacing Scale — An Onboarding Flow**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one meaningful first success; an interrupted session, invalid import, and a
          skipped permission should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: Every section invents a new 13px or 27px gap.

123. **A Single Accent With One Job — An Onboarding Flow**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

124. **Real Content Before Decoration — An Onboarding Flow**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: The layout collapses as soon as a realistic title appears.

125. **A Signature That Survives The Swap Test — An Onboarding Flow**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: Only the palette and copy distinguish it from a competitor.

126. **Explicit States For Every Component — An Onboarding Flow**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one meaningful first success; an interrupted session, invalid import, and a
          skipped permission should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a fresh-account walkthrough plus a
             resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: The happy path is polished and the error path is an afterthought.

127. **Contrast Checked In Every State — An Onboarding Flow**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: Only resting body text passes while the muted error text fails.

128. **Logical Dom Order — An Onboarding Flow**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a fresh-account walkthrough plus a
             resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: Visual reordering sends focus to an unrelated control.

129. **A Clear Ending To The Page — An Onboarding Flow**
   - Use: A clear ending gives the visitor a decision point. Here, protect one meaningful first success;
          an interrupted session, invalid import, and a skipped permission should not change
          the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: The page just keeps generating sections with no close.

130. **Structure Over Ornament — An Onboarding Flow**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one meaningful first success; an interrupted session, invalid import, and a
          skipped permission should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             fresh-account walkthrough plus a resume-from-error test. Context guard: show
             progress, preserve input, and offer a real skip or sample path.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

131. **Wireframes Before Css — An Onboarding Flow**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a fresh-
             account walkthrough plus a resume-from-error test. Context guard: show
             progress, preserve input, and offer a real skip or sample path.
   - Fails when: The first layout idea is implemented without a counter-proposal.

132. **Content-Driven Breakpoints — An Onboarding Flow**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             fresh-account walkthrough plus a resume-from-error test. Context guard: show
             progress, preserve input, and offer a real skip or sample path.
   - Fails when: Three media queries are copied from a framework with no observed failure.

133. **Designed Empty States — An Onboarding Flow**
   - Use: Zero data is the first real experience for many users. Here, protect one meaningful first
          success; an interrupted session, invalid import, and a skipped permission should not
          change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

134. **Errors That Explain Recovery — An Onboarding Flow**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: Something went wrong replaces the user's work and offers no path.

135. **Reduced Motion As A Design — An Onboarding Flow**
   - Use: The non-animated version must still explain the state change. Here, protect one meaningful
          first success; an interrupted session, invalid import, and a skipped permission
          should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a fresh-account walkthrough
             plus a resume-from-error test. Context guard: show progress, preserve input,
             and offer a real skip or sample path.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

136. **Native Elements First — An Onboarding Flow**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

137. **One Icon Drawing System — An Onboarding Flow**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a fresh-
             account walkthrough plus a resume-from-error test. Context guard: show
             progress, preserve input, and offer a real skip or sample path.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

138. **Tabular Numerals For Data — An Onboarding Flow**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one meaningful
          first success; an interrupted session, invalid import, and a skipped permission
          should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a fresh-account walkthrough plus a
             resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: A live counter shifts the row on every update.

139. **Semantic Color Naming — An Onboarding Flow**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a fresh-account walkthrough
             plus a resume-from-error test. Context guard: show progress, preserve input,
             and offer a real skip or sample path.
   - Fails when: Every project starts with the same purple gradient.

140. **Bounded Line Length — An Onboarding Flow**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one meaningful first
          success; an interrupted session, invalid import, and a skipped permission should not
          change the decision.
   - Verify: Measure the body column at the widest supported width. Use a fresh-account walkthrough plus
             a resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: A paragraph spans the full 1600px viewport.

141. **Reflow At 320 Pixels — An Onboarding Flow**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: The primary action moves offscreen or text is clipped.

142. **Visible Focus Everywhere — An Onboarding Flow**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one meaningful first
          success; an interrupted session, invalid import, and a skipped permission should not
          change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: outline:none removes the only visible focus cue.

143. **Aligned Attribute Rows — An Onboarding Flow**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one meaningful first
          success; an interrupted session, invalid import, and a skipped permission should not
          change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a fresh-account walkthrough plus
             a resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: Three cards repeat the same prose and hide the differences.

144. **Persistent Visible Labels — An Onboarding Flow**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a fresh-account walkthrough plus a
             resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

145. **State Change, Not Just A Toast — An Onboarding Flow**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: A toast disappears and the user cannot tell what changed.

146. **Real Loading Shapes — An Onboarding Flow**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

147. **Controlled Contrast Over Imagery — An Onboarding Flow**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a fresh-account walkthrough plus a
             resume-from-error test. Context guard: show progress, preserve input, and
             offer a real skip or sample path.
   - Fails when: White text lands on a pale photograph and fails contrast.

148. **Sourced Numbers — An Onboarding Flow**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one meaningful
          first success; an interrupted session, invalid import, and a skipped permission
          should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: 99.9% appears with no denominator or source.

149. **Recorded Design Decisions — An Onboarding Flow**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a fresh-account walkthrough plus a resume-from-error test. Context guard:
             show progress, preserve input, and offer a real skip or sample path.
   - Fails when: The mood board changes daily and no one remembers why.

150. **One Orchestrated Motion Moment — An Onboarding Flow**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one meaningful first success; an interrupted session, invalid import, and a skipped
          permission should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a fresh-account
             walkthrough plus a resume-from-error test. Context guard: show progress,
             preserve input, and offer a real skip or sample path.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Settings Screen

For a settings screen, protect a safe change and its consequence. The stress case is unsaved changes, a
destructive toggle, and a long permission label; the review evidence is a save/cancel keyboard walk plus
a screen-reader spot-check.

151. **One Focal Point Per Viewport — A Settings Screen**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect a safe change and its consequence; unsaved changes, a destructive toggle,
          and a long permission label should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

152. **A Named Spacing Scale — A Settings Screen**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect a safe change and its consequence; unsaved changes, a destructive toggle,
          and a long permission label should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: Every section invents a new 13px or 27px gap.

153. **A Single Accent With One Job — A Settings Screen**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

154. **Real Content Before Decoration — A Settings Screen**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: The layout collapses as soon as a realistic title appears.

155. **A Signature That Survives The Swap Test — A Settings Screen**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: Only the palette and copy distinguish it from a competitor.

156. **Explicit States For Every Component — A Settings Screen**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect a safe change and its consequence; unsaved changes, a destructive toggle,
          and a long permission label should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a save/cancel keyboard walk plus a
             screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: The happy path is polished and the error path is an afterthought.

157. **Contrast Checked In Every State — A Settings Screen**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect a
          safe change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: Only resting body text passes while the muted error text fails.

158. **Logical Dom Order — A Settings Screen**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a save/cancel keyboard walk plus a
             screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: Visual reordering sends focus to an unrelated control.

159. **A Clear Ending To The Page — A Settings Screen**
   - Use: A clear ending gives the visitor a decision point. Here, protect a safe change and its
          consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: The page just keeps generating sections with no close.

160. **Structure Over Ornament — A Settings Screen**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect a safe change and its consequence; unsaved changes, a destructive toggle,
          and a long permission label should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             save/cancel keyboard walk plus a screen-reader spot-check. Context guard:
             group by task, name the consequence in copy, and make unsaved state visible.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

161. **Wireframes Before Css — A Settings Screen**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect a
          safe change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: The first layout idea is implemented without a counter-proposal.

162. **Content-Driven Breakpoints — A Settings Screen**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             save/cancel keyboard walk plus a screen-reader spot-check. Context guard:
             group by task, name the consequence in copy, and make unsaved state visible.
   - Fails when: Three media queries are copied from a framework with no observed failure.

163. **Designed Empty States — A Settings Screen**
   - Use: Zero data is the first real experience for many users. Here, protect a safe change and its
          consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

164. **Errors That Explain Recovery — A Settings Screen**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: Something went wrong replaces the user's work and offers no path.

165. **Reduced Motion As A Design — A Settings Screen**
   - Use: The non-animated version must still explain the state change. Here, protect a safe change and
          its consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a save/cancel keyboard walk
             plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

166. **Native Elements First — A Settings Screen**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

167. **One Icon Drawing System — A Settings Screen**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a
             save/cancel keyboard walk plus a screen-reader spot-check. Context guard:
             group by task, name the consequence in copy, and make unsaved state visible.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

168. **Tabular Numerals For Data — A Settings Screen**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect a safe change and
          its consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a save/cancel keyboard walk plus a
             screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: A live counter shifts the row on every update.

169. **Semantic Color Naming — A Settings Screen**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a save/cancel keyboard walk
             plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: Every project starts with the same purple gradient.

170. **Bounded Line Length — A Settings Screen**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect a safe change and its
          consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a save/cancel keyboard walk plus
             a screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: A paragraph spans the full 1600px viewport.

171. **Reflow At 320 Pixels — A Settings Screen**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: The primary action moves offscreen or text is clipped.

172. **Visible Focus Everywhere — A Settings Screen**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect a safe change and its
          consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: outline:none removes the only visible focus cue.

173. **Aligned Attribute Rows — A Settings Screen**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect a safe change and its
          consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a save/cancel keyboard walk plus
             a screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: Three cards repeat the same prose and hide the differences.

174. **Persistent Visible Labels — A Settings Screen**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a save/cancel keyboard walk plus a
             screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

175. **State Change, Not Just A Toast — A Settings Screen**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect a safe change
          and its consequence; unsaved changes, a destructive toggle, and a long permission
          label should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: A toast disappears and the user cannot tell what changed.

176. **Real Loading Shapes — A Settings Screen**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect a safe
          change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

177. **Controlled Contrast Over Imagery — A Settings Screen**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect a
          safe change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a save/cancel keyboard walk plus a
             screen-reader spot-check. Context guard: group by task, name the consequence
             in copy, and make unsaved state visible.
   - Fails when: White text lands on a pale photograph and fails contrast.

178. **Sourced Numbers — A Settings Screen**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect a safe change and
          its consequence; unsaved changes, a destructive toggle, and a long permission label
          should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a save/cancel keyboard
             walk plus a screen-reader spot-check. Context guard: group by task, name the
             consequence in copy, and make unsaved state visible.
   - Fails when: 99.9% appears with no denominator or source.

179. **Recorded Design Decisions — A Settings Screen**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect a
          safe change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a save/cancel keyboard walk plus a screen-reader spot-check. Context
             guard: group by task, name the consequence in copy, and make unsaved state
             visible.
   - Fails when: The mood board changes daily and no one remembers why.

180. **One Orchestrated Motion Moment — A Settings Screen**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect a
          safe change and its consequence; unsaved changes, a destructive toggle, and a long
          permission label should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a save/cancel
             keyboard walk plus a screen-reader spot-check. Context guard: group by task,
             name the consequence in copy, and make unsaved state visible.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Checkout

For a checkout, protect the exact purchase and a recoverable payment. The stress case is a declined
card, a changed shipping estimate, and a long address; the review evidence is an end-to-end purchase
with failed payment and a 320px screenshot.

181. **One Focal Point Per Viewport — A Checkout**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the exact purchase and a recoverable payment; a declined card, a changed
          shipping estimate, and a long address should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

182. **A Named Spacing Scale — A Checkout**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the exact purchase and a recoverable payment; a declined card, a changed
          shipping estimate, and a long address should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: Every section invents a new 13px or 27px gap.

183. **A Single Accent With One Job — A Checkout**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

184. **Real Content Before Decoration — A Checkout**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: The layout collapses as soon as a realistic title appears.

185. **A Signature That Survives The Swap Test — A Checkout**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: Only the palette and copy distinguish it from a competitor.

186. **Explicit States For Every Component — A Checkout**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the exact purchase and a recoverable payment; a declined card, a changed
          shipping estimate, and a long address should not change the decision.
   - Verify: Render every state from the same API with real copy. Use an end-to-end purchase with failed
             payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: The happy path is polished and the error path is an afterthought.

187. **Contrast Checked In Every State — A Checkout**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: Only resting body text passes while the muted error text fails.

188. **Logical Dom Order — A Checkout**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use an end-to-end purchase with failed
             payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: Visual reordering sends focus to an unrelated control.

189. **A Clear Ending To The Page — A Checkout**
   - Use: A clear ending gives the visitor a decision point. Here, protect the exact purchase and a
          recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: The page just keeps generating sections with no close.

190. **Structure Over Ornament — A Checkout**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the exact purchase and a recoverable payment; a declined card, a changed
          shipping estimate, and a long address should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use an
             end-to-end purchase with failed payment and a 320px screenshot. Context guard:
             keep the order summary persistent, explain each error inline, and preserve
             entered data.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

191. **Wireframes Before Css — A Checkout**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: The first layout idea is implemented without a counter-proposal.

192. **Content-Driven Breakpoints — A Checkout**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use an end-
             to-end purchase with failed payment and a 320px screenshot. Context guard:
             keep the order summary persistent, explain each error inline, and preserve
             entered data.
   - Fails when: Three media queries are copied from a framework with no observed failure.

193. **Designed Empty States — A Checkout**
   - Use: Zero data is the first real experience for many users. Here, protect the exact purchase and a
          recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

194. **Errors That Explain Recovery — A Checkout**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: Something went wrong replaces the user's work and offers no path.

195. **Reduced Motion As A Design — A Checkout**
   - Use: The non-animated version must still explain the state change. Here, protect the exact purchase
          and a recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use an end-to-end purchase with
             failed payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

196. **Native Elements First — A Checkout**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

197. **One Icon Drawing System — A Checkout**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use an end-to-
             end purchase with failed payment and a 320px screenshot. Context guard: keep
             the order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

198. **Tabular Numerals For Data — A Checkout**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use an end-to-end purchase with failed
             payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: A live counter shifts the row on every update.

199. **Semantic Color Naming — A Checkout**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use an end-to-end purchase with
             failed payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: Every project starts with the same purple gradient.

200. **Bounded Line Length — A Checkout**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the exact purchase and a
          recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use an end-to-end purchase with
             failed payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: A paragraph spans the full 1600px viewport.

201. **Reflow At 320 Pixels — A Checkout**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: The primary action moves offscreen or text is clipped.

202. **Visible Focus Everywhere — A Checkout**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the exact purchase and a
          recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: outline:none removes the only visible focus cue.

203. **Aligned Attribute Rows — A Checkout**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the exact purchase and a
          recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use an end-to-end purchase with
             failed payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: Three cards repeat the same prose and hide the differences.

204. **Persistent Visible Labels — A Checkout**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use an end-to-end purchase with failed
             payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

205. **State Change, Not Just A Toast — A Checkout**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the exact
          purchase and a recoverable payment; a declined card, a changed shipping estimate,
          and a long address should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: A toast disappears and the user cannot tell what changed.

206. **Real Loading Shapes — A Checkout**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

207. **Controlled Contrast Over Imagery — A Checkout**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use an end-to-end purchase with failed
             payment and a 320px screenshot. Context guard: keep the order summary
             persistent, explain each error inline, and preserve entered data.
   - Fails when: White text lands on a pale photograph and fails contrast.

208. **Sourced Numbers — A Checkout**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the exact purchase
          and a recoverable payment; a declined card, a changed shipping estimate, and a long
          address should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use an end-to-end purchase
             with failed payment and a 320px screenshot. Context guard: keep the order
             summary persistent, explain each error inline, and preserve entered data.
   - Fails when: 99.9% appears with no denominator or source.

209. **Recorded Design Decisions — A Checkout**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use an end-to-end purchase with failed payment and a 320px screenshot. Context
             guard: keep the order summary persistent, explain each error inline, and
             preserve entered data.
   - Fails when: The mood board changes daily and no one remembers why.

210. **One Orchestrated Motion Moment — A Checkout**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the exact purchase and a recoverable payment; a declined card, a changed shipping
          estimate, and a long address should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use an end-to-end
             purchase with failed payment and a 320px screenshot. Context guard: keep the
             order summary persistent, explain each error inline, and preserve entered
             data.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Search Results View

For a search results view, protect the best next result and why it matched. The stress case is zero
results, 10,000 results, and a 120-character title; the review evidence is a query log plus screenshots
for zero, one, and many results.

211. **One Focal Point Per Viewport — A Search Results View**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

212. **A Named Spacing Scale — A Search Results View**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Every section invents a new 13px or 27px gap.

213. **A Single Accent With One Job — A Search Results View**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

214. **Real Content Before Decoration — A Search Results View**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: The layout collapses as soon as a realistic title appears.

215. **A Signature That Survives The Swap Test — A Search Results View**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Only the palette and copy distinguish it from a competitor.

216. **Explicit States For Every Component — A Search Results View**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a query log plus screenshots for
             zero, one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: The happy path is polished and the error path is an afterthought.

217. **Contrast Checked In Every State — A Search Results View**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Only resting body text passes while the muted error text fails.

218. **Logical Dom Order — A Search Results View**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a query log plus screenshots for
             zero, one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: Visual reordering sends focus to an unrelated control.

219. **A Clear Ending To The Page — A Search Results View**
   - Use: A clear ending gives the visitor a decision point. Here, protect the best next result and why
          it matched; zero results, 10,000 results, and a 120-character title should not
          change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: The page just keeps generating sections with no close.

220. **Structure Over Ornament — A Search Results View**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             query log plus screenshots for zero, one, and many results. Context guard:
             show the query, facets, and match reason; cap metadata and keep result actions
             stable.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

221. **Wireframes Before Css — A Search Results View**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a query log
             plus screenshots for zero, one, and many results. Context guard: show the
             query, facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: The first layout idea is implemented without a counter-proposal.

222. **Content-Driven Breakpoints — A Search Results View**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a query
             log plus screenshots for zero, one, and many results. Context guard: show the
             query, facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Three media queries are copied from a framework with no observed failure.

223. **Designed Empty States — A Search Results View**
   - Use: Zero data is the first real experience for many users. Here, protect the best next result and
          why it matched; zero results, 10,000 results, and a 120-character title should not
          change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a query log
             plus screenshots for zero, one, and many results. Context guard: show the
             query, facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

224. **Errors That Explain Recovery — A Search Results View**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Something went wrong replaces the user's work and offers no path.

225. **Reduced Motion As A Design — A Search Results View**
   - Use: The non-animated version must still explain the state change. Here, protect the best next
          result and why it matched; zero results, 10,000 results, and a 120-character title
          should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a query log plus screenshots
             for zero, one, and many results. Context guard: show the query, facets, and
             match reason; cap metadata and keep result actions stable.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

226. **Native Elements First — A Search Results View**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

227. **One Icon Drawing System — A Search Results View**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a query log
             plus screenshots for zero, one, and many results. Context guard: show the
             query, facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

228. **Tabular Numerals For Data — A Search Results View**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the best next
          result and why it matched; zero results, 10,000 results, and a 120-character title
          should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a query log plus screenshots for
             zero, one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: A live counter shifts the row on every update.

229. **Semantic Color Naming — A Search Results View**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a query log plus screenshots
             for zero, one, and many results. Context guard: show the query, facets, and
             match reason; cap metadata and keep result actions stable.
   - Fails when: Every project starts with the same purple gradient.

230. **Bounded Line Length — A Search Results View**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the best next result and
          why it matched; zero results, 10,000 results, and a 120-character title should not
          change the decision.
   - Verify: Measure the body column at the widest supported width. Use a query log plus screenshots for
             zero, one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: A paragraph spans the full 1600px viewport.

231. **Reflow At 320 Pixels — A Search Results View**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: The primary action moves offscreen or text is clipped.

232. **Visible Focus Everywhere — A Search Results View**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the best next result and
          why it matched; zero results, 10,000 results, and a 120-character title should not
          change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: outline:none removes the only visible focus cue.

233. **Aligned Attribute Rows — A Search Results View**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the best next result and
          why it matched; zero results, 10,000 results, and a 120-character title should not
          change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a query log plus screenshots for
             zero, one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: Three cards repeat the same prose and hide the differences.

234. **Persistent Visible Labels — A Search Results View**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the best
          next result and why it matched; zero results, 10,000 results, and a 120-character
          title should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a query log plus screenshots for zero,
             one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

235. **State Change, Not Just A Toast — A Search Results View**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the best next
          result and why it matched; zero results, 10,000 results, and a 120-character title
          should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: A toast disappears and the user cannot tell what changed.

236. **Real Loading Shapes — A Search Results View**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

237. **Controlled Contrast Over Imagery — A Search Results View**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a query log plus screenshots for zero,
             one, and many results. Context guard: show the query, facets, and match
             reason; cap metadata and keep result actions stable.
   - Fails when: White text lands on a pale photograph and fails contrast.

238. **Sourced Numbers — A Search Results View**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the best next
          result and why it matched; zero results, 10,000 results, and a 120-character title
          should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a query log plus
             screenshots for zero, one, and many results. Context guard: show the query,
             facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: 99.9% appears with no denominator or source.

239. **Recorded Design Decisions — A Search Results View**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a query log plus screenshots for zero, one, and many results. Context
             guard: show the query, facets, and match reason; cap metadata and keep result
             actions stable.
   - Fails when: The mood board changes daily and no one remembers why.

240. **One Orchestrated Motion Moment — A Search Results View**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the best next result and why it matched; zero results, 10,000 results, and a
          120-character title should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a query log
             plus screenshots for zero, one, and many results. Context guard: show the
             query, facets, and match reason; cap metadata and keep result actions stable.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Mobile Drawer

For a mobile drawer, protect one temporary task and a clear exit. The stress case is a tall keyboard, a
long menu, and a background scroll; the review evidence is a 320px touch walk with Escape, focus return,
and reduced motion enabled.

241. **One Focal Point Per Viewport — A Mobile Drawer**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one temporary task and a clear exit; a tall keyboard, a long menu, and a
          background scroll should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a 320px touch walk
             with Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

242. **A Named Spacing Scale — A Mobile Drawer**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one temporary task and a clear exit; a tall keyboard, a long menu, and a
          background scroll should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: Every section invents a new 13px or 27px gap.

243. **A Single Accent With One Job — A Mobile Drawer**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a 320px touch
             walk with Escape, focus return, and reduced motion enabled. Context guard:
             keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

244. **Real Content Before Decoration — A Mobile Drawer**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a 320px touch walk
             with Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: The layout collapses as soon as a realistic title appears.

245. **A Signature That Survives The Swap Test — A Mobile Drawer**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a 320px touch walk
             with Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: Only the palette and copy distinguish it from a competitor.

246. **Explicit States For Every Component — A Mobile Drawer**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one temporary task and a clear exit; a tall keyboard, a long menu, and a
          background scroll should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a 320px touch walk with Escape,
             focus return, and reduced motion enabled. Context guard: keep the drawer
             short, lock background scroll, and return focus to the trigger.
   - Fails when: The happy path is polished and the error path is an afterthought.

247. **Contrast Checked In Every State — A Mobile Drawer**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: Only resting body text passes while the muted error text fails.

248. **Logical Dom Order — A Mobile Drawer**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a 320px touch walk with Escape,
             focus return, and reduced motion enabled. Context guard: keep the drawer
             short, lock background scroll, and return focus to the trigger.
   - Fails when: Visual reordering sends focus to an unrelated control.

249. **A Clear Ending To The Page — A Mobile Drawer**
   - Use: A clear ending gives the visitor a decision point. Here, protect one temporary task and a
          clear exit; a tall keyboard, a long menu, and a background scroll should not change
          the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: The page just keeps generating sections with no close.

250. **Structure Over Ornament — A Mobile Drawer**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one temporary task and a clear exit; a tall keyboard, a long menu, and a
          background scroll should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             320px touch walk with Escape, focus return, and reduced motion enabled.
             Context guard: keep the drawer short, lock background scroll, and return focus
             to the trigger.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

251. **Wireframes Before Css — A Mobile Drawer**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a 320px touch
             walk with Escape, focus return, and reduced motion enabled. Context guard:
             keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: The first layout idea is implemented without a counter-proposal.

252. **Content-Driven Breakpoints — A Mobile Drawer**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a 320px
             touch walk with Escape, focus return, and reduced motion enabled. Context
             guard: keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: Three media queries are copied from a framework with no observed failure.

253. **Designed Empty States — A Mobile Drawer**
   - Use: Zero data is the first real experience for many users. Here, protect one temporary task and a
          clear exit; a tall keyboard, a long menu, and a background scroll should not change
          the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a 320px touch
             walk with Escape, focus return, and reduced motion enabled. Context guard:
             keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

254. **Errors That Explain Recovery — A Mobile Drawer**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a 320px touch
             walk with Escape, focus return, and reduced motion enabled. Context guard:
             keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: Something went wrong replaces the user's work and offers no path.

255. **Reduced Motion As A Design — A Mobile Drawer**
   - Use: The non-animated version must still explain the state change. Here, protect one temporary task
          and a clear exit; a tall keyboard, a long menu, and a background scroll should not
          change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

256. **Native Elements First — A Mobile Drawer**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

257. **One Icon Drawing System — A Mobile Drawer**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a 320px
             touch walk with Escape, focus return, and reduced motion enabled. Context
             guard: keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

258. **Tabular Numerals For Data — A Mobile Drawer**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one temporary
          task and a clear exit; a tall keyboard, a long menu, and a background scroll should
          not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a 320px touch walk with Escape,
             focus return, and reduced motion enabled. Context guard: keep the drawer
             short, lock background scroll, and return focus to the trigger.
   - Fails when: A live counter shifts the row on every update.

259. **Semantic Color Naming — A Mobile Drawer**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a 320px touch walk with Escape,
             focus return, and reduced motion enabled. Context guard: keep the drawer
             short, lock background scroll, and return focus to the trigger.
   - Fails when: Every project starts with the same purple gradient.

260. **Bounded Line Length — A Mobile Drawer**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one temporary task and a
          clear exit; a tall keyboard, a long menu, and a background scroll should not change
          the decision.
   - Verify: Measure the body column at the widest supported width. Use a 320px touch walk with Escape,
             focus return, and reduced motion enabled. Context guard: keep the drawer
             short, lock background scroll, and return focus to the trigger.
   - Fails when: A paragraph spans the full 1600px viewport.

261. **Reflow At 320 Pixels — A Mobile Drawer**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a 320px touch walk
             with Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: The primary action moves offscreen or text is clipped.

262. **Visible Focus Everywhere — A Mobile Drawer**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one temporary task and a
          clear exit; a tall keyboard, a long menu, and a background scroll should not change
          the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: outline:none removes the only visible focus cue.

263. **Aligned Attribute Rows — A Mobile Drawer**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one temporary task and a
          clear exit; a tall keyboard, a long menu, and a background scroll should not change
          the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a 320px touch walk with Escape,
             focus return, and reduced motion enabled. Context guard: keep the drawer
             short, lock background scroll, and return focus to the trigger.
   - Fails when: Three cards repeat the same prose and hide the differences.

264. **Persistent Visible Labels — A Mobile Drawer**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a 320px touch walk with Escape, focus
             return, and reduced motion enabled. Context guard: keep the drawer short, lock
             background scroll, and return focus to the trigger.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

265. **State Change, Not Just A Toast — A Mobile Drawer**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one temporary
          task and a clear exit; a tall keyboard, a long menu, and a background scroll should
          not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a 320px touch
             walk with Escape, focus return, and reduced motion enabled. Context guard:
             keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: A toast disappears and the user cannot tell what changed.

266. **Real Loading Shapes — A Mobile Drawer**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a 320px touch walk
             with Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

267. **Controlled Contrast Over Imagery — A Mobile Drawer**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a 320px touch walk with Escape, focus
             return, and reduced motion enabled. Context guard: keep the drawer short, lock
             background scroll, and return focus to the trigger.
   - Fails when: White text lands on a pale photograph and fails contrast.

268. **Sourced Numbers — A Mobile Drawer**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one temporary task
          and a clear exit; a tall keyboard, a long menu, and a background scroll should not
          change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a 320px touch walk with
             Escape, focus return, and reduced motion enabled. Context guard: keep the
             drawer short, lock background scroll, and return focus to the trigger.
   - Fails when: 99.9% appears with no denominator or source.

269. **Recorded Design Decisions — A Mobile Drawer**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a 320px touch walk with Escape, focus return, and reduced motion enabled.
             Context guard: keep the drawer short, lock background scroll, and return focus
             to the trigger.
   - Fails when: The mood board changes daily and no one remembers why.

270. **One Orchestrated Motion Moment — A Mobile Drawer**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one temporary task and a clear exit; a tall keyboard, a long menu, and a background
          scroll should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a 320px touch
             walk with Escape, focus return, and reduced motion enabled. Context guard:
             keep the drawer short, lock background scroll, and return focus to the
             trigger.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## An Empty Workspace

For an empty workspace, protect the first useful object and the reason to create it. The stress case is
no projects, no teammates, and an invitation pending; the review evidence is a first-run screenshot plus
a keyboard path to the first object.

271. **One Focal Point Per Viewport — An Empty Workspace**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the first useful object and the reason to create it; no projects, no
          teammates, and an invitation pending should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

272. **A Named Spacing Scale — An Empty Workspace**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the first useful object and the reason to create it; no projects, no
          teammates, and an invitation pending should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: Every section invents a new 13px or 27px gap.

273. **A Single Accent With One Job — An Empty Workspace**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

274. **Real Content Before Decoration — An Empty Workspace**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: The layout collapses as soon as a realistic title appears.

275. **A Signature That Survives The Swap Test — An Empty Workspace**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: Only the palette and copy distinguish it from a competitor.

276. **Explicit States For Every Component — An Empty Workspace**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the first useful object and the reason to create it; no projects, no
          teammates, and an invitation pending should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: The happy path is polished and the error path is an afterthought.

277. **Contrast Checked In Every State — An Empty Workspace**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the first useful object and the reason to create it; no projects, no teammates, and
          an invitation pending should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: Only resting body text passes while the muted error text fails.

278. **Logical Dom Order — An Empty Workspace**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: Visual reordering sends focus to an unrelated control.

279. **A Clear Ending To The Page — An Empty Workspace**
   - Use: A clear ending gives the visitor a decision point. Here, protect the first useful object and
          the reason to create it; no projects, no teammates, and an invitation pending should
          not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: The page just keeps generating sections with no close.

280. **Structure Over Ornament — An Empty Workspace**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the first useful object and the reason to create it; no projects, no
          teammates, and an invitation pending should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             first-run screenshot plus a keyboard path to the first object. Context guard:
             replace decorative illustration with one primary action and a concrete
             example.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

281. **Wireframes Before Css — An Empty Workspace**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: The first layout idea is implemented without a counter-proposal.

282. **Content-Driven Breakpoints — An Empty Workspace**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             first-run screenshot plus a keyboard path to the first object. Context guard:
             replace decorative illustration with one primary action and a concrete
             example.
   - Fails when: Three media queries are copied from a framework with no observed failure.

283. **Designed Empty States — An Empty Workspace**
   - Use: Zero data is the first real experience for many users. Here, protect the first useful object
          and the reason to create it; no projects, no teammates, and an invitation pending
          should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

284. **Errors That Explain Recovery — An Empty Workspace**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the first
          useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: Something went wrong replaces the user's work and offers no path.

285. **Reduced Motion As A Design — An Empty Workspace**
   - Use: The non-animated version must still explain the state change. Here, protect the first useful
          object and the reason to create it; no projects, no teammates, and an invitation
          pending should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

286. **Native Elements First — An Empty Workspace**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the first
          useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

287. **One Icon Drawing System — An Empty Workspace**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the first
          useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

288. **Tabular Numerals For Data — An Empty Workspace**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the first useful
          object and the reason to create it; no projects, no teammates, and an invitation
          pending should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: A live counter shifts the row on every update.

289. **Semantic Color Naming — An Empty Workspace**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the first
          useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: Every project starts with the same purple gradient.

290. **Bounded Line Length — An Empty Workspace**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the first useful object
          and the reason to create it; no projects, no teammates, and an invitation pending
          should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: A paragraph spans the full 1600px viewport.

291. **Reflow At 320 Pixels — An Empty Workspace**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: The primary action moves offscreen or text is clipped.

292. **Visible Focus Everywhere — An Empty Workspace**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the first useful object
          and the reason to create it; no projects, no teammates, and an invitation pending
          should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: outline:none removes the only visible focus cue.

293. **Aligned Attribute Rows — An Empty Workspace**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the first useful object
          and the reason to create it; no projects, no teammates, and an invitation pending
          should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a first-run screenshot plus a
             keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: Three cards repeat the same prose and hide the differences.

294. **Persistent Visible Labels — An Empty Workspace**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the first
          useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a first-run screenshot plus a keyboard
             path to the first object. Context guard: replace decorative illustration with
             one primary action and a concrete example.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

295. **State Change, Not Just A Toast — An Empty Workspace**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the first
          useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: A toast disappears and the user cannot tell what changed.

296. **Real Loading Shapes — An Empty Workspace**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

297. **Controlled Contrast Over Imagery — An Empty Workspace**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a first-run screenshot plus a keyboard
             path to the first object. Context guard: replace decorative illustration with
             one primary action and a concrete example.
   - Fails when: White text lands on a pale photograph and fails contrast.

298. **Sourced Numbers — An Empty Workspace**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the first useful
          object and the reason to create it; no projects, no teammates, and an invitation
          pending should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a first-run screenshot
             plus a keyboard path to the first object. Context guard: replace decorative
             illustration with one primary action and a concrete example.
   - Fails when: 99.9% appears with no denominator or source.

299. **Recorded Design Decisions — An Empty Workspace**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          first useful object and the reason to create it; no projects, no teammates, and an
          invitation pending should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a first-run screenshot plus a keyboard path to the first object. Context
             guard: replace decorative illustration with one primary action and a concrete
             example.
   - Fails when: The mood board changes daily and no one remembers why.

300. **One Orchestrated Motion Moment — An Empty Workspace**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the first useful object and the reason to create it; no projects, no teammates, and
          an invitation pending should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a first-run
             screenshot plus a keyboard path to the first object. Context guard: replace
             decorative illustration with one primary action and a concrete example.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## An Error Recovery Screen

For an error recovery screen, protect what failed, what survived, and the next action. The stress case
is offline retry, a 500 response, and a partially saved form; the review evidence is a forced-error test
plus a screen-reader announcement check.

301. **One Focal Point Per Viewport — An Error Recovery Screen**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect what failed, what survived, and the next action; offline retry, a 500
          response, and a partially saved form should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

302. **A Named Spacing Scale — An Error Recovery Screen**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect what failed, what survived, and the next action; offline retry, a 500
          response, and a partially saved form should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a forced-error test plus
             a screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: Every section invents a new 13px or 27px gap.

303. **A Single Accent With One Job — An Error Recovery Screen**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a forced-error
             test plus a screen-reader announcement check. Context guard: name the failure
             in user language, preserve input, and give one retry or alternate path.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

304. **Real Content Before Decoration — An Error Recovery Screen**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: The layout collapses as soon as a realistic title appears.

305. **A Signature That Survives The Swap Test — An Error Recovery Screen**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: Only the palette and copy distinguish it from a competitor.

306. **Explicit States For Every Component — An Error Recovery Screen**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect what failed, what survived, and the next action; offline retry, a 500
          response, and a partially saved form should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a forced-error test plus a screen-
             reader announcement check. Context guard: name the failure in user language,
             preserve input, and give one retry or alternate path.
   - Fails when: The happy path is polished and the error path is an afterthought.

307. **Contrast Checked In Every State — An Error Recovery Screen**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          what failed, what survived, and the next action; offline retry, a 500 response, and
          a partially saved form should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: Only resting body text passes while the muted error text fails.

308. **Logical Dom Order — An Error Recovery Screen**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a forced-error test plus a screen-
             reader announcement check. Context guard: name the failure in user language,
             preserve input, and give one retry or alternate path.
   - Fails when: Visual reordering sends focus to an unrelated control.

309. **A Clear Ending To The Page — An Error Recovery Screen**
   - Use: A clear ending gives the visitor a decision point. Here, protect what failed, what survived,
          and the next action; offline retry, a 500 response, and a partially saved form
          should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a forced-error test plus
             a screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: The page just keeps generating sections with no close.

310. **Structure Over Ornament — An Error Recovery Screen**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect what failed, what survived, and the next action; offline retry, a 500
          response, and a partially saved form should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             forced-error test plus a screen-reader announcement check. Context guard: name
             the failure in user language, preserve input, and give one retry or alternate
             path.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

311. **Wireframes Before Css — An Error Recovery Screen**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a forced-error
             test plus a screen-reader announcement check. Context guard: name the failure
             in user language, preserve input, and give one retry or alternate path.
   - Fails when: The first layout idea is implemented without a counter-proposal.

312. **Content-Driven Breakpoints — An Error Recovery Screen**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             forced-error test plus a screen-reader announcement check. Context guard: name
             the failure in user language, preserve input, and give one retry or alternate
             path.
   - Fails when: Three media queries are copied from a framework with no observed failure.

313. **Designed Empty States — An Error Recovery Screen**
   - Use: Zero data is the first real experience for many users. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a forced-error
             test plus a screen-reader announcement check. Context guard: name the failure
             in user language, preserve input, and give one retry or alternate path.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

314. **Errors That Explain Recovery — An Error Recovery Screen**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a forced-error
             test plus a screen-reader announcement check. Context guard: name the failure
             in user language, preserve input, and give one retry or alternate path.
   - Fails when: Something went wrong replaces the user's work and offers no path.

315. **Reduced Motion As A Design — An Error Recovery Screen**
   - Use: The non-animated version must still explain the state change. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a forced-error test plus a
             screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

316. **Native Elements First — An Error Recovery Screen**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect what failed,
          what survived, and the next action; offline retry, a 500 response, and a partially
          saved form should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

317. **One Icon Drawing System — An Error Recovery Screen**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a forced-
             error test plus a screen-reader announcement check. Context guard: name the
             failure in user language, preserve input, and give one retry or alternate
             path.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

318. **Tabular Numerals For Data — An Error Recovery Screen**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a forced-error test plus a screen-
             reader announcement check. Context guard: name the failure in user language,
             preserve input, and give one retry or alternate path.
   - Fails when: A live counter shifts the row on every update.

319. **Semantic Color Naming — An Error Recovery Screen**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a forced-error test plus a
             screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: Every project starts with the same purple gradient.

320. **Bounded Line Length — An Error Recovery Screen**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a forced-error test plus a
             screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: A paragraph spans the full 1600px viewport.

321. **Reflow At 320 Pixels — An Error Recovery Screen**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: The primary action moves offscreen or text is clipped.

322. **Visible Focus Everywhere — An Error Recovery Screen**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a forced-error test plus a
             screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: outline:none removes the only visible focus cue.

323. **Aligned Attribute Rows — An Error Recovery Screen**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a forced-error test plus a
             screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: Three cards repeat the same prose and hide the differences.

324. **Persistent Visible Labels — An Error Recovery Screen**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a forced-error test plus a screen-
             reader announcement check. Context guard: name the failure in user language,
             preserve input, and give one retry or alternate path.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

325. **State Change, Not Just A Toast — An Error Recovery Screen**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect what failed,
          what survived, and the next action; offline retry, a 500 response, and a partially
          saved form should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a forced-error
             test plus a screen-reader announcement check. Context guard: name the failure
             in user language, preserve input, and give one retry or alternate path.
   - Fails when: A toast disappears and the user cannot tell what changed.

326. **Real Loading Shapes — An Error Recovery Screen**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a forced-error test
             plus a screen-reader announcement check. Context guard: name the failure in
             user language, preserve input, and give one retry or alternate path.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

327. **Controlled Contrast Over Imagery — An Error Recovery Screen**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a forced-error test plus a screen-
             reader announcement check. Context guard: name the failure in user language,
             preserve input, and give one retry or alternate path.
   - Fails when: White text lands on a pale photograph and fails contrast.

328. **Sourced Numbers — An Error Recovery Screen**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect what failed, what
          survived, and the next action; offline retry, a 500 response, and a partially saved
          form should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a forced-error test plus
             a screen-reader announcement check. Context guard: name the failure in user
             language, preserve input, and give one retry or alternate path.
   - Fails when: 99.9% appears with no denominator or source.

329. **Recorded Design Decisions — An Error Recovery Screen**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect what
          failed, what survived, and the next action; offline retry, a 500 response, and a
          partially saved form should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a forced-error test plus a screen-reader announcement check. Context
             guard: name the failure in user language, preserve input, and give one retry
             or alternate path.
   - Fails when: The mood board changes daily and no one remembers why.

330. **One Orchestrated Motion Moment — An Error Recovery Screen**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          what failed, what survived, and the next action; offline retry, a 500 response, and
          a partially saved form should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a forced-error
             test plus a screen-reader announcement check. Context guard: name the failure
             in user language, preserve input, and give one retry or alternate path.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Data-Heavy Table

For a data-heavy table, protect the row that needs action and the column that explains it. The stress
case is 40 columns, a 64-character cell, and a mixed-status sort; the review evidence is a keyboard
sort/filter walk plus 200% zoom and a screen-reader table check.

331. **One Focal Point Per Viewport — A Data-Heavy Table**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the row that needs action and the column that explains it; 40 columns, a
          64-character cell, and a mixed-status sort should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

332. **A Named Spacing Scale — A Data-Heavy Table**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the row that needs action and the column that explains it; 40 columns, a
          64-character cell, and a mixed-status sort should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: Every section invents a new 13px or 27px gap.

333. **A Single Accent With One Job — A Data-Heavy Table**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

334. **Real Content Before Decoration — A Data-Heavy Table**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: The layout collapses as soon as a realistic title appears.

335. **A Signature That Survives The Swap Test — A Data-Heavy Table**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: Only the palette and copy distinguish it from a competitor.

336. **Explicit States For Every Component — A Data-Heavy Table**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the row that needs action and the column that explains it; 40 columns, a
          64-character cell, and a mixed-status sort should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a keyboard sort/filter walk plus
             200% zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: The happy path is polished and the error path is an afterthought.

337. **Contrast Checked In Every State — A Data-Heavy Table**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the row that needs action and the column that explains it; 40 columns, a
          64-character cell, and a mixed-status sort should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: Only resting body text passes while the muted error text fails.

338. **Logical Dom Order — A Data-Heavy Table**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          row that needs action and the column that explains it; 40 columns, a 64-character
          cell, and a mixed-status sort should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a keyboard sort/filter walk plus
             200% zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: Visual reordering sends focus to an unrelated control.

339. **A Clear Ending To The Page — A Data-Heavy Table**
   - Use: A clear ending gives the visitor a decision point. Here, protect the row that needs action and
          the column that explains it; 40 columns, a 64-character cell, and a mixed-status
          sort should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: The page just keeps generating sections with no close.

340. **Structure Over Ornament — A Data-Heavy Table**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the row that needs action and the column that explains it; 40 columns, a
          64-character cell, and a mixed-status sort should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             keyboard sort/filter walk plus 200% zoom and a screen-reader table check.
             Context guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

341. **Wireframes Before Css — A Data-Heavy Table**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          row that needs action and the column that explains it; 40 columns, a 64-character
          cell, and a mixed-status sort should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: The first layout idea is implemented without a counter-proposal.

342. **Content-Driven Breakpoints — A Data-Heavy Table**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             keyboard sort/filter walk plus 200% zoom and a screen-reader table check.
             Context guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: Three media queries are copied from a framework with no observed failure.

343. **Designed Empty States — A Data-Heavy Table**
   - Use: Zero data is the first real experience for many users. Here, protect the row that needs action
          and the column that explains it; 40 columns, a 64-character cell, and a mixed-status
          sort should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

344. **Errors That Explain Recovery — A Data-Heavy Table**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: Something went wrong replaces the user's work and offers no path.

345. **Reduced Motion As A Design — A Data-Heavy Table**
   - Use: The non-animated version must still explain the state change. Here, protect the row that needs
          action and the column that explains it; 40 columns, a 64-character cell, and a
          mixed-status sort should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a keyboard sort/filter walk
             plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

346. **Native Elements First — A Data-Heavy Table**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the row that
          needs action and the column that explains it; 40 columns, a 64-character cell, and a
          mixed-status sort should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

347. **One Icon Drawing System — A Data-Heavy Table**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

348. **Tabular Numerals For Data — A Data-Heavy Table**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the row that
          needs action and the column that explains it; 40 columns, a 64-character cell, and a
          mixed-status sort should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a keyboard sort/filter walk plus
             200% zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: A live counter shifts the row on every update.

349. **Semantic Color Naming — A Data-Heavy Table**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a keyboard sort/filter walk
             plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: Every project starts with the same purple gradient.

350. **Bounded Line Length — A Data-Heavy Table**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the row that needs action
          and the column that explains it; 40 columns, a 64-character cell, and a mixed-status
          sort should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a keyboard sort/filter walk plus
             200% zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: A paragraph spans the full 1600px viewport.

351. **Reflow At 320 Pixels — A Data-Heavy Table**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: The primary action moves offscreen or text is clipped.

352. **Visible Focus Everywhere — A Data-Heavy Table**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the row that needs action
          and the column that explains it; 40 columns, a 64-character cell, and a mixed-status
          sort should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: outline:none removes the only visible focus cue.

353. **Aligned Attribute Rows — A Data-Heavy Table**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the row that needs
          action and the column that explains it; 40 columns, a 64-character cell, and a
          mixed-status sort should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a keyboard sort/filter walk plus
             200% zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: Three cards repeat the same prose and hide the differences.

354. **Persistent Visible Labels — A Data-Heavy Table**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the row
          that needs action and the column that explains it; 40 columns, a 64-character cell,
          and a mixed-status sort should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a keyboard sort/filter walk plus 200%
             zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

355. **State Change, Not Just A Toast — A Data-Heavy Table**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the row that
          needs action and the column that explains it; 40 columns, a 64-character cell, and a
          mixed-status sort should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: A toast disappears and the user cannot tell what changed.

356. **Real Loading Shapes — A Data-Heavy Table**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          row that needs action and the column that explains it; 40 columns, a 64-character
          cell, and a mixed-status sort should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

357. **Controlled Contrast Over Imagery — A Data-Heavy Table**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          row that needs action and the column that explains it; 40 columns, a 64-character
          cell, and a mixed-status sort should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a keyboard sort/filter walk plus 200%
             zoom and a screen-reader table check. Context guard: pin the identifying
             column, use semantic headers, and collapse secondary columns deliberately.
   - Fails when: White text lands on a pale photograph and fails contrast.

358. **Sourced Numbers — A Data-Heavy Table**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the row that needs
          action and the column that explains it; 40 columns, a 64-character cell, and a
          mixed-status sort should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a keyboard sort/filter
             walk plus 200% zoom and a screen-reader table check. Context guard: pin the
             identifying column, use semantic headers, and collapse secondary columns
             deliberately.
   - Fails when: 99.9% appears with no denominator or source.

359. **Recorded Design Decisions — A Data-Heavy Table**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          row that needs action and the column that explains it; 40 columns, a 64-character
          cell, and a mixed-status sort should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a keyboard sort/filter walk plus 200% zoom and a screen-reader table
             check. Context guard: pin the identifying column, use semantic headers, and
             collapse secondary columns deliberately.
   - Fails when: The mood board changes daily and no one remembers why.

360. **One Orchestrated Motion Moment — A Data-Heavy Table**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the row that needs action and the column that explains it; 40 columns, a
          64-character cell, and a mixed-status sort should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a keyboard
             sort/filter walk plus 200% zoom and a screen-reader table check. Context
             guard: pin the identifying column, use semantic headers, and collapse
             secondary columns deliberately.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Portfolio Case Study

For a portfolio case study, protect one artifact and the studio's specific decision. The stress case is
a huge image, a long caption, and slow media; the review evidence is a scroll recording plus a
Lighthouse trace and a three-second impression test.

361. **One Focal Point Per Viewport — A Portfolio Case Study**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one artifact and the studio's specific decision; a huge image, a long
          caption, and slow media should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a scroll recording
             plus a Lighthouse trace and a three-second impression test. Context guard:
             lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

362. **A Named Spacing Scale — A Portfolio Case Study**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one artifact and the studio's specific decision; a huge image, a long
          caption, and slow media should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a scroll recording plus
             a Lighthouse trace and a three-second impression test. Context guard: lead
             with the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Every section invents a new 13px or 27px gap.

363. **A Single Accent With One Job — A Portfolio Case Study**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

364. **Real Content Before Decoration — A Portfolio Case Study**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a scroll recording
             plus a Lighthouse trace and a three-second impression test. Context guard:
             lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: The layout collapses as soon as a realistic title appears.

365. **A Signature That Survives The Swap Test — A Portfolio Case Study**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a scroll recording
             plus a Lighthouse trace and a three-second impression test. Context guard:
             lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: Only the palette and copy distinguish it from a competitor.

366. **Explicit States For Every Component — A Portfolio Case Study**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one artifact and the studio's specific decision; a huge image, a long
          caption, and slow media should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: The happy path is polished and the error path is an afterthought.

367. **Contrast Checked In Every State — A Portfolio Case Study**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one artifact and the studio's specific decision; a huge image, a long caption, and
          slow media should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a scroll recording plus
             a Lighthouse trace and a three-second impression test. Context guard: lead
             with the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Only resting body text passes while the muted error text fails.

368. **Logical Dom Order — A Portfolio Case Study**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Visual reordering sends focus to an unrelated control.

369. **A Clear Ending To The Page — A Portfolio Case Study**
   - Use: A clear ending gives the visitor a decision point. Here, protect one artifact and the studio's
          specific decision; a huge image, a long caption, and slow media should not change
          the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: The page just keeps generating sections with no close.

370. **Structure Over Ornament — A Portfolio Case Study**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one artifact and the studio's specific decision; a huge image, a long
          caption, and slow media should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             scroll recording plus a Lighthouse trace and a three-second impression test.
             Context guard: lead with the artifact, annotate decisions precisely, and
             reserve media dimensions.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

371. **Wireframes Before Css — A Portfolio Case Study**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: The first layout idea is implemented without a counter-proposal.

372. **Content-Driven Breakpoints — A Portfolio Case Study**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             scroll recording plus a Lighthouse trace and a three-second impression test.
             Context guard: lead with the artifact, annotate decisions precisely, and
             reserve media dimensions.
   - Fails when: Three media queries are copied from a framework with no observed failure.

373. **Designed Empty States — A Portfolio Case Study**
   - Use: Zero data is the first real experience for many users. Here, protect one artifact and the
          studio's specific decision; a huge image, a long caption, and slow media should not
          change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

374. **Errors That Explain Recovery — A Portfolio Case Study**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: Something went wrong replaces the user's work and offers no path.

375. **Reduced Motion As A Design — A Portfolio Case Study**
   - Use: The non-animated version must still explain the state change. Here, protect one artifact and
          the studio's specific decision; a huge image, a long caption, and slow media should
          not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

376. **Native Elements First — A Portfolio Case Study**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one artifact
          and the studio's specific decision; a huge image, a long caption, and slow media
          should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a scroll recording plus
             a Lighthouse trace and a three-second impression test. Context guard: lead
             with the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

377. **One Icon Drawing System — A Portfolio Case Study**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

378. **Tabular Numerals For Data — A Portfolio Case Study**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one artifact and
          the studio's specific decision; a huge image, a long caption, and slow media should
          not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a scroll recording plus a Lighthouse
             trace and a three-second impression test. Context guard: lead with the
             artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: A live counter shifts the row on every update.

379. **Semantic Color Naming — A Portfolio Case Study**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Every project starts with the same purple gradient.

380. **Bounded Line Length — A Portfolio Case Study**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one artifact and the
          studio's specific decision; a huge image, a long caption, and slow media should not
          change the decision.
   - Verify: Measure the body column at the widest supported width. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: A paragraph spans the full 1600px viewport.

381. **Reflow At 320 Pixels — A Portfolio Case Study**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a scroll recording
             plus a Lighthouse trace and a three-second impression test. Context guard:
             lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: The primary action moves offscreen or text is clipped.

382. **Visible Focus Everywhere — A Portfolio Case Study**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one artifact and the
          studio's specific decision; a huge image, a long caption, and slow media should not
          change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: outline:none removes the only visible focus cue.

383. **Aligned Attribute Rows — A Portfolio Case Study**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one artifact and the
          studio's specific decision; a huge image, a long caption, and slow media should not
          change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Three cards repeat the same prose and hide the differences.

384. **Persistent Visible Labels — A Portfolio Case Study**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a scroll recording plus a Lighthouse
             trace and a three-second impression test. Context guard: lead with the
             artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

385. **State Change, Not Just A Toast — A Portfolio Case Study**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one artifact
          and the studio's specific decision; a huge image, a long caption, and slow media
          should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: A toast disappears and the user cannot tell what changed.

386. **Real Loading Shapes — A Portfolio Case Study**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a scroll recording
             plus a Lighthouse trace and a three-second impression test. Context guard:
             lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

387. **Controlled Contrast Over Imagery — A Portfolio Case Study**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a scroll recording plus a Lighthouse
             trace and a three-second impression test. Context guard: lead with the
             artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: White text lands on a pale photograph and fails contrast.

388. **Sourced Numbers — A Portfolio Case Study**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one artifact and
          the studio's specific decision; a huge image, a long caption, and slow media should
          not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a scroll recording plus a
             Lighthouse trace and a three-second impression test. Context guard: lead with
             the artifact, annotate decisions precisely, and reserve media dimensions.
   - Fails when: 99.9% appears with no denominator or source.

389. **Recorded Design Decisions — A Portfolio Case Study**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          artifact and the studio's specific decision; a huge image, a long caption, and slow
          media should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a scroll recording plus a Lighthouse trace and a three-second impression
             test. Context guard: lead with the artifact, annotate decisions precisely, and
             reserve media dimensions.
   - Fails when: The mood board changes daily and no one remembers why.

390. **One Orchestrated Motion Moment — A Portfolio Case Study**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one artifact and the studio's specific decision; a huge image, a long caption, and
          slow media should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a scroll
             recording plus a Lighthouse trace and a three-second impression test. Context
             guard: lead with the artifact, annotate decisions precisely, and reserve media
             dimensions.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Notification Center

For a notification center, protect unread items that require action and those that do not. The stress
case is 50 queued events, one destructive action, and a duplicate alert; the review evidence is a
polite-live-region test plus a keyboard clear/archive walk.

391. **One Focal Point Per Viewport — A Notification Center**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect unread items that require action and those that do not; 50 queued events,
          one destructive action, and a duplicate alert should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

392. **A Named Spacing Scale — A Notification Center**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect unread items that require action and those that do not; 50 queued events,
          one destructive action, and a duplicate alert should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a polite-live-region
             test plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: Every section invents a new 13px or 27px gap.

393. **A Single Accent With One Job — A Notification Center**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

394. **Real Content Before Decoration — A Notification Center**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: The layout collapses as soon as a realistic title appears.

395. **A Signature That Survives The Swap Test — A Notification Center**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a polite-live-region
             test plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: Only the palette and copy distinguish it from a competitor.

396. **Explicit States For Every Component — A Notification Center**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect unread items that require action and those that do not; 50 queued events,
          one destructive action, and a duplicate alert should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: The happy path is polished and the error path is an afterthought.

397. **Contrast Checked In Every State — A Notification Center**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          unread items that require action and those that do not; 50 queued events, one
          destructive action, and a duplicate alert should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a polite-live-region
             test plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: Only resting body text passes while the muted error text fails.

398. **Logical Dom Order — A Notification Center**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: Visual reordering sends focus to an unrelated control.

399. **A Clear Ending To The Page — A Notification Center**
   - Use: A clear ending gives the visitor a decision point. Here, protect unread items that require
          action and those that do not; 50 queued events, one destructive action, and a
          duplicate alert should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a polite-live-region test
             plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: The page just keeps generating sections with no close.

400. **Structure Over Ornament — A Notification Center**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect unread items that require action and those that do not; 50 queued events,
          one destructive action, and a duplicate alert should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             polite-live-region test plus a keyboard clear/archive walk. Context guard:
             group by object, distinguish status from action, and keep timestamps honest.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

401. **Wireframes Before Css — A Notification Center**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect
          unread items that require action and those that do not; 50 queued events, one
          destructive action, and a duplicate alert should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: The first layout idea is implemented without a counter-proposal.

402. **Content-Driven Breakpoints — A Notification Center**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             polite-live-region test plus a keyboard clear/archive walk. Context guard:
             group by object, distinguish status from action, and keep timestamps honest.
   - Fails when: Three media queries are copied from a framework with no observed failure.

403. **Designed Empty States — A Notification Center**
   - Use: Zero data is the first real experience for many users. Here, protect unread items that require
          action and those that do not; 50 queued events, one destructive action, and a
          duplicate alert should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

404. **Errors That Explain Recovery — A Notification Center**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: Something went wrong replaces the user's work and offers no path.

405. **Reduced Motion As A Design — A Notification Center**
   - Use: The non-animated version must still explain the state change. Here, protect unread items that
          require action and those that do not; 50 queued events, one destructive action, and
          a duplicate alert should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a polite-live-region test
             plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

406. **Native Elements First — A Notification Center**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect unread items
          that require action and those that do not; 50 queued events, one destructive action,
          and a duplicate alert should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a polite-live-region
             test plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

407. **One Icon Drawing System — A Notification Center**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a polite-
             live-region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

408. **Tabular Numerals For Data — A Notification Center**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect unread items that
          require action and those that do not; 50 queued events, one destructive action, and
          a duplicate alert should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: A live counter shifts the row on every update.

409. **Semantic Color Naming — A Notification Center**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a polite-live-region test plus
             a keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: Every project starts with the same purple gradient.

410. **Bounded Line Length — A Notification Center**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect unread items that require
          action and those that do not; 50 queued events, one destructive action, and a
          duplicate alert should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: A paragraph spans the full 1600px viewport.

411. **Reflow At 320 Pixels — A Notification Center**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a polite-live-region
             test plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: The primary action moves offscreen or text is clipped.

412. **Visible Focus Everywhere — A Notification Center**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect unread items that require
          action and those that do not; 50 queued events, one destructive action, and a
          duplicate alert should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a polite-live-region test
             plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: outline:none removes the only visible focus cue.

413. **Aligned Attribute Rows — A Notification Center**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect unread items that
          require action and those that do not; 50 queued events, one destructive action, and
          a duplicate alert should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: Three cards repeat the same prose and hide the differences.

414. **Persistent Visible Labels — A Notification Center**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

415. **State Change, Not Just A Toast — A Notification Center**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect unread items
          that require action and those that do not; 50 queued events, one destructive action,
          and a duplicate alert should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: A toast disappears and the user cannot tell what changed.

416. **Real Loading Shapes — A Notification Center**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect unread
          items that require action and those that do not; 50 queued events, one destructive
          action, and a duplicate alert should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

417. **Controlled Contrast Over Imagery — A Notification Center**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect
          unread items that require action and those that do not; 50 queued events, one
          destructive action, and a duplicate alert should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a polite-live-region test plus a
             keyboard clear/archive walk. Context guard: group by object, distinguish
             status from action, and keep timestamps honest.
   - Fails when: White text lands on a pale photograph and fails contrast.

418. **Sourced Numbers — A Notification Center**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect unread items that
          require action and those that do not; 50 queued events, one destructive action, and
          a duplicate alert should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a polite-live-region test
             plus a keyboard clear/archive walk. Context guard: group by object,
             distinguish status from action, and keep timestamps honest.
   - Fails when: 99.9% appears with no denominator or source.

419. **Recorded Design Decisions — A Notification Center**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect
          unread items that require action and those that do not; 50 queued events, one
          destructive action, and a duplicate alert should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a polite-live-region test plus a keyboard clear/archive walk. Context
             guard: group by object, distinguish status from action, and keep timestamps
             honest.
   - Fails when: The mood board changes daily and no one remembers why.

420. **One Orchestrated Motion Moment — A Notification Center**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          unread items that require action and those that do not; 50 queued events, one
          destructive action, and a duplicate alert should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a polite-live-
             region test plus a keyboard clear/archive walk. Context guard: group by
             object, distinguish status from action, and keep timestamps honest.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Form With Validation

For a form with validation, protect one correct submission and a recoverable mistake. The stress case is
autofill, a server error, and a screen-reader-only label; the review evidence is a keyboard-only submit
with invalid, valid, and server-rejected input.

421. **One Focal Point Per Viewport — A Form With Validation**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one correct submission and a recoverable mistake; autofill, a server error,
          and a screen-reader-only label should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

422. **A Named Spacing Scale — A Form With Validation**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one correct submission and a recoverable mistake; autofill, a server error,
          and a screen-reader-only label should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: Every section invents a new 13px or 27px gap.

423. **A Single Accent With One Job — A Form With Validation**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

424. **Real Content Before Decoration — A Form With Validation**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: The layout collapses as soon as a realistic title appears.

425. **A Signature That Survives The Swap Test — A Form With Validation**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: Only the palette and copy distinguish it from a competitor.

426. **Explicit States For Every Component — A Form With Validation**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one correct submission and a recoverable mistake; autofill, a server error,
          and a screen-reader-only label should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a keyboard-only submit with
             invalid, valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: The happy path is polished and the error path is an afterthought.

427. **Contrast Checked In Every State — A Form With Validation**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: Only resting body text passes while the muted error text fails.

428. **Logical Dom Order — A Form With Validation**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a keyboard-only submit with
             invalid, valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: Visual reordering sends focus to an unrelated control.

429. **A Clear Ending To The Page — A Form With Validation**
   - Use: A clear ending gives the visitor a decision point. Here, protect one correct submission and a
          recoverable mistake; autofill, a server error, and a screen-reader-only label should
          not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: The page just keeps generating sections with no close.

430. **Structure Over Ornament — A Form With Validation**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one correct submission and a recoverable mistake; autofill, a server error,
          and a screen-reader-only label should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             keyboard-only submit with invalid, valid, and server-rejected input. Context
             guard: keep labels visible, associate errors programmatically, and never
             discard input.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

431. **Wireframes Before Css — A Form With Validation**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a keyboard-
             only submit with invalid, valid, and server-rejected input. Context guard:
             keep labels visible, associate errors programmatically, and never discard
             input.
   - Fails when: The first layout idea is implemented without a counter-proposal.

432. **Content-Driven Breakpoints — A Form With Validation**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             keyboard-only submit with invalid, valid, and server-rejected input. Context
             guard: keep labels visible, associate errors programmatically, and never
             discard input.
   - Fails when: Three media queries are copied from a framework with no observed failure.

433. **Designed Empty States — A Form With Validation**
   - Use: Zero data is the first real experience for many users. Here, protect one correct submission
          and a recoverable mistake; autofill, a server error, and a screen-reader-only label
          should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

434. **Errors That Explain Recovery — A Form With Validation**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: Something went wrong replaces the user's work and offers no path.

435. **Reduced Motion As A Design — A Form With Validation**
   - Use: The non-animated version must still explain the state change. Here, protect one correct
          submission and a recoverable mistake; autofill, a server error, and a screen-reader-
          only label should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a keyboard-only submit with
             invalid, valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

436. **Native Elements First — A Form With Validation**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one correct
          submission and a recoverable mistake; autofill, a server error, and a screen-reader-
          only label should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

437. **One Icon Drawing System — A Form With Validation**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a keyboard-
             only submit with invalid, valid, and server-rejected input. Context guard:
             keep labels visible, associate errors programmatically, and never discard
             input.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

438. **Tabular Numerals For Data — A Form With Validation**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one correct
          submission and a recoverable mistake; autofill, a server error, and a screen-reader-
          only label should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a keyboard-only submit with invalid,
             valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: A live counter shifts the row on every update.

439. **Semantic Color Naming — A Form With Validation**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a keyboard-only submit with
             invalid, valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: Every project starts with the same purple gradient.

440. **Bounded Line Length — A Form With Validation**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one correct submission
          and a recoverable mistake; autofill, a server error, and a screen-reader-only label
          should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a keyboard-only submit with
             invalid, valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: A paragraph spans the full 1600px viewport.

441. **Reflow At 320 Pixels — A Form With Validation**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: The primary action moves offscreen or text is clipped.

442. **Visible Focus Everywhere — A Form With Validation**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one correct submission
          and a recoverable mistake; autofill, a server error, and a screen-reader-only label
          should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: outline:none removes the only visible focus cue.

443. **Aligned Attribute Rows — A Form With Validation**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one correct submission
          and a recoverable mistake; autofill, a server error, and a screen-reader-only label
          should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a keyboard-only submit with
             invalid, valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: Three cards repeat the same prose and hide the differences.

444. **Persistent Visible Labels — A Form With Validation**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a keyboard-only submit with invalid,
             valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

445. **State Change, Not Just A Toast — A Form With Validation**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one correct
          submission and a recoverable mistake; autofill, a server error, and a screen-reader-
          only label should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: A toast disappears and the user cannot tell what changed.

446. **Real Loading Shapes — A Form With Validation**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

447. **Controlled Contrast Over Imagery — A Form With Validation**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a keyboard-only submit with invalid,
             valid, and server-rejected input. Context guard: keep labels visible,
             associate errors programmatically, and never discard input.
   - Fails when: White text lands on a pale photograph and fails contrast.

448. **Sourced Numbers — A Form With Validation**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one correct
          submission and a recoverable mistake; autofill, a server error, and a screen-reader-
          only label should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a keyboard-only submit
             with invalid, valid, and server-rejected input. Context guard: keep labels
             visible, associate errors programmatically, and never discard input.
   - Fails when: 99.9% appears with no denominator or source.

449. **Recorded Design Decisions — A Form With Validation**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a keyboard-only submit with invalid, valid, and server-rejected input.
             Context guard: keep labels visible, associate errors programmatically, and
             never discard input.
   - Fails when: The mood board changes daily and no one remembers why.

450. **One Orchestrated Motion Moment — A Form With Validation**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one correct submission and a recoverable mistake; autofill, a server error, and a
          screen-reader-only label should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a keyboard-only
             submit with invalid, valid, and server-rejected input. Context guard: keep
             labels visible, associate errors programmatically, and never discard input.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Chart Detail View

For a chart detail view, protect the change that matters and its source. The stress case is missing
data, an outlier, and a rainbow legend; the review evidence is a table fallback plus a keyboard tooltip
and contrast check.

451. **One Focal Point Per Viewport — A Chart Detail View**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect the change that matters and its source; missing data, an outlier, and a
          rainbow legend should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

452. **A Named Spacing Scale — A Chart Detail View**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect the change that matters and its source; missing data, an outlier, and a
          rainbow legend should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: Every section invents a new 13px or 27px gap.

453. **A Single Accent With One Job — A Chart Detail View**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

454. **Real Content Before Decoration — A Chart Detail View**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: The layout collapses as soon as a realistic title appears.

455. **A Signature That Survives The Swap Test — A Chart Detail View**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: Only the palette and copy distinguish it from a competitor.

456. **Explicit States For Every Component — A Chart Detail View**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect the change that matters and its source; missing data, an outlier, and a
          rainbow legend should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: The happy path is polished and the error path is an afterthought.

457. **Contrast Checked In Every State — A Chart Detail View**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          the change that matters and its source; missing data, an outlier, and a rainbow
          legend should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: Only resting body text passes while the muted error text fails.

458. **Logical Dom Order — A Chart Detail View**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: Visual reordering sends focus to an unrelated control.

459. **A Clear Ending To The Page — A Chart Detail View**
   - Use: A clear ending gives the visitor a decision point. Here, protect the change that matters and
          its source; missing data, an outlier, and a rainbow legend should not change the
          decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: The page just keeps generating sections with no close.

460. **Structure Over Ornament — A Chart Detail View**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect the change that matters and its source; missing data, an outlier, and a
          rainbow legend should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             table fallback plus a keyboard tooltip and contrast check. Context guard:
             annotate the key change, include units/source, and offer a nonvisual summary.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

461. **Wireframes Before Css — A Chart Detail View**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a table
             fallback plus a keyboard tooltip and contrast check. Context guard: annotate
             the key change, include units/source, and offer a nonvisual summary.
   - Fails when: The first layout idea is implemented without a counter-proposal.

462. **Content-Driven Breakpoints — A Chart Detail View**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a table
             fallback plus a keyboard tooltip and contrast check. Context guard: annotate
             the key change, include units/source, and offer a nonvisual summary.
   - Fails when: Three media queries are copied from a framework with no observed failure.

463. **Designed Empty States — A Chart Detail View**
   - Use: Zero data is the first real experience for many users. Here, protect the change that matters
          and its source; missing data, an outlier, and a rainbow legend should not change the
          decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a table
             fallback plus a keyboard tooltip and contrast check. Context guard: annotate
             the key change, include units/source, and offer a nonvisual summary.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

464. **Errors That Explain Recovery — A Chart Detail View**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: Something went wrong replaces the user's work and offers no path.

465. **Reduced Motion As A Design — A Chart Detail View**
   - Use: The non-animated version must still explain the state change. Here, protect the change that
          matters and its source; missing data, an outlier, and a rainbow legend should not
          change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

466. **Native Elements First — A Chart Detail View**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect the change
          that matters and its source; missing data, an outlier, and a rainbow legend should
          not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

467. **One Icon Drawing System — A Chart Detail View**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect the change
          that matters and its source; missing data, an outlier, and a rainbow legend should
          not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a table
             fallback plus a keyboard tooltip and contrast check. Context guard: annotate
             the key change, include units/source, and offer a nonvisual summary.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

468. **Tabular Numerals For Data — A Chart Detail View**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect the change that
          matters and its source; missing data, an outlier, and a rainbow legend should not
          change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: A live counter shifts the row on every update.

469. **Semantic Color Naming — A Chart Detail View**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect the change
          that matters and its source; missing data, an outlier, and a rainbow legend should
          not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: Every project starts with the same purple gradient.

470. **Bounded Line Length — A Chart Detail View**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect the change that matters
          and its source; missing data, an outlier, and a rainbow legend should not change the
          decision.
   - Verify: Measure the body column at the widest supported width. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: A paragraph spans the full 1600px viewport.

471. **Reflow At 320 Pixels — A Chart Detail View**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a table fallback plus
             a keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: The primary action moves offscreen or text is clipped.

472. **Visible Focus Everywhere — A Chart Detail View**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect the change that matters
          and its source; missing data, an outlier, and a rainbow legend should not change the
          decision.
   - Verify: Tab across every surface, including media and dark sections. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: outline:none removes the only visible focus cue.

473. **Aligned Attribute Rows — A Chart Detail View**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect the change that matters
          and its source; missing data, an outlier, and a rainbow legend should not change the
          decision.
   - Verify: Ask a reader to find one attribute across all options. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: Three cards repeat the same prose and hide the differences.

474. **Persistent Visible Labels — A Chart Detail View**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect the change
          that matters and its source; missing data, an outlier, and a rainbow legend should
          not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

475. **State Change, Not Just A Toast — A Chart Detail View**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect the change
          that matters and its source; missing data, an outlier, and a rainbow legend should
          not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: A toast disappears and the user cannot tell what changed.

476. **Real Loading Shapes — A Chart Detail View**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a table fallback
             plus a keyboard tooltip and contrast check. Context guard: annotate the key
             change, include units/source, and offer a nonvisual summary.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

477. **Controlled Contrast Over Imagery — A Chart Detail View**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a table fallback plus a keyboard
             tooltip and contrast check. Context guard: annotate the key change, include
             units/source, and offer a nonvisual summary.
   - Fails when: White text lands on a pale photograph and fails contrast.

478. **Sourced Numbers — A Chart Detail View**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect the change that
          matters and its source; missing data, an outlier, and a rainbow legend should not
          change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a table fallback plus a
             keyboard tooltip and contrast check. Context guard: annotate the key change,
             include units/source, and offer a nonvisual summary.
   - Fails when: 99.9% appears with no denominator or source.

479. **Recorded Design Decisions — A Chart Detail View**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect the
          change that matters and its source; missing data, an outlier, and a rainbow legend
          should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a table fallback plus a keyboard tooltip and contrast check. Context
             guard: annotate the key change, include units/source, and offer a nonvisual
             summary.
   - Fails when: The mood board changes daily and no one remembers why.

480. **One Orchestrated Motion Moment — A Chart Detail View**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          the change that matters and its source; missing data, an outlier, and a rainbow
          legend should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a table
             fallback plus a keyboard tooltip and contrast check. Context guard: annotate
             the key change, include units/source, and offer a nonvisual summary.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Command Palette

For a command palette, protect one matched command and its consequence. The stress case is ambiguous
synonyms, 500 results, and a destructive command; the review evidence is a type/arrow/enter keyboard
test plus a no-results screenshot.

481. **One Focal Point Per Viewport — A Command Palette**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one matched command and its consequence; ambiguous synonyms, 500 results,
          and a destructive command should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

482. **A Named Spacing Scale — A Command Palette**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one matched command and its consequence; ambiguous synonyms, 500 results,
          and a destructive command should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: Every section invents a new 13px or 27px gap.

483. **A Single Accent With One Job — A Command Palette**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

484. **Real Content Before Decoration — A Command Palette**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: The layout collapses as soon as a realistic title appears.

485. **A Signature That Survives The Swap Test — A Command Palette**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: Only the palette and copy distinguish it from a competitor.

486. **Explicit States For Every Component — A Command Palette**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one matched command and its consequence; ambiguous synonyms, 500 results,
          and a destructive command should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a type/arrow/enter keyboard test
             plus a no-results screenshot. Context guard: rank by recent and safe actions,
             expose scope, and require confirmation for destructive commands.
   - Fails when: The happy path is polished and the error path is an afterthought.

487. **Contrast Checked In Every State — A Command Palette**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: Only resting body text passes while the muted error text fails.

488. **Logical Dom Order — A Command Palette**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a type/arrow/enter keyboard test
             plus a no-results screenshot. Context guard: rank by recent and safe actions,
             expose scope, and require confirmation for destructive commands.
   - Fails when: Visual reordering sends focus to an unrelated control.

489. **A Clear Ending To The Page — A Command Palette**
   - Use: A clear ending gives the visitor a decision point. Here, protect one matched command and its
          consequence; ambiguous synonyms, 500 results, and a destructive command should not
          change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: The page just keeps generating sections with no close.

490. **Structure Over Ornament — A Command Palette**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one matched command and its consequence; ambiguous synonyms, 500 results,
          and a destructive command should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

491. **Wireframes Before Css — A Command Palette**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: The first layout idea is implemented without a counter-proposal.

492. **Content-Driven Breakpoints — A Command Palette**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: Three media queries are copied from a framework with no observed failure.

493. **Designed Empty States — A Command Palette**
   - Use: Zero data is the first real experience for many users. Here, protect one matched command and
          its consequence; ambiguous synonyms, 500 results, and a destructive command should
          not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

494. **Errors That Explain Recovery — A Command Palette**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: Something went wrong replaces the user's work and offers no path.

495. **Reduced Motion As A Design — A Command Palette**
   - Use: The non-animated version must still explain the state change. Here, protect one matched
          command and its consequence; ambiguous synonyms, 500 results, and a destructive
          command should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a type/arrow/enter keyboard
             test plus a no-results screenshot. Context guard: rank by recent and safe
             actions, expose scope, and require confirmation for destructive commands.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

496. **Native Elements First — A Command Palette**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one matched
          command and its consequence; ambiguous synonyms, 500 results, and a destructive
          command should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

497. **One Icon Drawing System — A Command Palette**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

498. **Tabular Numerals For Data — A Command Palette**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one matched
          command and its consequence; ambiguous synonyms, 500 results, and a destructive
          command should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a type/arrow/enter keyboard test
             plus a no-results screenshot. Context guard: rank by recent and safe actions,
             expose scope, and require confirmation for destructive commands.
   - Fails when: A live counter shifts the row on every update.

499. **Semantic Color Naming — A Command Palette**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a type/arrow/enter keyboard
             test plus a no-results screenshot. Context guard: rank by recent and safe
             actions, expose scope, and require confirmation for destructive commands.
   - Fails when: Every project starts with the same purple gradient.

500. **Bounded Line Length — A Command Palette**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one matched command and
          its consequence; ambiguous synonyms, 500 results, and a destructive command should
          not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a type/arrow/enter keyboard test
             plus a no-results screenshot. Context guard: rank by recent and safe actions,
             expose scope, and require confirmation for destructive commands.
   - Fails when: A paragraph spans the full 1600px viewport.

501. **Reflow At 320 Pixels — A Command Palette**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: The primary action moves offscreen or text is clipped.

502. **Visible Focus Everywhere — A Command Palette**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one matched command and
          its consequence; ambiguous synonyms, 500 results, and a destructive command should
          not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: outline:none removes the only visible focus cue.

503. **Aligned Attribute Rows — A Command Palette**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one matched command and
          its consequence; ambiguous synonyms, 500 results, and a destructive command should
          not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a type/arrow/enter keyboard test
             plus a no-results screenshot. Context guard: rank by recent and safe actions,
             expose scope, and require confirmation for destructive commands.
   - Fails when: Three cards repeat the same prose and hide the differences.

504. **Persistent Visible Labels — A Command Palette**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a type/arrow/enter keyboard test plus a
             no-results screenshot. Context guard: rank by recent and safe actions, expose
             scope, and require confirmation for destructive commands.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

505. **State Change, Not Just A Toast — A Command Palette**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one matched
          command and its consequence; ambiguous synonyms, 500 results, and a destructive
          command should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: A toast disappears and the user cannot tell what changed.

506. **Real Loading Shapes — A Command Palette**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

507. **Controlled Contrast Over Imagery — A Command Palette**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a type/arrow/enter keyboard test plus
             a no-results screenshot. Context guard: rank by recent and safe actions,
             expose scope, and require confirmation for destructive commands.
   - Fails when: White text lands on a pale photograph and fails contrast.

508. **Sourced Numbers — A Command Palette**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one matched
          command and its consequence; ambiguous synonyms, 500 results, and a destructive
          command should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a type/arrow/enter
             keyboard test plus a no-results screenshot. Context guard: rank by recent and
             safe actions, expose scope, and require confirmation for destructive commands.
   - Fails when: 99.9% appears with no denominator or source.

509. **Recorded Design Decisions — A Command Palette**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a type/arrow/enter keyboard test plus a no-results screenshot. Context
             guard: rank by recent and safe actions, expose scope, and require confirmation
             for destructive commands.
   - Fails when: The mood board changes daily and no one remembers why.

510. **One Orchestrated Motion Moment — A Command Palette**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one matched command and its consequence; ambiguous synonyms, 500 results, and a
          destructive command should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a
             type/arrow/enter keyboard test plus a no-results screenshot. Context guard:
             rank by recent and safe actions, expose scope, and require confirmation for
             destructive commands.
   - Fails when: Every section fades, lifts, and parallaxes independently.

## A Multi-Step Wizard

For a multi-step wizard, protect one decision per step and a truthful summary. The stress case is back
navigation with lost data, a long review, and a failed final submit; the review evidence is a
back/forward/resume walk plus a final review screenshot.

511. **One Focal Point Per Viewport — A Multi-Step Wizard**
   - Use: Give one region the job of carrying the primary meaning; everything else is support. Here,
          protect one decision per step and a truthful summary; back navigation with lost
          data, a long review, and a failed final submit should not change the decision.
   - Verify: Squint at the rendered view; one region should still own attention. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: A headline, illustration, badge, and CTA all compete for the first glance.

512. **A Named Spacing Scale — A Multi-Step Wizard**
   - Use: A small set of named steps makes grouping consistent and reduces arbitrary margins. Here,
          protect one decision per step and a truthful summary; back navigation with lost
          data, a long review, and a failed final submit should not change the decision.
   - Verify: Map every gap to a token; inspect the longest and empty cases. Use a back/forward/resume
             walk plus a final review screenshot. Context guard: persist state, show a
             compact review, and keep the final consequence explicit.
   - Fails when: Every section invents a new 13px or 27px gap.

513. **A Single Accent With One Job — A Multi-Step Wizard**
   - Use: Scarcity lets the accent point to the one action or state that matters. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Count accent uses in one viewport; each should share the same meaning. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: The same color marks links, borders, icons, charts, and decoration.

514. **Real Content Before Decoration — A Multi-Step Wizard**
   - Use: Actual strings, numbers, and states reveal whether the structure works. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Replace lorem text with long, empty, error, and translated content. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: The layout collapses as soon as a realistic title appears.

515. **A Signature That Survives The Swap Test — A Multi-Step Wizard**
   - Use: A specific structural or material choice makes the work hard to rebrand. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Swap the logo and product name; the signature should stop fitting. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: Only the palette and copy distinguish it from a competitor.

516. **Explicit States For Every Component — A Multi-Step Wizard**
   - Use: Loading, empty, error, and success are part of the component contract, not cleanup work. Here,
          protect one decision per step and a truthful summary; back navigation with lost
          data, a long review, and a failed final submit should not change the decision.
   - Verify: Render every state from the same API with real copy. Use a back/forward/resume walk plus a
             final review screenshot. Context guard: persist state, show a compact review,
             and keep the final consequence explicit.
   - Fails when: The happy path is polished and the error path is an afterthought.

517. **Contrast Checked In Every State — A Multi-Step Wizard**
   - Use: Hover, focus, disabled, error, and dark surfaces change the pair being judged. Here, protect
          one decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Calculate each pair and screenshot the component in each state. Use a back/forward/resume
             walk plus a final review screenshot. Context guard: persist state, show a
             compact review, and keep the final consequence explicit.
   - Fails when: Only resting body text passes while the muted error text fails.

518. **Logical Dom Order — A Multi-Step Wizard**
   - Use: DOM order is the interaction order for keyboard and assistive technology. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Tab through the primary task without using a mouse. Use a back/forward/resume walk plus a
             final review screenshot. Context guard: persist state, show a compact review,
             and keep the final consequence explicit.
   - Fails when: Visual reordering sends focus to an unrelated control.

519. **A Clear Ending To The Page — A Multi-Step Wizard**
   - Use: A clear ending gives the visitor a decision point. Here, protect one decision per step and a
          truthful summary; back navigation with lost data, a long review, and a failed final
          submit should not change the decision.
   - Verify: Reach the end and find a conclusion, summary, or next action. Use a back/forward/resume
             walk plus a final review screenshot. Context guard: persist state, show a
             compact review, and keep the final consequence explicit.
   - Fails when: The page just keeps generating sections with no close.

520. **Structure Over Ornament — A Multi-Step Wizard**
   - Use: Rows, rules, sequence, and grouping can carry information without extra ornament. Here,
          protect one decision per step and a truthful summary; back navigation with lost
          data, a long review, and a failed final submit should not change the decision.
   - Verify: Remove decorative chrome and see whether the content relationships remain clear. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: Everything is a card, so comparison and hierarchy disappear.

521. **Wireframes Before Css — A Multi-Step Wizard**
   - Use: A cheap sketch exposes hierarchy and content stress before CSS locks it in. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Compare two wireframes against the primary job and longest content case. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: The first layout idea is implemented without a counter-proposal.

522. **Content-Driven Breakpoints — A Multi-Step Wizard**
   - Use: A breakpoint should fire when the content fails, not at a device cliche. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Resize slowly and record the exact width where line length or alignment breaks. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: Three media queries are copied from a framework with no observed failure.

523. **Designed Empty States — A Multi-Step Wizard**
   - Use: Zero data is the first real experience for many users. Here, protect one decision per step and
          a truthful summary; back navigation with lost data, a long review, and a failed
          final submit should not change the decision.
   - Verify: Load a fresh account and read the first-run screen without explanation. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: The workspace shows a blank rectangle and a generic illustration.

524. **Errors That Explain Recovery — A Multi-Step Wizard**
   - Use: An error is useful only if it names what happened and what to do next. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Force a failed submit and check the copy, focus, and preserved input. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: Something went wrong replaces the user's work and offers no path.

525. **Reduced Motion As A Design — A Multi-Step Wizard**
   - Use: The non-animated version must still explain the state change. Here, protect one decision per
          step and a truthful summary; back navigation with lost data, a long review, and a
          failed final submit should not change the decision.
   - Verify: Enable reduced motion and repeat the primary interaction. Use a back/forward/resume walk
             plus a final review screenshot. Context guard: persist state, show a compact
             review, and keep the final consequence explicit.
   - Fails when: Only durations shrink; transforms, parallax, and autoplay remain.

526. **Native Elements First — A Multi-Step Wizard**
   - Use: Native elements supply behavior, focus, and accessibility for free. Here, protect one decision
          per step and a truthful summary; back navigation with lost data, a long review, and
          a failed final submit should not change the decision.
   - Verify: Inspect the rendered element before adding roles or attributes. Use a back/forward/resume
             walk plus a final review screenshot. Context guard: persist state, show a
             compact review, and keep the final consequence explicit.
   - Fails when: A div with role=button reimplements keyboard behavior badly.

527. **One Icon Drawing System — A Multi-Step Wizard**
   - Use: A consistent drawing system keeps small controls legible as a family. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Place all icons at 16px and compare terminals, corners, and optical weight. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: Mixed filled and outline icons make equal actions look unequal.

528. **Tabular Numerals For Data — A Multi-Step Wizard**
   - Use: Fixed-width digits let values align and changes stay readable. Here, protect one decision per
          step and a truthful summary; back navigation with lost data, a long review, and a
          failed final submit should not change the decision.
   - Verify: Replace 1 with 10,000 and compare the column edge. Use a back/forward/resume walk plus a
             final review screenshot. Context guard: persist state, show a compact review,
             and keep the final consequence explicit.
   - Fails when: A live counter shifts the row on every update.

529. **Semantic Color Naming — A Multi-Step Wizard**
   - Use: Naming colors after their role and subject keeps choices intentional. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Explain each hue from the brief, not from a trend list. Use a back/forward/resume walk plus
             a final review screenshot. Context guard: persist state, show a compact
             review, and keep the final consequence explicit.
   - Fails when: Every project starts with the same purple gradient.

530. **Bounded Line Length — A Multi-Step Wizard**
   - Use: A bounded measure keeps long-form reading comfortable. Here, protect one decision per step and
          a truthful summary; back navigation with lost data, a long review, and a failed
          final submit should not change the decision.
   - Verify: Measure the body column at the widest supported width. Use a back/forward/resume walk plus
             a final review screenshot. Context guard: persist state, show a compact
             review, and keep the final consequence explicit.
   - Fails when: A paragraph spans the full 1600px viewport.

531. **Reflow At 320 Pixels — A Multi-Step Wizard**
   - Use: A narrow CSS width exposes overflow, hidden actions, and weak hierarchy. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Screenshot at 320px, 200% zoom, and with a long unbroken string. Use a back/forward/resume
             walk plus a final review screenshot. Context guard: persist state, show a
             compact review, and keep the final consequence explicit.
   - Fails when: The primary action moves offscreen or text is clipped.

532. **Visible Focus Everywhere — A Multi-Step Wizard**
   - Use: Keyboard users need a persistent answer to where am I. Here, protect one decision per step and
          a truthful summary; back navigation with lost data, a long review, and a failed
          final submit should not change the decision.
   - Verify: Tab across every surface, including media and dark sections. Use a back/forward/resume walk
             plus a final review screenshot. Context guard: persist state, show a compact
             review, and keep the final consequence explicit.
   - Fails when: outline:none removes the only visible focus cue.

533. **Aligned Attribute Rows — A Multi-Step Wizard**
   - Use: Aligned rows make attributes and tradeoffs inspectable. Here, protect one decision per step
          and a truthful summary; back navigation with lost data, a long review, and a failed
          final submit should not change the decision.
   - Verify: Ask a reader to find one attribute across all options. Use a back/forward/resume walk plus
             a final review screenshot. Context guard: persist state, show a compact
             review, and keep the final consequence explicit.
   - Fails when: Three cards repeat the same prose and hide the differences.

534. **Persistent Visible Labels — A Multi-Step Wizard**
   - Use: A visible label survives autofill, translation, and error correction. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Fill the field and re-read it without focusing. Use a back/forward/resume walk plus a final
             review screenshot. Context guard: persist state, show a compact review, and
             keep the final consequence explicit.
   - Fails when: Placeholder-only labeling vanishes as soon as the user types.

535. **State Change, Not Just A Toast — A Multi-Step Wizard**
   - Use: Completion should alter the interface, not merely announce itself. Here, protect one decision
          per step and a truthful summary; back navigation with lost data, a long review, and
          a failed final submit should not change the decision.
   - Verify: Finish the primary action and observe the resulting object or status. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: A toast disappears and the user cannot tell what changed.

536. **Real Loading Shapes — A Multi-Step Wizard**
   - Use: A shape that mirrors the final view prevents jumps and sets expectations. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Compare loading and loaded screenshots at the same scroll position. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: A spinner gives no clue whether a title, list, or chart is coming.

537. **Controlled Contrast Over Imagery — A Multi-Step Wizard**
   - Use: Text over unpredictable imagery needs a controlled luminance relationship. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Swap in the lightest and darkest approved image. Use a back/forward/resume walk plus a
             final review screenshot. Context guard: persist state, show a compact review,
             and keep the final consequence explicit.
   - Fails when: White text lands on a pale photograph and fails contrast.

538. **Sourced Numbers — A Multi-Step Wizard**
   - Use: Quantities, dates, and claims need provenance to be credible. Here, protect one decision per
          step and a truthful summary; back navigation with lost data, a long review, and a
          failed final submit should not change the decision.
   - Verify: Ask what dataset, time window, and unit produced each number. Use a back/forward/resume
             walk plus a final review screenshot. Context guard: persist state, show a
             compact review, and keep the final consequence explicit.
   - Fails when: 99.9% appears with no denominator or source.

539. **Recorded Design Decisions — A Multi-Step Wizard**
   - Use: Recording rejected alternatives prevents accidental drift back to defaults. Here, protect one
          decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Read the plan after implementation and point to the visible consequence of each decision.
             Use a back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: The mood board changes daily and no one remembers why.

540. **One Orchestrated Motion Moment — A Multi-Step Wizard**
   - Use: One purposeful transition can explain a change better than many small effects. Here, protect
          one decision per step and a truthful summary; back navigation with lost data, a long
          review, and a failed final submit should not change the decision.
   - Verify: Name the single state change that motion clarifies and remove the rest. Use a
             back/forward/resume walk plus a final review screenshot. Context guard:
             persist state, show a compact review, and keep the final consequence explicit.
   - Fails when: Every section fades, lifts, and parallaxes independently.
