# Appendix: 540 Anti-Patterns and Fixes

These are defaults, not sins. A brief can legitimately request any of them; the failure is using one
without a reason. Each entry gives the information loss, a concrete repair, and a context-specific
guard.

## A Landing Page

For a landing page, protect the product mechanism and one conversion. The stress case that exposes lazy
defaults is a long headline, missing screenshot, and three competing CTAs.

1. **Three Equal Feature Cards As The Whole Argument — A Landing Page**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   landing page, protect the product mechanism and one conversion.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: A reader can explain why one point follows another.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

2. **A Purple-To-Indigo Gradient Wash — A Landing Page**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: Each hue has a named job in the brief.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

3. **Glassmorphism On Every Panel — A Landing Page**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Use opaque surfaces with one elevation language. Use a first-viewport screenshot at 320px and
          1280px plus a three-second test with a stranger; the guard is: Text remains legible
          over every approved background.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

4. **All-Caps Eyebrows Above Every Heading — A Landing Page**
   - Why it fails: Repeated caps add noise without adding information. For a landing page, protect the
                   product mechanism and one conversion.
   - Fix: Use the eyebrow only where it names a category or step. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: Removing it
          does not make a section unclear.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

5. **Middle-Dot Meta Strings Everywhere — A Landing Page**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a first-
          viewport screenshot at 320px and 1280px plus a three-second test with a stranger;
          the guard is: Each item answers a reader question.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

6. **An Arrow On Every Link — A Landing Page**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Reserve directional marks for navigation or a real next step. Use a first-viewport screenshot
          at 320px and 1280px plus a three-second test with a stranger; the guard is: Inline
          text links read cleanly.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

7. **Typographic Polish As The Only Identity — A Landing Page**
   - Why it fails: Typography alone rarely creates specificity. For a landing page, protect the product
                   mechanism and one conversion.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: The headline still makes sense read aloud without styling.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

8. **Emoji As Interface Icons — A Landing Page**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Use one accessible icon set with consistent labels. Use a first-viewport screenshot at 320px
          and 1280px plus a three-second test with a stranger; the guard is: Every icon has a
          text alternative where needed.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

9. **Fade-Up On Every Section — A Landing Page**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Animate one meaningful transition and keep the rest static. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: Reduced
          motion leaves the reading path intact.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

10. **Hover Lift On Every Card — A Landing Page**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Use hover feedback only on real controls and links. Use a first-viewport screenshot at 320px
          and 1280px plus a three-second test with a stranger; the guard is: Pointer and
          keyboard behavior agree.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

11. **Invented 99.9% Proof — A Landing Page**
   - Why it fails: Unsupported precision destroys trust instantly. For a landing page, protect the
                   product mechanism and one conversion.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a first-viewport screenshot
          at 320px and 1280px plus a three-second test with a stranger; the guard is: A
          reviewer can find the denominator and source.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

12. **Placeholder Text Used As A Label — A Landing Page**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Use a persistent label plus concise helper text. Use a first-viewport screenshot at 320px and
          1280px plus a three-second test with a stranger; the guard is: The field remains
          understandable when filled.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

13. **Color As The Only State Cue — A Landing Page**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   landing page, protect the product mechanism and one conversion.
   - Fix: Pair color with text, icon, shape, or position. Use a first-viewport screenshot at 320px and
          1280px plus a three-second test with a stranger; the guard is: A grayscale
          screenshot still communicates state.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

14. **Outline:None With No Replacement — A Landing Page**
   - Why it fails: It removes the keyboard user's location. For a landing page, protect the product
                   mechanism and one conversion.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: Tab reaches
          every control visibly.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

15. **Pure Black Dark Mode With Neon Glow — A Landing Page**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a landing page, protect
                   the product mechanism and one conversion.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: Body,
          muted, and disabled text all pass.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

16. **Five Shadow Recipes In One Page — A Landing Page**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a landing page, protect
                   the product mechanism and one conversion.
   - Fix: Define one or two elevation steps tied to real layers. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: A user can
          tell what is above what.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

17. **Three Font Families For No Reason — A Landing Page**
   - Why it fails: Extra faces add requests and dilute voice. For a landing page, protect the product
                   mechanism and one conversion.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: Each family has a specific job and fallback.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

18. **A Centered Hero With Two Buttons By Default — A Landing Page**
   - Why it fails: The default layout avoids deciding what the product actually does. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Let the product mechanism determine the first viewport. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: A stranger
          can name the product's job in three seconds.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

19. **Fake Browser Chrome As Decoration — A Landing Page**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: The visual can be traced to a shipped or specified behavior.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

20. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Landing Page**
   - Why it fails: Competing fixed layers steal space from the content. For a landing page, protect the
                   product mechanism and one conversion.
   - Fix: Keep at most one persistent navigation aid. Use a first-viewport screenshot at 320px and
          1280px plus a three-second test with a stranger; the guard is: The primary content
          still fits at 320px and 200% zoom.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

21. **A Modal For A Lightweight Menu — A Landing Page**
   - Why it fails: A modal interrupts the task for a few links. For a landing page, protect the product
                   mechanism and one conversion.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: Focus and context are not trapped unnecessarily.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

22. **A Toast For Every Success — A Landing Page**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Change the underlying view and reserve live regions for status. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: The result is visible after the toast disappears.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

23. **Disabled Submit As The Only Validation — A Landing Page**
   - Why it fails: Users cannot discover what is wrong or recover. For a landing page, protect the
                   product mechanism and one conversion.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: Keyboard and screen-reader users get the same error detail.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

24. **Arbitrary Tailwind Values Everywhere — A Landing Page**
   - Why it fails: One-off values erode the token system and make themes brittle. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a first-viewport screenshot
          at 320px and 1280px plus a three-second test with a stranger; the guard is: A theme
          swap changes roles, not hundreds of classes.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

25. **Unlabeled Icon-Only Buttons — A Landing Page**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a landing page, protect the product mechanism and one
                   conversion.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a first-
          viewport screenshot at 320px and 1280px plus a three-second test with a stranger;
          the guard is: A screen reader says what the control does.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

26. **A Chart With A Rainbow And No Lightness Discipline — A Landing Page**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a landing page, protect
                   the product mechanism and one conversion.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: A grayscale print still reveals the trend.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

27. **A Table Forced Into Horizontal Scroll On Mobile — A Landing Page**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a first-viewport
          screenshot at 320px and 1280px plus a three-second test with a stranger; the guard
          is: The task can be completed at 320px.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

28. **Decorative Numbers With No Sequence — A Landing Page**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Use real values with units and sources or replace with a structural index. Use a first-
          viewport screenshot at 320px and 1280px plus a three-second test with a stranger;
          the guard is: A reader can tell what the numbers mean.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

29. **A Carousel That Hides The Primary Action — A Landing Page**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a landing
                   page, protect the product mechanism and one conversion.
   - Fix: Use a static, ordered presentation with one visible action. Use a first-viewport screenshot at
          320px and 1280px plus a three-second test with a stranger; the guard is: The action
          is present without waiting or guessing.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

30. **A Signature Copied From A Trend List — A Landing Page**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a landing page,
                   protect the product mechanism and one conversion.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a first-
          viewport screenshot at 320px and 1280px plus a three-second test with a stranger;
          the guard is: The swap test fails for a competitor.
   - Context intervention: let the product mechanism own the viewport and sequence proof beneath it.

## A Dashboard

For a dashboard, protect the top exception and the next safe action. The stress case that exposes lazy
defaults is a spike day with 10,000 rows and one stale value.

31. **Three Equal Feature Cards As The Whole Argument — A Dashboard**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   dashboard, protect the top exception and the next safe action.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: A reader
          can explain why one point follows another.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

32. **A Purple-To-Indigo Gradient Wash — A Dashboard**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a
                   dashboard, protect the top exception and the next safe action.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: Each hue
          has a named job in the brief.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

33. **Glassmorphism On Every Panel — A Dashboard**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Use opaque surfaces with one elevation language. Use a keyboard walk through the exception
          queue and a screenshot with real data; the guard is: Text remains legible over every
          approved background.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

34. **All-Caps Eyebrows Above Every Heading — A Dashboard**
   - Why it fails: Repeated caps add noise without adding information. For a dashboard, protect the top
                   exception and the next safe action.
   - Fix: Use the eyebrow only where it names a category or step. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: Removing it does not
          make a section unclear.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

35. **Middle-Dot Meta Strings Everywhere — A Dashboard**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a
                   dashboard, protect the top exception and the next safe action.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a keyboard
          walk through the exception queue and a screenshot with real data; the guard is: Each
          item answers a reader question.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

36. **An Arrow On Every Link — A Dashboard**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Reserve directional marks for navigation or a real next step. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: Inline text links
          read cleanly.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

37. **Typographic Polish As The Only Identity — A Dashboard**
   - Why it fails: Typography alone rarely creates specificity. For a dashboard, protect the top
                   exception and the next safe action.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a keyboard walk through
          the exception queue and a screenshot with real data; the guard is: The headline
          still makes sense read aloud without styling.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

38. **Emoji As Interface Icons — A Dashboard**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Use one accessible icon set with consistent labels. Use a keyboard walk through the exception
          queue and a screenshot with real data; the guard is: Every icon has a text
          alternative where needed.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

39. **Fade-Up On Every Section — A Dashboard**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Animate one meaningful transition and keep the rest static. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: Reduced motion leaves
          the reading path intact.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

40. **Hover Lift On Every Card — A Dashboard**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a
                   dashboard, protect the top exception and the next safe action.
   - Fix: Use hover feedback only on real controls and links. Use a keyboard walk through the exception
          queue and a screenshot with real data; the guard is: Pointer and keyboard behavior
          agree.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

41. **Invented 99.9% Proof — A Dashboard**
   - Why it fails: Unsupported precision destroys trust instantly. For a dashboard, protect the top
                   exception and the next safe action.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: A reviewer can find
          the denominator and source.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

42. **Placeholder Text Used As A Label — A Dashboard**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a dashboard, protect
                   the top exception and the next safe action.
   - Fix: Use a persistent label plus concise helper text. Use a keyboard walk through the exception
          queue and a screenshot with real data; the guard is: The field remains
          understandable when filled.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

43. **Color As The Only State Cue — A Dashboard**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   dashboard, protect the top exception and the next safe action.
   - Fix: Pair color with text, icon, shape, or position. Use a keyboard walk through the exception
          queue and a screenshot with real data; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

44. **Outline:None With No Replacement — A Dashboard**
   - Why it fails: It removes the keyboard user's location. For a dashboard, protect the top exception
                   and the next safe action.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: Tab reaches every
          control visibly.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

45. **Pure Black Dark Mode With Neon Glow — A Dashboard**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a dashboard, protect the
                   top exception and the next safe action.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: Body, muted, and
          disabled text all pass.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

46. **Five Shadow Recipes In One Page — A Dashboard**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a dashboard, protect the
                   top exception and the next safe action.
   - Fix: Define one or two elevation steps tied to real layers. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: A user can tell what
          is above what.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

47. **Three Font Families For No Reason — A Dashboard**
   - Why it fails: Extra faces add requests and dilute voice. For a dashboard, protect the top exception
                   and the next safe action.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: Each
          family has a specific job and fallback.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

48. **A Centered Hero With Two Buttons By Default — A Dashboard**
   - Why it fails: The default layout avoids deciding what the product actually does. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Let the product mechanism determine the first viewport. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: A stranger can name
          the product's job in three seconds.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

49. **Fake Browser Chrome As Decoration — A Dashboard**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a keyboard walk through
          the exception queue and a screenshot with real data; the guard is: The visual can be
          traced to a shipped or specified behavior.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

50. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Dashboard**
   - Why it fails: Competing fixed layers steal space from the content. For a dashboard, protect the top
                   exception and the next safe action.
   - Fix: Keep at most one persistent navigation aid. Use a keyboard walk through the exception queue
          and a screenshot with real data; the guard is: The primary content still fits at
          320px and 200% zoom.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

51. **A Modal For A Lightweight Menu — A Dashboard**
   - Why it fails: A modal interrupts the task for a few links. For a dashboard, protect the top
                   exception and the next safe action.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a keyboard walk through
          the exception queue and a screenshot with real data; the guard is: Focus and context
          are not trapped unnecessarily.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

52. **A Toast For Every Success — A Dashboard**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Change the underlying view and reserve live regions for status. Use a keyboard walk through
          the exception queue and a screenshot with real data; the guard is: The result is
          visible after the toast disappears.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

53. **Disabled Submit As The Only Validation — A Dashboard**
   - Why it fails: Users cannot discover what is wrong or recover. For a dashboard, protect the top
                   exception and the next safe action.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: Keyboard
          and screen-reader users get the same error detail.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

54. **Arbitrary Tailwind Values Everywhere — A Dashboard**
   - Why it fails: One-off values erode the token system and make themes brittle. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: A theme swap changes
          roles, not hundreds of classes.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

55. **Unlabeled Icon-Only Buttons — A Dashboard**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a dashboard, protect the top exception and the next
                   safe action.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: A screen
          reader says what the control does.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

56. **A Chart With A Rainbow And No Lightness Discipline — A Dashboard**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a dashboard, protect
                   the top exception and the next safe action.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a keyboard walk through
          the exception queue and a screenshot with real data; the guard is: A grayscale print
          still reveals the trend.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

57. **A Table Forced Into Horizontal Scroll On Mobile — A Dashboard**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: The task
          can be completed at 320px.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

58. **Decorative Numbers With No Sequence — A Dashboard**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a dashboard,
                   protect the top exception and the next safe action.
   - Fix: Use real values with units and sources or replace with a structural index. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: A reader
          can tell what the numbers mean.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

59. **A Carousel That Hides The Primary Action — A Dashboard**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a
                   dashboard, protect the top exception and the next safe action.
   - Fix: Use a static, ordered presentation with one visible action. Use a keyboard walk through the
          exception queue and a screenshot with real data; the guard is: The action is present
          without waiting or guessing.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

60. **A Signature Copied From A Trend List — A Dashboard**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a dashboard, protect
                   the top exception and the next safe action.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a keyboard walk
          through the exception queue and a screenshot with real data; the guard is: The swap
          test fails for a competitor.
   - Context intervention: keep the exception rail stable and let charts explain causes rather than
                           decorate the shell.

## A Documentation Article

For a documentation article, protect one narrow question and a working answer. The stress case that
exposes lazy defaults is a long code sample, multiple versions, and a missing prerequisite.

61. **Three Equal Feature Cards As The Whole Argument — A Documentation Article**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a task-completion
          walk with a first-time reader plus copy/paste of the example; the guard is: A reader
          can explain why one point follows another.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

62. **A Purple-To-Indigo Gradient Wash — A Documentation Article**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a task-completion
          walk with a first-time reader plus copy/paste of the example; the guard is: Each hue
          has a named job in the brief.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

63. **Glassmorphism On Every Panel — A Documentation Article**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Use opaque surfaces with one elevation language. Use a task-completion walk with a first-time
          reader plus copy/paste of the example; the guard is: Text remains legible over every
          approved background.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

64. **All-Caps Eyebrows Above Every Heading — A Documentation Article**
   - Why it fails: Repeated caps add noise without adding information. For a documentation article,
                   protect one narrow question and a working answer.
   - Fix: Use the eyebrow only where it names a category or step. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: Removing it does not
          make a section unclear.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

65. **Middle-Dot Meta Strings Everywhere — A Documentation Article**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a task-
          completion walk with a first-time reader plus copy/paste of the example; the guard
          is: Each item answers a reader question.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

66. **An Arrow On Every Link — A Documentation Article**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Reserve directional marks for navigation or a real next step. Use a task-completion walk with
          a first-time reader plus copy/paste of the example; the guard is: Inline text links
          read cleanly.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

67. **Typographic Polish As The Only Identity — A Documentation Article**
   - Why it fails: Typography alone rarely creates specificity. For a documentation article, protect one
                   narrow question and a working answer.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a task-completion walk
          with a first-time reader plus copy/paste of the example; the guard is: The headline
          still makes sense read aloud without styling.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

68. **Emoji As Interface Icons — A Documentation Article**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Use one accessible icon set with consistent labels. Use a task-completion walk with a first-
          time reader plus copy/paste of the example; the guard is: Every icon has a text
          alternative where needed.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

69. **Fade-Up On Every Section — A Documentation Article**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Animate one meaningful transition and keep the rest static. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: Reduced motion
          leaves the reading path intact.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

70. **Hover Lift On Every Card — A Documentation Article**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Use hover feedback only on real controls and links. Use a task-completion walk with a first-
          time reader plus copy/paste of the example; the guard is: Pointer and keyboard
          behavior agree.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

71. **Invented 99.9% Proof — A Documentation Article**
   - Why it fails: Unsupported precision destroys trust instantly. For a documentation article, protect
                   one narrow question and a working answer.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a task-completion walk with
          a first-time reader plus copy/paste of the example; the guard is: A reviewer can
          find the denominator and source.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

72. **Placeholder Text Used As A Label — A Documentation Article**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Use a persistent label plus concise helper text. Use a task-completion walk with a first-time
          reader plus copy/paste of the example; the guard is: The field remains
          understandable when filled.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

73. **Color As The Only State Cue — A Documentation Article**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Pair color with text, icon, shape, or position. Use a task-completion walk with a first-time
          reader plus copy/paste of the example; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

74. **Outline:None With No Replacement — A Documentation Article**
   - Why it fails: It removes the keyboard user's location. For a documentation article, protect one
                   narrow question and a working answer.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: Tab reaches every
          control visibly.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

75. **Pure Black Dark Mode With Neon Glow — A Documentation Article**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a documentation article,
                   protect one narrow question and a working answer.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: Body, muted, and
          disabled text all pass.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

76. **Five Shadow Recipes In One Page — A Documentation Article**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a documentation article,
                   protect one narrow question and a working answer.
   - Fix: Define one or two elevation steps tied to real layers. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: A user can tell what
          is above what.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

77. **Three Font Families For No Reason — A Documentation Article**
   - Why it fails: Extra faces add requests and dilute voice. For a documentation article, protect one
                   narrow question and a working answer.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a task-completion walk
          with a first-time reader plus copy/paste of the example; the guard is: Each family
          has a specific job and fallback.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

78. **A Centered Hero With Two Buttons By Default — A Documentation Article**
   - Why it fails: The default layout avoids deciding what the product actually does. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Let the product mechanism determine the first viewport. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: A stranger can name
          the product's job in three seconds.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

79. **Fake Browser Chrome As Decoration — A Documentation Article**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a task-completion walk
          with a first-time reader plus copy/paste of the example; the guard is: The visual
          can be traced to a shipped or specified behavior.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

80. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Documentation Article**
   - Why it fails: Competing fixed layers steal space from the content. For a documentation article,
                   protect one narrow question and a working answer.
   - Fix: Keep at most one persistent navigation aid. Use a task-completion walk with a first-time
          reader plus copy/paste of the example; the guard is: The primary content still fits
          at 320px and 200% zoom.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

81. **A Modal For A Lightweight Menu — A Documentation Article**
   - Why it fails: A modal interrupts the task for a few links. For a documentation article, protect one
                   narrow question and a working answer.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a task-completion walk
          with a first-time reader plus copy/paste of the example; the guard is: Focus and
          context are not trapped unnecessarily.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

82. **A Toast For Every Success — A Documentation Article**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Change the underlying view and reserve live regions for status. Use a task-completion walk
          with a first-time reader plus copy/paste of the example; the guard is: The result is
          visible after the toast disappears.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

83. **Disabled Submit As The Only Validation — A Documentation Article**
   - Why it fails: Users cannot discover what is wrong or recover. For a documentation article, protect
                   one narrow question and a working answer.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a task-
          completion walk with a first-time reader plus copy/paste of the example; the guard
          is: Keyboard and screen-reader users get the same error detail.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

84. **Arbitrary Tailwind Values Everywhere — A Documentation Article**
   - Why it fails: One-off values erode the token system and make themes brittle. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: A theme swap changes
          roles, not hundreds of classes.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

85. **Unlabeled Icon-Only Buttons — A Documentation Article**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a documentation article, protect one narrow question
                   and a working answer.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a task-
          completion walk with a first-time reader plus copy/paste of the example; the guard
          is: A screen reader says what the control does.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

86. **A Chart With A Rainbow And No Lightness Discipline — A Documentation Article**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a task-completion walk
          with a first-time reader plus copy/paste of the example; the guard is: A grayscale
          print still reveals the trend.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

87. **A Table Forced Into Horizontal Scroll On Mobile — A Documentation Article**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a task-completion
          walk with a first-time reader plus copy/paste of the example; the guard is: The task
          can be completed at 320px.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

88. **Decorative Numbers With No Sequence — A Documentation Article**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Use real values with units and sources or replace with a structural index. Use a task-
          completion walk with a first-time reader plus copy/paste of the example; the guard
          is: A reader can tell what the numbers mean.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

89. **A Carousel That Hides The Primary Action — A Documentation Article**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a
                   documentation article, protect one narrow question and a working
                   answer.
   - Fix: Use a static, ordered presentation with one visible action. Use a task-completion walk with a
          first-time reader plus copy/paste of the example; the guard is: The action is
          present without waiting or guessing.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

90. **A Signature Copied From A Trend List — A Documentation Article**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a documentation
                   article, protect one narrow question and a working answer.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a task-
          completion walk with a first-time reader plus copy/paste of the example; the guard
          is: The swap test fails for a competitor.
   - Context intervention: put the answer first, keep navigation persistent, and attach version and
                           prerequisite notes.

## A Pricing Table

For a pricing table, protect a defensible comparison and one decision. The stress case that exposes lazy
defaults is translated plan names, long feature labels, and a discounted annual price.

91. **Three Equal Feature Cards As The Whole Argument — A Pricing Table**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   pricing table, protect a defensible comparison and one decision.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a side-by-side read
          at 320px plus a contrast and alignment check; the guard is: A reader can explain why
          one point follows another.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

92. **A Purple-To-Indigo Gradient Wash — A Pricing Table**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a side-by-side read
          at 320px plus a contrast and alignment check; the guard is: Each hue has a named job
          in the brief.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

93. **Glassmorphism On Every Panel — A Pricing Table**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Use opaque surfaces with one elevation language. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: Text remains legible over every approved
          background.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

94. **All-Caps Eyebrows Above Every Heading — A Pricing Table**
   - Why it fails: Repeated caps add noise without adding information. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Use the eyebrow only where it names a category or step. Use a side-by-side read at 320px plus
          a contrast and alignment check; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

95. **Middle-Dot Meta Strings Everywhere — A Pricing Table**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a side-by-
          side read at 320px plus a contrast and alignment check; the guard is: Each item
          answers a reader question.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

96. **An Arrow On Every Link — A Pricing Table**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Reserve directional marks for navigation or a real next step. Use a side-by-side read at 320px
          plus a contrast and alignment check; the guard is: Inline text links read cleanly.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

97. **Typographic Polish As The Only Identity — A Pricing Table**
   - Why it fails: Typography alone rarely creates specificity. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a side-by-side read at
          320px plus a contrast and alignment check; the guard is: The headline still makes
          sense read aloud without styling.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

98. **Emoji As Interface Icons — A Pricing Table**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Use one accessible icon set with consistent labels. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

99. **Fade-Up On Every Section — A Pricing Table**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Animate one meaningful transition and keep the rest static. Use a side-by-side read at 320px
          plus a contrast and alignment check; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

100. **Hover Lift On Every Card — A Pricing Table**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Use hover feedback only on real controls and links. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

101. **Invented 99.9% Proof — A Pricing Table**
   - Why it fails: Unsupported precision destroys trust instantly. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a side-by-side read at 320px
          plus a contrast and alignment check; the guard is: A reviewer can find the
          denominator and source.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

102. **Placeholder Text Used As A Label — A Pricing Table**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Use a persistent label plus concise helper text. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: The field remains understandable when
          filled.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

103. **Color As The Only State Cue — A Pricing Table**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   pricing table, protect a defensible comparison and one decision.
   - Fix: Pair color with text, icon, shape, or position. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

104. **Outline:None With No Replacement — A Pricing Table**
   - Why it fails: It removes the keyboard user's location. For a pricing table, protect a defensible
                   comparison and one decision.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a side-by-side read at 320px
          plus a contrast and alignment check; the guard is: Tab reaches every control
          visibly.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

105. **Pure Black Dark Mode With Neon Glow — A Pricing Table**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

106. **Five Shadow Recipes In One Page — A Pricing Table**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a pricing table, protect
                   a defensible comparison and one decision.
   - Fix: Define one or two elevation steps tied to real layers. Use a side-by-side read at 320px plus a
          contrast and alignment check; the guard is: A user can tell what is above what.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

107. **Three Font Families For No Reason — A Pricing Table**
   - Why it fails: Extra faces add requests and dilute voice. For a pricing table, protect a defensible
                   comparison and one decision.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a side-by-side read at
          320px plus a contrast and alignment check; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

108. **A Centered Hero With Two Buttons By Default — A Pricing Table**
   - Why it fails: The default layout avoids deciding what the product actually does. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Let the product mechanism determine the first viewport. Use a side-by-side read at 320px plus
          a contrast and alignment check; the guard is: A stranger can name the product's job
          in three seconds.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

109. **Fake Browser Chrome As Decoration — A Pricing Table**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a side-by-side read at
          320px plus a contrast and alignment check; the guard is: The visual can be traced to
          a shipped or specified behavior.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

110. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Pricing Table**
   - Why it fails: Competing fixed layers steal space from the content. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Keep at most one persistent navigation aid. Use a side-by-side read at 320px plus a contrast
          and alignment check; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

111. **A Modal For A Lightweight Menu — A Pricing Table**
   - Why it fails: A modal interrupts the task for a few links. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a side-by-side read at
          320px plus a contrast and alignment check; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

112. **A Toast For Every Success — A Pricing Table**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Change the underlying view and reserve live regions for status. Use a side-by-side read at
          320px plus a contrast and alignment check; the guard is: The result is visible after
          the toast disappears.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

113. **Disabled Submit As The Only Validation — A Pricing Table**
   - Why it fails: Users cannot discover what is wrong or recover. For a pricing table, protect a
                   defensible comparison and one decision.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a side-by-side
          read at 320px plus a contrast and alignment check; the guard is: Keyboard and
          screen-reader users get the same error detail.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

114. **Arbitrary Tailwind Values Everywhere — A Pricing Table**
   - Why it fails: One-off values erode the token system and make themes brittle. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a side-by-side read at 320px
          plus a contrast and alignment check; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

115. **Unlabeled Icon-Only Buttons — A Pricing Table**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a pricing table, protect a defensible comparison and
                   one decision.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a side-by-side
          read at 320px plus a contrast and alignment check; the guard is: A screen reader
          says what the control does.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

116. **A Chart With A Rainbow And No Lightness Discipline — A Pricing Table**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a side-by-side read at
          320px plus a contrast and alignment check; the guard is: A grayscale print still
          reveals the trend.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

117. **A Table Forced Into Horizontal Scroll On Mobile — A Pricing Table**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a side-by-side read
          at 320px plus a contrast and alignment check; the guard is: The task can be
          completed at 320px.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

118. **Decorative Numbers With No Sequence — A Pricing Table**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Use real values with units and sources or replace with a structural index. Use a side-by-side
          read at 320px plus a contrast and alignment check; the guard is: A reader can tell
          what the numbers mean.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

119. **A Carousel That Hides The Primary Action — A Pricing Table**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a pricing
                   table, protect a defensible comparison and one decision.
   - Fix: Use a static, ordered presentation with one visible action. Use a side-by-side read at 320px
          plus a contrast and alignment check; the guard is: The action is present without
          waiting or guessing.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

120. **A Signature Copied From A Trend List — A Pricing Table**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a pricing table,
                   protect a defensible comparison and one decision.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a side-by-side
          read at 320px plus a contrast and alignment check; the guard is: The swap test fails
          for a competitor.
   - Context intervention: align plan attributes in rows, mark the recommended plan without color alone,
                           and keep totals visible.

## An Onboarding Flow

For an onboarding flow, protect one meaningful first success. The stress case that exposes lazy defaults
is an interrupted session, invalid import, and a skipped permission.

121. **Three Equal Feature Cards As The Whole Argument — An Onboarding Flow**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: A reader can explain why
          one point follows another.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

122. **A Purple-To-Indigo Gradient Wash — An Onboarding Flow**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: Each hue has a named job in
          the brief.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

123. **Glassmorphism On Every Panel — An Onboarding Flow**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Use opaque surfaces with one elevation language. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: Text remains legible over every approved
          background.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

124. **All-Caps Eyebrows Above Every Heading — An Onboarding Flow**
   - Why it fails: Repeated caps add noise without adding information. For an onboarding flow, protect
                   one meaningful first success.
   - Fix: Use the eyebrow only where it names a category or step. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: Removing it does not make a section unclear.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

125. **Middle-Dot Meta Strings Everywhere — An Onboarding Flow**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a fresh-
          account walkthrough plus a resume-from-error test; the guard is: Each item answers a
          reader question.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

126. **An Arrow On Every Link — An Onboarding Flow**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Reserve directional marks for navigation or a real next step. Use a fresh-account walkthrough
          plus a resume-from-error test; the guard is: Inline text links read cleanly.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

127. **Typographic Polish As The Only Identity — An Onboarding Flow**
   - Why it fails: Typography alone rarely creates specificity. For an onboarding flow, protect one
                   meaningful first success.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: The headline still makes
          sense read aloud without styling.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

128. **Emoji As Interface Icons — An Onboarding Flow**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Use one accessible icon set with consistent labels. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

129. **Fade-Up On Every Section — An Onboarding Flow**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Animate one meaningful transition and keep the rest static. Use a fresh-account walkthrough
          plus a resume-from-error test; the guard is: Reduced motion leaves the reading path
          intact.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

130. **Hover Lift On Every Card — An Onboarding Flow**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Use hover feedback only on real controls and links. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

131. **Invented 99.9% Proof — An Onboarding Flow**
   - Why it fails: Unsupported precision destroys trust instantly. For an onboarding flow, protect one
                   meaningful first success.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a fresh-account walkthrough
          plus a resume-from-error test; the guard is: A reviewer can find the denominator and
          source.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

132. **Placeholder Text Used As A Label — An Onboarding Flow**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For an onboarding flow,
                   protect one meaningful first success.
   - Fix: Use a persistent label plus concise helper text. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: The field remains understandable when filled.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

133. **Color As The Only State Cue — An Onboarding Flow**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Pair color with text, icon, shape, or position. Use a fresh-account walkthrough plus a resume-
          from-error test; the guard is: A grayscale screenshot still communicates state.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

134. **Outline:None With No Replacement — An Onboarding Flow**
   - Why it fails: It removes the keyboard user's location. For an onboarding flow, protect one
                   meaningful first success.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a fresh-account walkthrough
          plus a resume-from-error test; the guard is: Tab reaches every control visibly.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

135. **Pure Black Dark Mode With Neon Glow — An Onboarding Flow**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For an onboarding flow,
                   protect one meaningful first success.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

136. **Five Shadow Recipes In One Page — An Onboarding Flow**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For an onboarding flow,
                   protect one meaningful first success.
   - Fix: Define one or two elevation steps tied to real layers. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: A user can tell what is above what.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

137. **Three Font Families For No Reason — An Onboarding Flow**
   - Why it fails: Extra faces add requests and dilute voice. For an onboarding flow, protect one
                   meaningful first success.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

138. **A Centered Hero With Two Buttons By Default — An Onboarding Flow**
   - Why it fails: The default layout avoids deciding what the product actually does. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Let the product mechanism determine the first viewport. Use a fresh-account walkthrough plus a
          resume-from-error test; the guard is: A stranger can name the product's job in three
          seconds.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

139. **Fake Browser Chrome As Decoration — An Onboarding Flow**
   - Why it fails: It presents an illustration as evidence without a real artifact. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: The visual can be traced to
          a shipped or specified behavior.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

140. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — An Onboarding Flow**
   - Why it fails: Competing fixed layers steal space from the content. For an onboarding flow, protect
                   one meaningful first success.
   - Fix: Keep at most one persistent navigation aid. Use a fresh-account walkthrough plus a resume-
          from-error test; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

141. **A Modal For A Lightweight Menu — An Onboarding Flow**
   - Why it fails: A modal interrupts the task for a few links. For an onboarding flow, protect one
                   meaningful first success.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

142. **A Toast For Every Success — An Onboarding Flow**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Change the underlying view and reserve live regions for status. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: The result is visible after
          the toast disappears.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

143. **Disabled Submit As The Only Validation — An Onboarding Flow**
   - Why it fails: Users cannot discover what is wrong or recover. For an onboarding flow, protect one
                   meaningful first success.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: Keyboard and screen-reader
          users get the same error detail.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

144. **Arbitrary Tailwind Values Everywhere — An Onboarding Flow**
   - Why it fails: One-off values erode the token system and make themes brittle. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a fresh-account walkthrough
          plus a resume-from-error test; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

145. **Unlabeled Icon-Only Buttons — An Onboarding Flow**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For an onboarding flow, protect one meaningful first
                   success.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: A screen reader says what
          the control does.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

146. **A Chart With A Rainbow And No Lightness Discipline — An Onboarding Flow**
   - Why it fails: Many hues without an ordering cue make comparison harder. For an onboarding flow,
                   protect one meaningful first success.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: A grayscale print still
          reveals the trend.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

147. **A Table Forced Into Horizontal Scroll On Mobile — An Onboarding Flow**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: The task can be completed
          at 320px.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

148. **Decorative Numbers With No Sequence — An Onboarding Flow**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For an onboarding
                   flow, protect one meaningful first success.
   - Fix: Use real values with units and sources or replace with a structural index. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: A reader can tell what the
          numbers mean.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

149. **A Carousel That Hides The Primary Action — An Onboarding Flow**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For an
                   onboarding flow, protect one meaningful first success.
   - Fix: Use a static, ordered presentation with one visible action. Use a fresh-account walkthrough
          plus a resume-from-error test; the guard is: The action is present without waiting
          or guessing.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

150. **A Signature Copied From A Trend List — An Onboarding Flow**
   - Why it fails: A borrowed signature makes the work generic despite polish. For an onboarding flow,
                   protect one meaningful first success.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a fresh-account
          walkthrough plus a resume-from-error test; the guard is: The swap test fails for a
          competitor.
   - Context intervention: show progress, preserve input, and offer a real skip or sample path.

## A Settings Screen

For a settings screen, protect a safe change and its consequence. The stress case that exposes lazy
defaults is unsaved changes, a destructive toggle, and a long permission label.

151. **Three Equal Feature Cards As The Whole Argument — A Settings Screen**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   settings screen, protect a safe change and its consequence.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: A reader can explain
          why one point follows another.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

152. **A Purple-To-Indigo Gradient Wash — A Settings Screen**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: Each hue has a named
          job in the brief.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

153. **Glassmorphism On Every Panel — A Settings Screen**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Use opaque surfaces with one elevation language. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: Text remains legible over every approved
          background.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

154. **All-Caps Eyebrows Above Every Heading — A Settings Screen**
   - Why it fails: Repeated caps add noise without adding information. For a settings screen, protect a
                   safe change and its consequence.
   - Fix: Use the eyebrow only where it names a category or step. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: Removing it does not make a section unclear.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

155. **Middle-Dot Meta Strings Everywhere — A Settings Screen**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a
          save/cancel keyboard walk plus a screen-reader spot-check; the guard is: Each item
          answers a reader question.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

156. **An Arrow On Every Link — A Settings Screen**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Reserve directional marks for navigation or a real next step. Use a save/cancel keyboard walk
          plus a screen-reader spot-check; the guard is: Inline text links read cleanly.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

157. **Typographic Polish As The Only Identity — A Settings Screen**
   - Why it fails: Typography alone rarely creates specificity. For a settings screen, protect a safe
                   change and its consequence.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a save/cancel keyboard
          walk plus a screen-reader spot-check; the guard is: The headline still makes sense
          read aloud without styling.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

158. **Emoji As Interface Icons — A Settings Screen**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Use one accessible icon set with consistent labels. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

159. **Fade-Up On Every Section — A Settings Screen**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Animate one meaningful transition and keep the rest static. Use a save/cancel keyboard walk
          plus a screen-reader spot-check; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

160. **Hover Lift On Every Card — A Settings Screen**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a
                   settings screen, protect a safe change and its consequence.
   - Fix: Use hover feedback only on real controls and links. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

161. **Invented 99.9% Proof — A Settings Screen**
   - Why it fails: Unsupported precision destroys trust instantly. For a settings screen, protect a safe
                   change and its consequence.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a save/cancel keyboard walk
          plus a screen-reader spot-check; the guard is: A reviewer can find the denominator
          and source.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

162. **Placeholder Text Used As A Label — A Settings Screen**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a settings screen,
                   protect a safe change and its consequence.
   - Fix: Use a persistent label plus concise helper text. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: The field remains understandable when
          filled.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

163. **Color As The Only State Cue — A Settings Screen**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   settings screen, protect a safe change and its consequence.
   - Fix: Pair color with text, icon, shape, or position. Use a save/cancel keyboard walk plus a screen-
          reader spot-check; the guard is: A grayscale screenshot still communicates state.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

164. **Outline:None With No Replacement — A Settings Screen**
   - Why it fails: It removes the keyboard user's location. For a settings screen, protect a safe change
                   and its consequence.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a save/cancel keyboard walk
          plus a screen-reader spot-check; the guard is: Tab reaches every control visibly.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

165. **Pure Black Dark Mode With Neon Glow — A Settings Screen**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a settings screen, protect
                   a safe change and its consequence.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

166. **Five Shadow Recipes In One Page — A Settings Screen**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a settings screen,
                   protect a safe change and its consequence.
   - Fix: Define one or two elevation steps tied to real layers. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: A user can tell what is above what.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

167. **Three Font Families For No Reason — A Settings Screen**
   - Why it fails: Extra faces add requests and dilute voice. For a settings screen, protect a safe
                   change and its consequence.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a save/cancel keyboard
          walk plus a screen-reader spot-check; the guard is: Each family has a specific job
          and fallback.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

168. **A Centered Hero With Two Buttons By Default — A Settings Screen**
   - Why it fails: The default layout avoids deciding what the product actually does. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Let the product mechanism determine the first viewport. Use a save/cancel keyboard walk plus a
          screen-reader spot-check; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

169. **Fake Browser Chrome As Decoration — A Settings Screen**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a save/cancel keyboard
          walk plus a screen-reader spot-check; the guard is: The visual can be traced to a
          shipped or specified behavior.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

170. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Settings Screen**
   - Why it fails: Competing fixed layers steal space from the content. For a settings screen, protect a
                   safe change and its consequence.
   - Fix: Keep at most one persistent navigation aid. Use a save/cancel keyboard walk plus a screen-
          reader spot-check; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

171. **A Modal For A Lightweight Menu — A Settings Screen**
   - Why it fails: A modal interrupts the task for a few links. For a settings screen, protect a safe
                   change and its consequence.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a save/cancel keyboard
          walk plus a screen-reader spot-check; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

172. **A Toast For Every Success — A Settings Screen**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Change the underlying view and reserve live regions for status. Use a save/cancel keyboard
          walk plus a screen-reader spot-check; the guard is: The result is visible after the
          toast disappears.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

173. **Disabled Submit As The Only Validation — A Settings Screen**
   - Why it fails: Users cannot discover what is wrong or recover. For a settings screen, protect a safe
                   change and its consequence.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: Keyboard and screen-
          reader users get the same error detail.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

174. **Arbitrary Tailwind Values Everywhere — A Settings Screen**
   - Why it fails: One-off values erode the token system and make themes brittle. For a settings screen,
                   protect a safe change and its consequence.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a save/cancel keyboard walk
          plus a screen-reader spot-check; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

175. **Unlabeled Icon-Only Buttons — A Settings Screen**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a settings screen, protect a safe change and its
                   consequence.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: A screen reader says
          what the control does.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

176. **A Chart With A Rainbow And No Lightness Discipline — A Settings Screen**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a settings screen,
                   protect a safe change and its consequence.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a save/cancel keyboard
          walk plus a screen-reader spot-check; the guard is: A grayscale print still reveals
          the trend.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

177. **A Table Forced Into Horizontal Scroll On Mobile — A Settings Screen**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: The task can be
          completed at 320px.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

178. **Decorative Numbers With No Sequence — A Settings Screen**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Use real values with units and sources or replace with a structural index. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: A reader can tell what
          the numbers mean.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

179. **A Carousel That Hides The Primary Action — A Settings Screen**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a settings
                   screen, protect a safe change and its consequence.
   - Fix: Use a static, ordered presentation with one visible action. Use a save/cancel keyboard walk
          plus a screen-reader spot-check; the guard is: The action is present without waiting
          or guessing.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

180. **A Signature Copied From A Trend List — A Settings Screen**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a settings screen,
                   protect a safe change and its consequence.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a save/cancel
          keyboard walk plus a screen-reader spot-check; the guard is: The swap test fails for
          a competitor.
   - Context intervention: group by task, name the consequence in copy, and make unsaved state visible.

## A Checkout

For a checkout, protect the exact purchase and a recoverable payment. The stress case that exposes lazy
defaults is a declined card, a changed shipping estimate, and a long address.

181. **Three Equal Feature Cards As The Whole Argument — A Checkout**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   checkout, protect the exact purchase and a recoverable payment.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: A reader can
          explain why one point follows another.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

182. **A Purple-To-Indigo Gradient Wash — A Checkout**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: Each hue has a
          named job in the brief.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

183. **Glassmorphism On Every Panel — A Checkout**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Use opaque surfaces with one elevation language. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: Text remains legible over every
          approved background.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

184. **All-Caps Eyebrows Above Every Heading — A Checkout**
   - Why it fails: Repeated caps add noise without adding information. For a checkout, protect the exact
                   purchase and a recoverable payment.
   - Fix: Use the eyebrow only where it names a category or step. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

185. **Middle-Dot Meta Strings Everywhere — A Checkout**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a
                   checkout, protect the exact purchase and a recoverable payment.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use an end-to-
          end purchase with failed payment and a 320px screenshot; the guard is: Each item
          answers a reader question.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

186. **An Arrow On Every Link — A Checkout**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Reserve directional marks for navigation or a real next step. Use an end-to-end purchase with
          failed payment and a 320px screenshot; the guard is: Inline text links read cleanly.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

187. **Typographic Polish As The Only Identity — A Checkout**
   - Why it fails: Typography alone rarely creates specificity. For a checkout, protect the exact
                   purchase and a recoverable payment.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use an end-to-end purchase
          with failed payment and a 320px screenshot; the guard is: The headline still makes
          sense read aloud without styling.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

188. **Emoji As Interface Icons — A Checkout**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Use one accessible icon set with consistent labels. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: Every icon has a text alternative
          where needed.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

189. **Fade-Up On Every Section — A Checkout**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Animate one meaningful transition and keep the rest static. Use an end-to-end purchase with
          failed payment and a 320px screenshot; the guard is: Reduced motion leaves the
          reading path intact.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

190. **Hover Lift On Every Card — A Checkout**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a
                   checkout, protect the exact purchase and a recoverable payment.
   - Fix: Use hover feedback only on real controls and links. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

191. **Invented 99.9% Proof — A Checkout**
   - Why it fails: Unsupported precision destroys trust instantly. For a checkout, protect the exact
                   purchase and a recoverable payment.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use an end-to-end purchase with
          failed payment and a 320px screenshot; the guard is: A reviewer can find the
          denominator and source.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

192. **Placeholder Text Used As A Label — A Checkout**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a checkout, protect
                   the exact purchase and a recoverable payment.
   - Fix: Use a persistent label plus concise helper text. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: The field remains understandable when
          filled.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

193. **Color As The Only State Cue — A Checkout**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   checkout, protect the exact purchase and a recoverable payment.
   - Fix: Pair color with text, icon, shape, or position. Use an end-to-end purchase with failed payment
          and a 320px screenshot; the guard is: A grayscale screenshot still communicates
          state.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

194. **Outline:None With No Replacement — A Checkout**
   - Why it fails: It removes the keyboard user's location. For a checkout, protect the exact purchase
                   and a recoverable payment.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use an end-to-end purchase with
          failed payment and a 320px screenshot; the guard is: Tab reaches every control
          visibly.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

195. **Pure Black Dark Mode With Neon Glow — A Checkout**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a checkout, protect the
                   exact purchase and a recoverable payment.
   - Fix: Re-derive surfaces and accents with measured contrast. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: Body, muted, and disabled text all
          pass.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

196. **Five Shadow Recipes In One Page — A Checkout**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a checkout, protect the
                   exact purchase and a recoverable payment.
   - Fix: Define one or two elevation steps tied to real layers. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: A user can tell what is above what.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

197. **Three Font Families For No Reason — A Checkout**
   - Why it fails: Extra faces add requests and dilute voice. For a checkout, protect the exact purchase
                   and a recoverable payment.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use an end-to-end purchase
          with failed payment and a 320px screenshot; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

198. **A Centered Hero With Two Buttons By Default — A Checkout**
   - Why it fails: The default layout avoids deciding what the product actually does. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Let the product mechanism determine the first viewport. Use an end-to-end purchase with failed
          payment and a 320px screenshot; the guard is: A stranger can name the product's job
          in three seconds.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

199. **Fake Browser Chrome As Decoration — A Checkout**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use an end-to-end purchase
          with failed payment and a 320px screenshot; the guard is: The visual can be traced
          to a shipped or specified behavior.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

200. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Checkout**
   - Why it fails: Competing fixed layers steal space from the content. For a checkout, protect the
                   exact purchase and a recoverable payment.
   - Fix: Keep at most one persistent navigation aid. Use an end-to-end purchase with failed payment and
          a 320px screenshot; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

201. **A Modal For A Lightweight Menu — A Checkout**
   - Why it fails: A modal interrupts the task for a few links. For a checkout, protect the exact
                   purchase and a recoverable payment.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use an end-to-end purchase
          with failed payment and a 320px screenshot; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

202. **A Toast For Every Success — A Checkout**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Change the underlying view and reserve live regions for status. Use an end-to-end purchase
          with failed payment and a 320px screenshot; the guard is: The result is visible
          after the toast disappears.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

203. **Disabled Submit As The Only Validation — A Checkout**
   - Why it fails: Users cannot discover what is wrong or recover. For a checkout, protect the exact
                   purchase and a recoverable payment.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: Keyboard and
          screen-reader users get the same error detail.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

204. **Arbitrary Tailwind Values Everywhere — A Checkout**
   - Why it fails: One-off values erode the token system and make themes brittle. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use an end-to-end purchase with
          failed payment and a 320px screenshot; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

205. **Unlabeled Icon-Only Buttons — A Checkout**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a checkout, protect the exact purchase and a
                   recoverable payment.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: A screen reader
          says what the control does.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

206. **A Chart With A Rainbow And No Lightness Discipline — A Checkout**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a checkout, protect the
                   exact purchase and a recoverable payment.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use an end-to-end purchase
          with failed payment and a 320px screenshot; the guard is: A grayscale print still
          reveals the trend.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

207. **A Table Forced Into Horizontal Scroll On Mobile — A Checkout**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: The task can be
          completed at 320px.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

208. **Decorative Numbers With No Sequence — A Checkout**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Use real values with units and sources or replace with a structural index. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: A reader can tell
          what the numbers mean.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

209. **A Carousel That Hides The Primary Action — A Checkout**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a checkout,
                   protect the exact purchase and a recoverable payment.
   - Fix: Use a static, ordered presentation with one visible action. Use an end-to-end purchase with
          failed payment and a 320px screenshot; the guard is: The action is present without
          waiting or guessing.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

210. **A Signature Copied From A Trend List — A Checkout**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a checkout, protect
                   the exact purchase and a recoverable payment.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use an end-to-end
          purchase with failed payment and a 320px screenshot; the guard is: The swap test
          fails for a competitor.
   - Context intervention: keep the order summary persistent, explain each error inline, and preserve
                           entered data.

## A Search Results View

For a search results view, protect the best next result and why it matched. The stress case that exposes
lazy defaults is zero results, 10,000 results, and a 120-character title.

211. **Three Equal Feature Cards As The Whole Argument — A Search Results View**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   search results view, protect the best next result and why it
                   matched.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a query log plus
          screenshots for zero, one, and many results; the guard is: A reader can explain why
          one point follows another.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

212. **A Purple-To-Indigo Gradient Wash — A Search Results View**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a query log plus
          screenshots for zero, one, and many results; the guard is: Each hue has a named job
          in the brief.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

213. **Glassmorphism On Every Panel — A Search Results View**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Use opaque surfaces with one elevation language. Use a query log plus screenshots for zero,
          one, and many results; the guard is: Text remains legible over every approved
          background.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

214. **All-Caps Eyebrows Above Every Heading — A Search Results View**
   - Why it fails: Repeated caps add noise without adding information. For a search results view,
                   protect the best next result and why it matched.
   - Fix: Use the eyebrow only where it names a category or step. Use a query log plus screenshots for
          zero, one, and many results; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

215. **Middle-Dot Meta Strings Everywhere — A Search Results View**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a query log
          plus screenshots for zero, one, and many results; the guard is: Each item answers a
          reader question.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

216. **An Arrow On Every Link — A Search Results View**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Reserve directional marks for navigation or a real next step. Use a query log plus screenshots
          for zero, one, and many results; the guard is: Inline text links read cleanly.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

217. **Typographic Polish As The Only Identity — A Search Results View**
   - Why it fails: Typography alone rarely creates specificity. For a search results view, protect the
                   best next result and why it matched.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a query log plus
          screenshots for zero, one, and many results; the guard is: The headline still makes
          sense read aloud without styling.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

218. **Emoji As Interface Icons — A Search Results View**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Use one accessible icon set with consistent labels. Use a query log plus screenshots for zero,
          one, and many results; the guard is: Every icon has a text alternative where needed.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

219. **Fade-Up On Every Section — A Search Results View**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Animate one meaningful transition and keep the rest static. Use a query log plus screenshots
          for zero, one, and many results; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

220. **Hover Lift On Every Card — A Search Results View**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Use hover feedback only on real controls and links. Use a query log plus screenshots for zero,
          one, and many results; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

221. **Invented 99.9% Proof — A Search Results View**
   - Why it fails: Unsupported precision destroys trust instantly. For a search results view, protect
                   the best next result and why it matched.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a query log plus screenshots
          for zero, one, and many results; the guard is: A reviewer can find the denominator
          and source.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

222. **Placeholder Text Used As A Label — A Search Results View**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Use a persistent label plus concise helper text. Use a query log plus screenshots for zero,
          one, and many results; the guard is: The field remains understandable when filled.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

223. **Color As The Only State Cue — A Search Results View**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   search results view, protect the best next result and why it
                   matched.
   - Fix: Pair color with text, icon, shape, or position. Use a query log plus screenshots for zero,
          one, and many results; the guard is: A grayscale screenshot still communicates
          state.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

224. **Outline:None With No Replacement — A Search Results View**
   - Why it fails: It removes the keyboard user's location. For a search results view, protect the best
                   next result and why it matched.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a query log plus screenshots
          for zero, one, and many results; the guard is: Tab reaches every control visibly.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

225. **Pure Black Dark Mode With Neon Glow — A Search Results View**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a search results view,
                   protect the best next result and why it matched.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a query log plus screenshots for
          zero, one, and many results; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

226. **Five Shadow Recipes In One Page — A Search Results View**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a search results view,
                   protect the best next result and why it matched.
   - Fix: Define one or two elevation steps tied to real layers. Use a query log plus screenshots for
          zero, one, and many results; the guard is: A user can tell what is above what.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

227. **Three Font Families For No Reason — A Search Results View**
   - Why it fails: Extra faces add requests and dilute voice. For a search results view, protect the
                   best next result and why it matched.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a query log plus
          screenshots for zero, one, and many results; the guard is: Each family has a
          specific job and fallback.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

228. **A Centered Hero With Two Buttons By Default — A Search Results View**
   - Why it fails: The default layout avoids deciding what the product actually does. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Let the product mechanism determine the first viewport. Use a query log plus screenshots for
          zero, one, and many results; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

229. **Fake Browser Chrome As Decoration — A Search Results View**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a query log plus
          screenshots for zero, one, and many results; the guard is: The visual can be traced
          to a shipped or specified behavior.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

230. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Search Results View**
   - Why it fails: Competing fixed layers steal space from the content. For a search results view,
                   protect the best next result and why it matched.
   - Fix: Keep at most one persistent navigation aid. Use a query log plus screenshots for zero, one,
          and many results; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

231. **A Modal For A Lightweight Menu — A Search Results View**
   - Why it fails: A modal interrupts the task for a few links. For a search results view, protect the
                   best next result and why it matched.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a query log plus
          screenshots for zero, one, and many results; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

232. **A Toast For Every Success — A Search Results View**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Change the underlying view and reserve live regions for status. Use a query log plus
          screenshots for zero, one, and many results; the guard is: The result is visible
          after the toast disappears.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

233. **Disabled Submit As The Only Validation — A Search Results View**
   - Why it fails: Users cannot discover what is wrong or recover. For a search results view, protect
                   the best next result and why it matched.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a query log plus
          screenshots for zero, one, and many results; the guard is: Keyboard and screen-
          reader users get the same error detail.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

234. **Arbitrary Tailwind Values Everywhere — A Search Results View**
   - Why it fails: One-off values erode the token system and make themes brittle. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a query log plus screenshots
          for zero, one, and many results; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

235. **Unlabeled Icon-Only Buttons — A Search Results View**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a search results view, protect the best next result and
                   why it matched.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a query log
          plus screenshots for zero, one, and many results; the guard is: A screen reader says
          what the control does.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

236. **A Chart With A Rainbow And No Lightness Discipline — A Search Results View**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a search results view,
                   protect the best next result and why it matched.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a query log plus
          screenshots for zero, one, and many results; the guard is: A grayscale print still
          reveals the trend.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

237. **A Table Forced Into Horizontal Scroll On Mobile — A Search Results View**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a query log plus
          screenshots for zero, one, and many results; the guard is: The task can be completed
          at 320px.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

238. **Decorative Numbers With No Sequence — A Search Results View**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Use real values with units and sources or replace with a structural index. Use a query log
          plus screenshots for zero, one, and many results; the guard is: A reader can tell
          what the numbers mean.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

239. **A Carousel That Hides The Primary Action — A Search Results View**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a search
                   results view, protect the best next result and why it matched.
   - Fix: Use a static, ordered presentation with one visible action. Use a query log plus screenshots
          for zero, one, and many results; the guard is: The action is present without waiting
          or guessing.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

240. **A Signature Copied From A Trend List — A Search Results View**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a search results
                   view, protect the best next result and why it matched.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a query log
          plus screenshots for zero, one, and many results; the guard is: The swap test fails
          for a competitor.
   - Context intervention: show the query, facets, and match reason; cap metadata and keep result
                           actions stable.

## A Mobile Drawer

For a mobile drawer, protect one temporary task and a clear exit. The stress case that exposes lazy
defaults is a tall keyboard, a long menu, and a background scroll.

241. **Three Equal Feature Cards As The Whole Argument — A Mobile Drawer**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   mobile drawer, protect one temporary task and a clear exit.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a 320px touch walk
          with Escape, focus return, and reduced motion enabled; the guard is: A reader can
          explain why one point follows another.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

242. **A Purple-To-Indigo Gradient Wash — A Mobile Drawer**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a 320px touch walk
          with Escape, focus return, and reduced motion enabled; the guard is: Each hue has a
          named job in the brief.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

243. **Glassmorphism On Every Panel — A Mobile Drawer**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Use opaque surfaces with one elevation language. Use a 320px touch walk with Escape, focus
          return, and reduced motion enabled; the guard is: Text remains legible over every
          approved background.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

244. **All-Caps Eyebrows Above Every Heading — A Mobile Drawer**
   - Why it fails: Repeated caps add noise without adding information. For a mobile drawer, protect one
                   temporary task and a clear exit.
   - Fix: Use the eyebrow only where it names a category or step. Use a 320px touch walk with Escape,
          focus return, and reduced motion enabled; the guard is: Removing it does not make a
          section unclear.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

245. **Middle-Dot Meta Strings Everywhere — A Mobile Drawer**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a 320px
          touch walk with Escape, focus return, and reduced motion enabled; the guard is: Each
          item answers a reader question.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

246. **An Arrow On Every Link — A Mobile Drawer**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Reserve directional marks for navigation or a real next step. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: Inline text links
          read cleanly.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

247. **Typographic Polish As The Only Identity — A Mobile Drawer**
   - Why it fails: Typography alone rarely creates specificity. For a mobile drawer, protect one
                   temporary task and a clear exit.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: The headline still
          makes sense read aloud without styling.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

248. **Emoji As Interface Icons — A Mobile Drawer**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Use one accessible icon set with consistent labels. Use a 320px touch walk with Escape, focus
          return, and reduced motion enabled; the guard is: Every icon has a text alternative
          where needed.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

249. **Fade-Up On Every Section — A Mobile Drawer**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Animate one meaningful transition and keep the rest static. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: Reduced motion
          leaves the reading path intact.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

250. **Hover Lift On Every Card — A Mobile Drawer**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Use hover feedback only on real controls and links. Use a 320px touch walk with Escape, focus
          return, and reduced motion enabled; the guard is: Pointer and keyboard behavior
          agree.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

251. **Invented 99.9% Proof — A Mobile Drawer**
   - Why it fails: Unsupported precision destroys trust instantly. For a mobile drawer, protect one
                   temporary task and a clear exit.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: A reviewer can find
          the denominator and source.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

252. **Placeholder Text Used As A Label — A Mobile Drawer**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Use a persistent label plus concise helper text. Use a 320px touch walk with Escape, focus
          return, and reduced motion enabled; the guard is: The field remains understandable
          when filled.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

253. **Color As The Only State Cue — A Mobile Drawer**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   mobile drawer, protect one temporary task and a clear exit.
   - Fix: Pair color with text, icon, shape, or position. Use a 320px touch walk with Escape, focus
          return, and reduced motion enabled; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

254. **Outline:None With No Replacement — A Mobile Drawer**
   - Why it fails: It removes the keyboard user's location. For a mobile drawer, protect one temporary
                   task and a clear exit.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a 320px touch walk with Escape,
          focus return, and reduced motion enabled; the guard is: Tab reaches every control
          visibly.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

255. **Pure Black Dark Mode With Neon Glow — A Mobile Drawer**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a mobile drawer, protect
                   one temporary task and a clear exit.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a 320px touch walk with Escape,
          focus return, and reduced motion enabled; the guard is: Body, muted, and disabled
          text all pass.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

256. **Five Shadow Recipes In One Page — A Mobile Drawer**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a mobile drawer, protect
                   one temporary task and a clear exit.
   - Fix: Define one or two elevation steps tied to real layers. Use a 320px touch walk with Escape,
          focus return, and reduced motion enabled; the guard is: A user can tell what is
          above what.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

257. **Three Font Families For No Reason — A Mobile Drawer**
   - Why it fails: Extra faces add requests and dilute voice. For a mobile drawer, protect one temporary
                   task and a clear exit.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a 320px touch walk
          with Escape, focus return, and reduced motion enabled; the guard is: Each family has
          a specific job and fallback.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

258. **A Centered Hero With Two Buttons By Default — A Mobile Drawer**
   - Why it fails: The default layout avoids deciding what the product actually does. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Let the product mechanism determine the first viewport. Use a 320px touch walk with Escape,
          focus return, and reduced motion enabled; the guard is: A stranger can name the
          product's job in three seconds.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

259. **Fake Browser Chrome As Decoration — A Mobile Drawer**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: The visual can be
          traced to a shipped or specified behavior.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

260. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Mobile Drawer**
   - Why it fails: Competing fixed layers steal space from the content. For a mobile drawer, protect one
                   temporary task and a clear exit.
   - Fix: Keep at most one persistent navigation aid. Use a 320px touch walk with Escape, focus return,
          and reduced motion enabled; the guard is: The primary content still fits at 320px
          and 200% zoom.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

261. **A Modal For A Lightweight Menu — A Mobile Drawer**
   - Why it fails: A modal interrupts the task for a few links. For a mobile drawer, protect one
                   temporary task and a clear exit.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: Focus and context
          are not trapped unnecessarily.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

262. **A Toast For Every Success — A Mobile Drawer**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Change the underlying view and reserve live regions for status. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: The result is
          visible after the toast disappears.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

263. **Disabled Submit As The Only Validation — A Mobile Drawer**
   - Why it fails: Users cannot discover what is wrong or recover. For a mobile drawer, protect one
                   temporary task and a clear exit.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a 320px touch
          walk with Escape, focus return, and reduced motion enabled; the guard is: Keyboard
          and screen-reader users get the same error detail.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

264. **Arbitrary Tailwind Values Everywhere — A Mobile Drawer**
   - Why it fails: One-off values erode the token system and make themes brittle. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: A theme swap changes
          roles, not hundreds of classes.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

265. **Unlabeled Icon-Only Buttons — A Mobile Drawer**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a mobile drawer, protect one temporary task and a clear
                   exit.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a 320px touch
          walk with Escape, focus return, and reduced motion enabled; the guard is: A screen
          reader says what the control does.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

266. **A Chart With A Rainbow And No Lightness Discipline — A Mobile Drawer**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: A grayscale print
          still reveals the trend.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

267. **A Table Forced Into Horizontal Scroll On Mobile — A Mobile Drawer**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a 320px touch walk
          with Escape, focus return, and reduced motion enabled; the guard is: The task can be
          completed at 320px.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

268. **Decorative Numbers With No Sequence — A Mobile Drawer**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Use real values with units and sources or replace with a structural index. Use a 320px touch
          walk with Escape, focus return, and reduced motion enabled; the guard is: A reader
          can tell what the numbers mean.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

269. **A Carousel That Hides The Primary Action — A Mobile Drawer**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a mobile
                   drawer, protect one temporary task and a clear exit.
   - Fix: Use a static, ordered presentation with one visible action. Use a 320px touch walk with
          Escape, focus return, and reduced motion enabled; the guard is: The action is
          present without waiting or guessing.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

270. **A Signature Copied From A Trend List — A Mobile Drawer**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a mobile drawer,
                   protect one temporary task and a clear exit.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a 320px touch
          walk with Escape, focus return, and reduced motion enabled; the guard is: The swap
          test fails for a competitor.
   - Context intervention: keep the drawer short, lock background scroll, and return focus to the
                           trigger.

## An Empty Workspace

For an empty workspace, protect the first useful object and the reason to create it. The stress case
that exposes lazy defaults is no projects, no teammates, and an invitation pending.

271. **Three Equal Feature Cards As The Whole Argument — An Empty Workspace**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For an
                   empty workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: A reader can
          explain why one point follows another.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

272. **A Purple-To-Indigo Gradient Wash — An Empty Workspace**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: Each hue has a
          named job in the brief.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

273. **Glassmorphism On Every Panel — An Empty Workspace**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Use opaque surfaces with one elevation language. Use a first-run screenshot plus a keyboard
          path to the first object; the guard is: Text remains legible over every approved
          background.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

274. **All-Caps Eyebrows Above Every Heading — An Empty Workspace**
   - Why it fails: Repeated caps add noise without adding information. For an empty workspace, protect
                   the first useful object and the reason to create it.
   - Fix: Use the eyebrow only where it names a category or step. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

275. **Middle-Dot Meta Strings Everywhere — An Empty Workspace**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: Each item answers
          a reader question.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

276. **An Arrow On Every Link — An Empty Workspace**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Reserve directional marks for navigation or a real next step. Use a first-run screenshot plus
          a keyboard path to the first object; the guard is: Inline text links read cleanly.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

277. **Typographic Polish As The Only Identity — An Empty Workspace**
   - Why it fails: Typography alone rarely creates specificity. For an empty workspace, protect the
                   first useful object and the reason to create it.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a first-run screenshot
          plus a keyboard path to the first object; the guard is: The headline still makes
          sense read aloud without styling.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

278. **Emoji As Interface Icons — An Empty Workspace**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Use one accessible icon set with consistent labels. Use a first-run screenshot plus a keyboard
          path to the first object; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

279. **Fade-Up On Every Section — An Empty Workspace**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Animate one meaningful transition and keep the rest static. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

280. **Hover Lift On Every Card — An Empty Workspace**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Use hover feedback only on real controls and links. Use a first-run screenshot plus a keyboard
          path to the first object; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

281. **Invented 99.9% Proof — An Empty Workspace**
   - Why it fails: Unsupported precision destroys trust instantly. For an empty workspace, protect the
                   first useful object and the reason to create it.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a first-run screenshot plus
          a keyboard path to the first object; the guard is: A reviewer can find the
          denominator and source.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

282. **Placeholder Text Used As A Label — An Empty Workspace**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For an empty workspace,
                   protect the first useful object and the reason to create it.
   - Fix: Use a persistent label plus concise helper text. Use a first-run screenshot plus a keyboard
          path to the first object; the guard is: The field remains understandable when
          filled.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

283. **Color As The Only State Cue — An Empty Workspace**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For an
                   empty workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Pair color with text, icon, shape, or position. Use a first-run screenshot plus a keyboard
          path to the first object; the guard is: A grayscale screenshot still communicates
          state.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

284. **Outline:None With No Replacement — An Empty Workspace**
   - Why it fails: It removes the keyboard user's location. For an empty workspace, protect the first
                   useful object and the reason to create it.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: Tab reaches every control visibly.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

285. **Pure Black Dark Mode With Neon Glow — An Empty Workspace**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For an empty workspace,
                   protect the first useful object and the reason to create it.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: Body, muted, and disabled text all
          pass.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

286. **Five Shadow Recipes In One Page — An Empty Workspace**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For an empty workspace,
                   protect the first useful object and the reason to create it.
   - Fix: Define one or two elevation steps tied to real layers. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: A user can tell what is above what.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

287. **Three Font Families For No Reason — An Empty Workspace**
   - Why it fails: Extra faces add requests and dilute voice. For an empty workspace, protect the first
                   useful object and the reason to create it.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a first-run screenshot
          plus a keyboard path to the first object; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

288. **A Centered Hero With Two Buttons By Default — An Empty Workspace**
   - Why it fails: The default layout avoids deciding what the product actually does. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Let the product mechanism determine the first viewport. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: A stranger can name the product's
          job in three seconds.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

289. **Fake Browser Chrome As Decoration — An Empty Workspace**
   - Why it fails: It presents an illustration as evidence without a real artifact. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a first-run screenshot
          plus a keyboard path to the first object; the guard is: The visual can be traced to
          a shipped or specified behavior.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

290. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — An Empty Workspace**
   - Why it fails: Competing fixed layers steal space from the content. For an empty workspace, protect
                   the first useful object and the reason to create it.
   - Fix: Keep at most one persistent navigation aid. Use a first-run screenshot plus a keyboard path to
          the first object; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

291. **A Modal For A Lightweight Menu — An Empty Workspace**
   - Why it fails: A modal interrupts the task for a few links. For an empty workspace, protect the
                   first useful object and the reason to create it.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a first-run screenshot
          plus a keyboard path to the first object; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

292. **A Toast For Every Success — An Empty Workspace**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Change the underlying view and reserve live regions for status. Use a first-run screenshot
          plus a keyboard path to the first object; the guard is: The result is visible after
          the toast disappears.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

293. **Disabled Submit As The Only Validation — An Empty Workspace**
   - Why it fails: Users cannot discover what is wrong or recover. For an empty workspace, protect the
                   first useful object and the reason to create it.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: Keyboard and
          screen-reader users get the same error detail.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

294. **Arbitrary Tailwind Values Everywhere — An Empty Workspace**
   - Why it fails: One-off values erode the token system and make themes brittle. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

295. **Unlabeled Icon-Only Buttons — An Empty Workspace**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For an empty workspace, protect the first useful object and
                   the reason to create it.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: A screen reader
          says what the control does.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

296. **A Chart With A Rainbow And No Lightness Discipline — An Empty Workspace**
   - Why it fails: Many hues without an ordering cue make comparison harder. For an empty workspace,
                   protect the first useful object and the reason to create it.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a first-run screenshot
          plus a keyboard path to the first object; the guard is: A grayscale print still
          reveals the trend.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

297. **A Table Forced Into Horizontal Scroll On Mobile — An Empty Workspace**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: The task can be
          completed at 320px.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

298. **Decorative Numbers With No Sequence — An Empty Workspace**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Use real values with units and sources or replace with a structural index. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: A reader can tell
          what the numbers mean.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

299. **A Carousel That Hides The Primary Action — An Empty Workspace**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For an empty
                   workspace, protect the first useful object and the reason to
                   create it.
   - Fix: Use a static, ordered presentation with one visible action. Use a first-run screenshot plus a
          keyboard path to the first object; the guard is: The action is present without
          waiting or guessing.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

300. **A Signature Copied From A Trend List — An Empty Workspace**
   - Why it fails: A borrowed signature makes the work generic despite polish. For an empty workspace,
                   protect the first useful object and the reason to create it.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a first-run
          screenshot plus a keyboard path to the first object; the guard is: The swap test
          fails for a competitor.
   - Context intervention: replace decorative illustration with one primary action and a concrete
                           example.

## An Error Recovery Screen

For an error recovery screen, protect what failed, what survived, and the next action. The stress case
that exposes lazy defaults is offline retry, a 500 response, and a partially saved form.

301. **Three Equal Feature Cards As The Whole Argument — An Error Recovery Screen**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For an
                   error recovery screen, protect what failed, what survived, and the
                   next action.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a forced-error test
          plus a screen-reader announcement check; the guard is: A reader can explain why one
          point follows another.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

302. **A Purple-To-Indigo Gradient Wash — An Error Recovery Screen**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a forced-error test
          plus a screen-reader announcement check; the guard is: Each hue has a named job in
          the brief.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

303. **Glassmorphism On Every Panel — An Error Recovery Screen**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Use opaque surfaces with one elevation language. Use a forced-error test plus a screen-reader
          announcement check; the guard is: Text remains legible over every approved
          background.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

304. **All-Caps Eyebrows Above Every Heading — An Error Recovery Screen**
   - Why it fails: Repeated caps add noise without adding information. For an error recovery screen,
                   protect what failed, what survived, and the next action.
   - Fix: Use the eyebrow only where it names a category or step. Use a forced-error test plus a screen-
          reader announcement check; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

305. **Middle-Dot Meta Strings Everywhere — An Error Recovery Screen**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a forced-
          error test plus a screen-reader announcement check; the guard is: Each item answers
          a reader question.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

306. **An Arrow On Every Link — An Error Recovery Screen**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Reserve directional marks for navigation or a real next step. Use a forced-error test plus a
          screen-reader announcement check; the guard is: Inline text links read cleanly.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

307. **Typographic Polish As The Only Identity — An Error Recovery Screen**
   - Why it fails: Typography alone rarely creates specificity. For an error recovery screen, protect
                   what failed, what survived, and the next action.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a forced-error test plus
          a screen-reader announcement check; the guard is: The headline still makes sense
          read aloud without styling.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

308. **Emoji As Interface Icons — An Error Recovery Screen**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Use one accessible icon set with consistent labels. Use a forced-error test plus a screen-
          reader announcement check; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

309. **Fade-Up On Every Section — An Error Recovery Screen**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Animate one meaningful transition and keep the rest static. Use a forced-error test plus a
          screen-reader announcement check; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

310. **Hover Lift On Every Card — An Error Recovery Screen**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Use hover feedback only on real controls and links. Use a forced-error test plus a screen-
          reader announcement check; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

311. **Invented 99.9% Proof — An Error Recovery Screen**
   - Why it fails: Unsupported precision destroys trust instantly. For an error recovery screen, protect
                   what failed, what survived, and the next action.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a forced-error test plus a
          screen-reader announcement check; the guard is: A reviewer can find the denominator
          and source.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

312. **Placeholder Text Used As A Label — An Error Recovery Screen**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Use a persistent label plus concise helper text. Use a forced-error test plus a screen-reader
          announcement check; the guard is: The field remains understandable when filled.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

313. **Color As The Only State Cue — An Error Recovery Screen**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For an
                   error recovery screen, protect what failed, what survived, and the
                   next action.
   - Fix: Pair color with text, icon, shape, or position. Use a forced-error test plus a screen-reader
          announcement check; the guard is: A grayscale screenshot still communicates state.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

314. **Outline:None With No Replacement — An Error Recovery Screen**
   - Why it fails: It removes the keyboard user's location. For an error recovery screen, protect what
                   failed, what survived, and the next action.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a forced-error test plus a
          screen-reader announcement check; the guard is: Tab reaches every control visibly.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

315. **Pure Black Dark Mode With Neon Glow — An Error Recovery Screen**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For an error recovery screen,
                   protect what failed, what survived, and the next action.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a forced-error test plus a screen-
          reader announcement check; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

316. **Five Shadow Recipes In One Page — An Error Recovery Screen**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Define one or two elevation steps tied to real layers. Use a forced-error test plus a screen-
          reader announcement check; the guard is: A user can tell what is above what.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

317. **Three Font Families For No Reason — An Error Recovery Screen**
   - Why it fails: Extra faces add requests and dilute voice. For an error recovery screen, protect what
                   failed, what survived, and the next action.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a forced-error test
          plus a screen-reader announcement check; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

318. **A Centered Hero With Two Buttons By Default — An Error Recovery Screen**
   - Why it fails: The default layout avoids deciding what the product actually does. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Let the product mechanism determine the first viewport. Use a forced-error test plus a screen-
          reader announcement check; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

319. **Fake Browser Chrome As Decoration — An Error Recovery Screen**
   - Why it fails: It presents an illustration as evidence without a real artifact. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a forced-error test plus a
          screen-reader announcement check; the guard is: The visual can be traced to a
          shipped or specified behavior.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

320. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — An Error Recovery Screen**
   - Why it fails: Competing fixed layers steal space from the content. For an error recovery screen,
                   protect what failed, what survived, and the next action.
   - Fix: Keep at most one persistent navigation aid. Use a forced-error test plus a screen-reader
          announcement check; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

321. **A Modal For A Lightweight Menu — An Error Recovery Screen**
   - Why it fails: A modal interrupts the task for a few links. For an error recovery screen, protect
                   what failed, what survived, and the next action.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a forced-error test
          plus a screen-reader announcement check; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

322. **A Toast For Every Success — An Error Recovery Screen**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Change the underlying view and reserve live regions for status. Use a forced-error test plus a
          screen-reader announcement check; the guard is: The result is visible after the
          toast disappears.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

323. **Disabled Submit As The Only Validation — An Error Recovery Screen**
   - Why it fails: Users cannot discover what is wrong or recover. For an error recovery screen, protect
                   what failed, what survived, and the next action.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a forced-error
          test plus a screen-reader announcement check; the guard is: Keyboard and screen-
          reader users get the same error detail.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

324. **Arbitrary Tailwind Values Everywhere — An Error Recovery Screen**
   - Why it fails: One-off values erode the token system and make themes brittle. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a forced-error test plus a
          screen-reader announcement check; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

325. **Unlabeled Icon-Only Buttons — An Error Recovery Screen**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For an error recovery screen, protect what failed, what
                   survived, and the next action.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a forced-error
          test plus a screen-reader announcement check; the guard is: A screen reader says
          what the control does.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

326. **A Chart With A Rainbow And No Lightness Discipline — An Error Recovery Screen**
   - Why it fails: Many hues without an ordering cue make comparison harder. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a forced-error test plus a
          screen-reader announcement check; the guard is: A grayscale print still reveals the
          trend.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

327. **A Table Forced Into Horizontal Scroll On Mobile — An Error Recovery Screen**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a forced-error test
          plus a screen-reader announcement check; the guard is: The task can be completed at
          320px.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

328. **Decorative Numbers With No Sequence — An Error Recovery Screen**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Use real values with units and sources or replace with a structural index. Use a forced-error
          test plus a screen-reader announcement check; the guard is: A reader can tell what
          the numbers mean.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

329. **A Carousel That Hides The Primary Action — An Error Recovery Screen**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For an error
                   recovery screen, protect what failed, what survived, and the next
                   action.
   - Fix: Use a static, ordered presentation with one visible action. Use a forced-error test plus a
          screen-reader announcement check; the guard is: The action is present without
          waiting or guessing.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

330. **A Signature Copied From A Trend List — An Error Recovery Screen**
   - Why it fails: A borrowed signature makes the work generic despite polish. For an error recovery
                   screen, protect what failed, what survived, and the next action.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a forced-error
          test plus a screen-reader announcement check; the guard is: The swap test fails for
          a competitor.
   - Context intervention: name the failure in user language, preserve input, and give one retry or
                           alternate path.

## A Data-Heavy Table

For a data-heavy table, protect the row that needs action and the column that explains it. The stress
case that exposes lazy defaults is 40 columns, a 64-character cell, and a mixed-status sort.

331. **Three Equal Feature Cards As The Whole Argument — A Data-Heavy Table**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   data-heavy table, protect the row that needs action and the column
                   that explains it.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: A
          reader can explain why one point follows another.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

332. **A Purple-To-Indigo Gradient Wash — A Data-Heavy Table**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a data-
                   heavy table, protect the row that needs action and the column that
                   explains it.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: Each
          hue has a named job in the brief.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

333. **Glassmorphism On Every Panel — A Data-Heavy Table**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Use opaque surfaces with one elevation language. Use a keyboard sort/filter walk plus 200%
          zoom and a screen-reader table check; the guard is: Text remains legible over every
          approved background.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

334. **All-Caps Eyebrows Above Every Heading — A Data-Heavy Table**
   - Why it fails: Repeated caps add noise without adding information. For a data-heavy table, protect
                   the row that needs action and the column that explains it.
   - Fix: Use the eyebrow only where it names a category or step. Use a keyboard sort/filter walk plus
          200% zoom and a screen-reader table check; the guard is: Removing it does not make a
          section unclear.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

335. **Middle-Dot Meta Strings Everywhere — A Data-Heavy Table**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a data-
                   heavy table, protect the row that needs action and the column that
                   explains it.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: Each
          item answers a reader question.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

336. **An Arrow On Every Link — A Data-Heavy Table**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Reserve directional marks for navigation or a real next step. Use a keyboard sort/filter walk
          plus 200% zoom and a screen-reader table check; the guard is: Inline text links read
          cleanly.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

337. **Typographic Polish As The Only Identity — A Data-Heavy Table**
   - Why it fails: Typography alone rarely creates specificity. For a data-heavy table, protect the row
                   that needs action and the column that explains it.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a keyboard sort/filter
          walk plus 200% zoom and a screen-reader table check; the guard is: The headline
          still makes sense read aloud without styling.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

338. **Emoji As Interface Icons — A Data-Heavy Table**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Use one accessible icon set with consistent labels. Use a keyboard sort/filter walk plus 200%
          zoom and a screen-reader table check; the guard is: Every icon has a text
          alternative where needed.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

339. **Fade-Up On Every Section — A Data-Heavy Table**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Animate one meaningful transition and keep the rest static. Use a keyboard sort/filter walk
          plus 200% zoom and a screen-reader table check; the guard is: Reduced motion leaves
          the reading path intact.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

340. **Hover Lift On Every Card — A Data-Heavy Table**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a data-
                   heavy table, protect the row that needs action and the column that
                   explains it.
   - Fix: Use hover feedback only on real controls and links. Use a keyboard sort/filter walk plus 200%
          zoom and a screen-reader table check; the guard is: Pointer and keyboard behavior
          agree.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

341. **Invented 99.9% Proof — A Data-Heavy Table**
   - Why it fails: Unsupported precision destroys trust instantly. For a data-heavy table, protect the
                   row that needs action and the column that explains it.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a keyboard sort/filter walk
          plus 200% zoom and a screen-reader table check; the guard is: A reviewer can find
          the denominator and source.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

342. **Placeholder Text Used As A Label — A Data-Heavy Table**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a data-heavy table,
                   protect the row that needs action and the column that explains it.
   - Fix: Use a persistent label plus concise helper text. Use a keyboard sort/filter walk plus 200%
          zoom and a screen-reader table check; the guard is: The field remains understandable
          when filled.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

343. **Color As The Only State Cue — A Data-Heavy Table**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   data-heavy table, protect the row that needs action and the column
                   that explains it.
   - Fix: Pair color with text, icon, shape, or position. Use a keyboard sort/filter walk plus 200% zoom
          and a screen-reader table check; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

344. **Outline:None With No Replacement — A Data-Heavy Table**
   - Why it fails: It removes the keyboard user's location. For a data-heavy table, protect the row that
                   needs action and the column that explains it.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a keyboard sort/filter walk
          plus 200% zoom and a screen-reader table check; the guard is: Tab reaches every
          control visibly.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

345. **Pure Black Dark Mode With Neon Glow — A Data-Heavy Table**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a data-heavy table,
                   protect the row that needs action and the column that explains it.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a keyboard sort/filter walk plus
          200% zoom and a screen-reader table check; the guard is: Body, muted, and disabled
          text all pass.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

346. **Five Shadow Recipes In One Page — A Data-Heavy Table**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a data-heavy table,
                   protect the row that needs action and the column that explains it.
   - Fix: Define one or two elevation steps tied to real layers. Use a keyboard sort/filter walk plus
          200% zoom and a screen-reader table check; the guard is: A user can tell what is
          above what.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

347. **Three Font Families For No Reason — A Data-Heavy Table**
   - Why it fails: Extra faces add requests and dilute voice. For a data-heavy table, protect the row
                   that needs action and the column that explains it.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a keyboard sort/filter
          walk plus 200% zoom and a screen-reader table check; the guard is: Each family has a
          specific job and fallback.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

348. **A Centered Hero With Two Buttons By Default — A Data-Heavy Table**
   - Why it fails: The default layout avoids deciding what the product actually does. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Let the product mechanism determine the first viewport. Use a keyboard sort/filter walk plus
          200% zoom and a screen-reader table check; the guard is: A stranger can name the
          product's job in three seconds.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

349. **Fake Browser Chrome As Decoration — A Data-Heavy Table**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a keyboard sort/filter
          walk plus 200% zoom and a screen-reader table check; the guard is: The visual can be
          traced to a shipped or specified behavior.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

350. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Data-Heavy Table**
   - Why it fails: Competing fixed layers steal space from the content. For a data-heavy table, protect
                   the row that needs action and the column that explains it.
   - Fix: Keep at most one persistent navigation aid. Use a keyboard sort/filter walk plus 200% zoom and
          a screen-reader table check; the guard is: The primary content still fits at 320px
          and 200% zoom.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

351. **A Modal For A Lightweight Menu — A Data-Heavy Table**
   - Why it fails: A modal interrupts the task for a few links. For a data-heavy table, protect the row
                   that needs action and the column that explains it.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a keyboard sort/filter
          walk plus 200% zoom and a screen-reader table check; the guard is: Focus and context
          are not trapped unnecessarily.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

352. **A Toast For Every Success — A Data-Heavy Table**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Change the underlying view and reserve live regions for status. Use a keyboard sort/filter
          walk plus 200% zoom and a screen-reader table check; the guard is: The result is
          visible after the toast disappears.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

353. **Disabled Submit As The Only Validation — A Data-Heavy Table**
   - Why it fails: Users cannot discover what is wrong or recover. For a data-heavy table, protect the
                   row that needs action and the column that explains it.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is:
          Keyboard and screen-reader users get the same error detail.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

354. **Arbitrary Tailwind Values Everywhere — A Data-Heavy Table**
   - Why it fails: One-off values erode the token system and make themes brittle. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a keyboard sort/filter walk
          plus 200% zoom and a screen-reader table check; the guard is: A theme swap changes
          roles, not hundreds of classes.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

355. **Unlabeled Icon-Only Buttons — A Data-Heavy Table**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a data-heavy table, protect the row that needs action
                   and the column that explains it.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: A
          screen reader says what the control does.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

356. **A Chart With A Rainbow And No Lightness Discipline — A Data-Heavy Table**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a data-heavy table,
                   protect the row that needs action and the column that explains it.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a keyboard sort/filter
          walk plus 200% zoom and a screen-reader table check; the guard is: A grayscale print
          still reveals the trend.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

357. **A Table Forced Into Horizontal Scroll On Mobile — A Data-Heavy Table**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: The
          task can be completed at 320px.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

358. **Decorative Numbers With No Sequence — A Data-Heavy Table**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a data-heavy
                   table, protect the row that needs action and the column that
                   explains it.
   - Fix: Use real values with units and sources or replace with a structural index. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: A
          reader can tell what the numbers mean.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

359. **A Carousel That Hides The Primary Action — A Data-Heavy Table**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a data-
                   heavy table, protect the row that needs action and the column that
                   explains it.
   - Fix: Use a static, ordered presentation with one visible action. Use a keyboard sort/filter walk
          plus 200% zoom and a screen-reader table check; the guard is: The action is present
          without waiting or guessing.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

360. **A Signature Copied From A Trend List — A Data-Heavy Table**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a data-heavy table,
                   protect the row that needs action and the column that explains it.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a keyboard
          sort/filter walk plus 200% zoom and a screen-reader table check; the guard is: The
          swap test fails for a competitor.
   - Context intervention: pin the identifying column, use semantic headers, and collapse secondary
                           columns deliberately.

## A Portfolio Case Study

For a portfolio case study, protect one artifact and the studio's specific decision. The stress case
that exposes lazy defaults is a huge image, a long caption, and slow media.

361. **Three Equal Feature Cards As The Whole Argument — A Portfolio Case Study**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   portfolio case study, protect one artifact and the studio's
                   specific decision.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a scroll recording
          plus a Lighthouse trace and a three-second impression test; the guard is: A reader
          can explain why one point follows another.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

362. **A Purple-To-Indigo Gradient Wash — A Portfolio Case Study**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a portfolio
                   case study, protect one artifact and the studio's specific
                   decision.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a scroll recording
          plus a Lighthouse trace and a three-second impression test; the guard is: Each hue
          has a named job in the brief.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

363. **Glassmorphism On Every Panel — A Portfolio Case Study**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Use opaque surfaces with one elevation language. Use a scroll recording plus a Lighthouse
          trace and a three-second impression test; the guard is: Text remains legible over
          every approved background.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

364. **All-Caps Eyebrows Above Every Heading — A Portfolio Case Study**
   - Why it fails: Repeated caps add noise without adding information. For a portfolio case study,
                   protect one artifact and the studio's specific decision.
   - Fix: Use the eyebrow only where it names a category or step. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: Removing it does
          not make a section unclear.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

365. **Middle-Dot Meta Strings Everywhere — A Portfolio Case Study**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a
                   portfolio case study, protect one artifact and the studio's
                   specific decision.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a scroll
          recording plus a Lighthouse trace and a three-second impression test; the guard is:
          Each item answers a reader question.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

366. **An Arrow On Every Link — A Portfolio Case Study**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Reserve directional marks for navigation or a real next step. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: Inline text links
          read cleanly.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

367. **Typographic Polish As The Only Identity — A Portfolio Case Study**
   - Why it fails: Typography alone rarely creates specificity. For a portfolio case study, protect one
                   artifact and the studio's specific decision.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: The headline
          still makes sense read aloud without styling.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

368. **Emoji As Interface Icons — A Portfolio Case Study**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a portfolio
                   case study, protect one artifact and the studio's specific
                   decision.
   - Fix: Use one accessible icon set with consistent labels. Use a scroll recording plus a Lighthouse
          trace and a three-second impression test; the guard is: Every icon has a text
          alternative where needed.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

369. **Fade-Up On Every Section — A Portfolio Case Study**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a portfolio
                   case study, protect one artifact and the studio's specific
                   decision.
   - Fix: Animate one meaningful transition and keep the rest static. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: Reduced motion
          leaves the reading path intact.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

370. **Hover Lift On Every Card — A Portfolio Case Study**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a
                   portfolio case study, protect one artifact and the studio's
                   specific decision.
   - Fix: Use hover feedback only on real controls and links. Use a scroll recording plus a Lighthouse
          trace and a three-second impression test; the guard is: Pointer and keyboard
          behavior agree.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

371. **Invented 99.9% Proof — A Portfolio Case Study**
   - Why it fails: Unsupported precision destroys trust instantly. For a portfolio case study, protect
                   one artifact and the studio's specific decision.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: A reviewer can
          find the denominator and source.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

372. **Placeholder Text Used As A Label — A Portfolio Case Study**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Use a persistent label plus concise helper text. Use a scroll recording plus a Lighthouse
          trace and a three-second impression test; the guard is: The field remains
          understandable when filled.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

373. **Color As The Only State Cue — A Portfolio Case Study**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   portfolio case study, protect one artifact and the studio's
                   specific decision.
   - Fix: Pair color with text, icon, shape, or position. Use a scroll recording plus a Lighthouse trace
          and a three-second impression test; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

374. **Outline:None With No Replacement — A Portfolio Case Study**
   - Why it fails: It removes the keyboard user's location. For a portfolio case study, protect one
                   artifact and the studio's specific decision.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: Tab reaches every
          control visibly.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

375. **Pure Black Dark Mode With Neon Glow — A Portfolio Case Study**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a portfolio case study,
                   protect one artifact and the studio's specific decision.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: Body, muted, and
          disabled text all pass.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

376. **Five Shadow Recipes In One Page — A Portfolio Case Study**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a portfolio case study,
                   protect one artifact and the studio's specific decision.
   - Fix: Define one or two elevation steps tied to real layers. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: A user can tell
          what is above what.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

377. **Three Font Families For No Reason — A Portfolio Case Study**
   - Why it fails: Extra faces add requests and dilute voice. For a portfolio case study, protect one
                   artifact and the studio's specific decision.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a scroll recording
          plus a Lighthouse trace and a three-second impression test; the guard is: Each
          family has a specific job and fallback.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

378. **A Centered Hero With Two Buttons By Default — A Portfolio Case Study**
   - Why it fails: The default layout avoids deciding what the product actually does. For a portfolio
                   case study, protect one artifact and the studio's specific
                   decision.
   - Fix: Let the product mechanism determine the first viewport. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: A stranger can
          name the product's job in three seconds.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

379. **Fake Browser Chrome As Decoration — A Portfolio Case Study**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: The visual can be
          traced to a shipped or specified behavior.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

380. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Portfolio Case Study**
   - Why it fails: Competing fixed layers steal space from the content. For a portfolio case study,
                   protect one artifact and the studio's specific decision.
   - Fix: Keep at most one persistent navigation aid. Use a scroll recording plus a Lighthouse trace and
          a three-second impression test; the guard is: The primary content still fits at
          320px and 200% zoom.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

381. **A Modal For A Lightweight Menu — A Portfolio Case Study**
   - Why it fails: A modal interrupts the task for a few links. For a portfolio case study, protect one
                   artifact and the studio's specific decision.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a scroll recording plus
          a Lighthouse trace and a three-second impression test; the guard is: Focus and
          context are not trapped unnecessarily.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

382. **A Toast For Every Success — A Portfolio Case Study**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Change the underlying view and reserve live regions for status. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: The result is
          visible after the toast disappears.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

383. **Disabled Submit As The Only Validation — A Portfolio Case Study**
   - Why it fails: Users cannot discover what is wrong or recover. For a portfolio case study, protect
                   one artifact and the studio's specific decision.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a scroll
          recording plus a Lighthouse trace and a three-second impression test; the guard is:
          Keyboard and screen-reader users get the same error detail.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

384. **Arbitrary Tailwind Values Everywhere — A Portfolio Case Study**
   - Why it fails: One-off values erode the token system and make themes brittle. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: A theme swap
          changes roles, not hundreds of classes.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

385. **Unlabeled Icon-Only Buttons — A Portfolio Case Study**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a portfolio case study, protect one artifact and the
                   studio's specific decision.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a scroll
          recording plus a Lighthouse trace and a three-second impression test; the guard is:
          A screen reader says what the control does.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

386. **A Chart With A Rainbow And No Lightness Discipline — A Portfolio Case Study**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a portfolio case study,
                   protect one artifact and the studio's specific decision.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: A grayscale print
          still reveals the trend.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

387. **A Table Forced Into Horizontal Scroll On Mobile — A Portfolio Case Study**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a portfolio
                   case study, protect one artifact and the studio's specific
                   decision.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a scroll recording
          plus a Lighthouse trace and a three-second impression test; the guard is: The task
          can be completed at 320px.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

388. **Decorative Numbers With No Sequence — A Portfolio Case Study**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Use real values with units and sources or replace with a structural index. Use a scroll
          recording plus a Lighthouse trace and a three-second impression test; the guard is:
          A reader can tell what the numbers mean.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

389. **A Carousel That Hides The Primary Action — A Portfolio Case Study**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a portfolio
                   case study, protect one artifact and the studio's specific
                   decision.
   - Fix: Use a static, ordered presentation with one visible action. Use a scroll recording plus a
          Lighthouse trace and a three-second impression test; the guard is: The action is
          present without waiting or guessing.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

390. **A Signature Copied From A Trend List — A Portfolio Case Study**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a portfolio case
                   study, protect one artifact and the studio's specific decision.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a scroll
          recording plus a Lighthouse trace and a three-second impression test; the guard is:
          The swap test fails for a competitor.
   - Context intervention: lead with the artifact, annotate decisions precisely, and reserve media
                           dimensions.

## A Notification Center

For a notification center, protect unread items that require action and those that do not. The stress
case that exposes lazy defaults is 50 queued events, one destructive action, and a duplicate alert.

391. **Three Equal Feature Cards As The Whole Argument — A Notification Center**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a polite-live-region
          test plus a keyboard clear/archive walk; the guard is: A reader can explain why one
          point follows another.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

392. **A Purple-To-Indigo Gradient Wash — A Notification Center**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a polite-live-region
          test plus a keyboard clear/archive walk; the guard is: Each hue has a named job in
          the brief.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

393. **Glassmorphism On Every Panel — A Notification Center**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Use opaque surfaces with one elevation language. Use a polite-live-region test plus a keyboard
          clear/archive walk; the guard is: Text remains legible over every approved
          background.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

394. **All-Caps Eyebrows Above Every Heading — A Notification Center**
   - Why it fails: Repeated caps add noise without adding information. For a notification center,
                   protect unread items that require action and those that do not.
   - Fix: Use the eyebrow only where it names a category or step. Use a polite-live-region test plus a
          keyboard clear/archive walk; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

395. **Middle-Dot Meta Strings Everywhere — A Notification Center**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a polite-
          live-region test plus a keyboard clear/archive walk; the guard is: Each item answers
          a reader question.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

396. **An Arrow On Every Link — A Notification Center**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Reserve directional marks for navigation or a real next step. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: Inline text links read cleanly.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

397. **Typographic Polish As The Only Identity — A Notification Center**
   - Why it fails: Typography alone rarely creates specificity. For a notification center, protect
                   unread items that require action and those that do not.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: The headline still makes sense
          read aloud without styling.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

398. **Emoji As Interface Icons — A Notification Center**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Use one accessible icon set with consistent labels. Use a polite-live-region test plus a
          keyboard clear/archive walk; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

399. **Fade-Up On Every Section — A Notification Center**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Animate one meaningful transition and keep the rest static. Use a polite-live-region test plus
          a keyboard clear/archive walk; the guard is: Reduced motion leaves the reading path
          intact.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

400. **Hover Lift On Every Card — A Notification Center**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Use hover feedback only on real controls and links. Use a polite-live-region test plus a
          keyboard clear/archive walk; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

401. **Invented 99.9% Proof — A Notification Center**
   - Why it fails: Unsupported precision destroys trust instantly. For a notification center, protect
                   unread items that require action and those that do not.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: A reviewer can find the
          denominator and source.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

402. **Placeholder Text Used As A Label — A Notification Center**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Use a persistent label plus concise helper text. Use a polite-live-region test plus a keyboard
          clear/archive walk; the guard is: The field remains understandable when filled.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

403. **Color As The Only State Cue — A Notification Center**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Pair color with text, icon, shape, or position. Use a polite-live-region test plus a keyboard
          clear/archive walk; the guard is: A grayscale screenshot still communicates state.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

404. **Outline:None With No Replacement — A Notification Center**
   - Why it fails: It removes the keyboard user's location. For a notification center, protect unread
                   items that require action and those that do not.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a polite-live-region test plus
          a keyboard clear/archive walk; the guard is: Tab reaches every control visibly.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

405. **Pure Black Dark Mode With Neon Glow — A Notification Center**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a notification center,
                   protect unread items that require action and those that do not.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a polite-live-region test plus a
          keyboard clear/archive walk; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

406. **Five Shadow Recipes In One Page — A Notification Center**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a notification center,
                   protect unread items that require action and those that do not.
   - Fix: Define one or two elevation steps tied to real layers. Use a polite-live-region test plus a
          keyboard clear/archive walk; the guard is: A user can tell what is above what.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

407. **Three Font Families For No Reason — A Notification Center**
   - Why it fails: Extra faces add requests and dilute voice. For a notification center, protect unread
                   items that require action and those that do not.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a polite-live-region
          test plus a keyboard clear/archive walk; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

408. **A Centered Hero With Two Buttons By Default — A Notification Center**
   - Why it fails: The default layout avoids deciding what the product actually does. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Let the product mechanism determine the first viewport. Use a polite-live-region test plus a
          keyboard clear/archive walk; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

409. **Fake Browser Chrome As Decoration — A Notification Center**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: The visual can be traced to a
          shipped or specified behavior.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

410. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Notification Center**
   - Why it fails: Competing fixed layers steal space from the content. For a notification center,
                   protect unread items that require action and those that do not.
   - Fix: Keep at most one persistent navigation aid. Use a polite-live-region test plus a keyboard
          clear/archive walk; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

411. **A Modal For A Lightweight Menu — A Notification Center**
   - Why it fails: A modal interrupts the task for a few links. For a notification center, protect
                   unread items that require action and those that do not.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a polite-live-region
          test plus a keyboard clear/archive walk; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

412. **A Toast For Every Success — A Notification Center**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Change the underlying view and reserve live regions for status. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: The result is visible after the
          toast disappears.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

413. **Disabled Submit As The Only Validation — A Notification Center**
   - Why it fails: Users cannot discover what is wrong or recover. For a notification center, protect
                   unread items that require action and those that do not.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a polite-live-
          region test plus a keyboard clear/archive walk; the guard is: Keyboard and screen-
          reader users get the same error detail.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

414. **Arbitrary Tailwind Values Everywhere — A Notification Center**
   - Why it fails: One-off values erode the token system and make themes brittle. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

415. **Unlabeled Icon-Only Buttons — A Notification Center**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a notification center, protect unread items that
                   require action and those that do not.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a polite-live-
          region test plus a keyboard clear/archive walk; the guard is: A screen reader says
          what the control does.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

416. **A Chart With A Rainbow And No Lightness Discipline — A Notification Center**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a notification center,
                   protect unread items that require action and those that do not.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a polite-live-region test
          plus a keyboard clear/archive walk; the guard is: A grayscale print still reveals
          the trend.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

417. **A Table Forced Into Horizontal Scroll On Mobile — A Notification Center**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a polite-live-region
          test plus a keyboard clear/archive walk; the guard is: The task can be completed at
          320px.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

418. **Decorative Numbers With No Sequence — A Notification Center**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Use real values with units and sources or replace with a structural index. Use a polite-live-
          region test plus a keyboard clear/archive walk; the guard is: A reader can tell what
          the numbers mean.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

419. **A Carousel That Hides The Primary Action — A Notification Center**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a
                   notification center, protect unread items that require action and
                   those that do not.
   - Fix: Use a static, ordered presentation with one visible action. Use a polite-live-region test plus
          a keyboard clear/archive walk; the guard is: The action is present without waiting
          or guessing.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

420. **A Signature Copied From A Trend List — A Notification Center**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a notification
                   center, protect unread items that require action and those that do
                   not.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a polite-live-
          region test plus a keyboard clear/archive walk; the guard is: The swap test fails
          for a competitor.
   - Context intervention: group by object, distinguish status from action, and keep timestamps honest.

## A Form With Validation

For a form with validation, protect one correct submission and a recoverable mistake. The stress case
that exposes lazy defaults is autofill, a server error, and a screen-reader-only label.

421. **Three Equal Feature Cards As The Whole Argument — A Form With Validation**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   form with validation, protect one correct submission and a
                   recoverable mistake.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: A reader can
          explain why one point follows another.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

422. **A Purple-To-Indigo Gradient Wash — A Form With Validation**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: Each hue has a
          named job in the brief.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

423. **Glassmorphism On Every Panel — A Form With Validation**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use opaque surfaces with one elevation language. Use a keyboard-only submit with invalid,
          valid, and server-rejected input; the guard is: Text remains legible over every
          approved background.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

424. **All-Caps Eyebrows Above Every Heading — A Form With Validation**
   - Why it fails: Repeated caps add noise without adding information. For a form with validation,
                   protect one correct submission and a recoverable mistake.
   - Fix: Use the eyebrow only where it names a category or step. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: Removing it does not make a
          section unclear.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

425. **Middle-Dot Meta Strings Everywhere — A Form With Validation**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a form
                   with validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a keyboard-
          only submit with invalid, valid, and server-rejected input; the guard is: Each item
          answers a reader question.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

426. **An Arrow On Every Link — A Form With Validation**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Reserve directional marks for navigation or a real next step. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: Inline text links read
          cleanly.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

427. **Typographic Polish As The Only Identity — A Form With Validation**
   - Why it fails: Typography alone rarely creates specificity. For a form with validation, protect one
                   correct submission and a recoverable mistake.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a keyboard-only submit
          with invalid, valid, and server-rejected input; the guard is: The headline still
          makes sense read aloud without styling.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

428. **Emoji As Interface Icons — A Form With Validation**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use one accessible icon set with consistent labels. Use a keyboard-only submit with invalid,
          valid, and server-rejected input; the guard is: Every icon has a text alternative
          where needed.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

429. **Fade-Up On Every Section — A Form With Validation**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Animate one meaningful transition and keep the rest static. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: Reduced motion leaves the
          reading path intact.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

430. **Hover Lift On Every Card — A Form With Validation**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a form
                   with validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use hover feedback only on real controls and links. Use a keyboard-only submit with invalid,
          valid, and server-rejected input; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

431. **Invented 99.9% Proof — A Form With Validation**
   - Why it fails: Unsupported precision destroys trust instantly. For a form with validation, protect
                   one correct submission and a recoverable mistake.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: A reviewer can find the
          denominator and source.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

432. **Placeholder Text Used As A Label — A Form With Validation**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use a persistent label plus concise helper text. Use a keyboard-only submit with invalid,
          valid, and server-rejected input; the guard is: The field remains understandable
          when filled.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

433. **Color As The Only State Cue — A Form With Validation**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   form with validation, protect one correct submission and a
                   recoverable mistake.
   - Fix: Pair color with text, icon, shape, or position. Use a keyboard-only submit with invalid,
          valid, and server-rejected input; the guard is: A grayscale screenshot still
          communicates state.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

434. **Outline:None With No Replacement — A Form With Validation**
   - Why it fails: It removes the keyboard user's location. For a form with validation, protect one
                   correct submission and a recoverable mistake.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: Tab reaches every control
          visibly.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

435. **Pure Black Dark Mode With Neon Glow — A Form With Validation**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a form with validation,
                   protect one correct submission and a recoverable mistake.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: Body, muted, and disabled
          text all pass.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

436. **Five Shadow Recipes In One Page — A Form With Validation**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a form with validation,
                   protect one correct submission and a recoverable mistake.
   - Fix: Define one or two elevation steps tied to real layers. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: A user can tell what is
          above what.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

437. **Three Font Families For No Reason — A Form With Validation**
   - Why it fails: Extra faces add requests and dilute voice. For a form with validation, protect one
                   correct submission and a recoverable mistake.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a keyboard-only submit
          with invalid, valid, and server-rejected input; the guard is: Each family has a
          specific job and fallback.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

438. **A Centered Hero With Two Buttons By Default — A Form With Validation**
   - Why it fails: The default layout avoids deciding what the product actually does. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Let the product mechanism determine the first viewport. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: A stranger can name the
          product's job in three seconds.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

439. **Fake Browser Chrome As Decoration — A Form With Validation**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a keyboard-only submit
          with invalid, valid, and server-rejected input; the guard is: The visual can be
          traced to a shipped or specified behavior.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

440. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Form With Validation**
   - Why it fails: Competing fixed layers steal space from the content. For a form with validation,
                   protect one correct submission and a recoverable mistake.
   - Fix: Keep at most one persistent navigation aid. Use a keyboard-only submit with invalid, valid,
          and server-rejected input; the guard is: The primary content still fits at 320px and
          200% zoom.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

441. **A Modal For A Lightweight Menu — A Form With Validation**
   - Why it fails: A modal interrupts the task for a few links. For a form with validation, protect one
                   correct submission and a recoverable mistake.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a keyboard-only submit
          with invalid, valid, and server-rejected input; the guard is: Focus and context are
          not trapped unnecessarily.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

442. **A Toast For Every Success — A Form With Validation**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Change the underlying view and reserve live regions for status. Use a keyboard-only submit
          with invalid, valid, and server-rejected input; the guard is: The result is visible
          after the toast disappears.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

443. **Disabled Submit As The Only Validation — A Form With Validation**
   - Why it fails: Users cannot discover what is wrong or recover. For a form with validation, protect
                   one correct submission and a recoverable mistake.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: Keyboard and
          screen-reader users get the same error detail.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

444. **Arbitrary Tailwind Values Everywhere — A Form With Validation**
   - Why it fails: One-off values erode the token system and make themes brittle. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: A theme swap changes roles,
          not hundreds of classes.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

445. **Unlabeled Icon-Only Buttons — A Form With Validation**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a form with validation, protect one correct submission
                   and a recoverable mistake.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: A screen reader
          says what the control does.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

446. **A Chart With A Rainbow And No Lightness Discipline — A Form With Validation**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a form with validation,
                   protect one correct submission and a recoverable mistake.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a keyboard-only submit
          with invalid, valid, and server-rejected input; the guard is: A grayscale print
          still reveals the trend.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

447. **A Table Forced Into Horizontal Scroll On Mobile — A Form With Validation**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: The task can be
          completed at 320px.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

448. **Decorative Numbers With No Sequence — A Form With Validation**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use real values with units and sources or replace with a structural index. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: A reader can
          tell what the numbers mean.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

449. **A Carousel That Hides The Primary Action — A Form With Validation**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Use a static, ordered presentation with one visible action. Use a keyboard-only submit with
          invalid, valid, and server-rejected input; the guard is: The action is present
          without waiting or guessing.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

450. **A Signature Copied From A Trend List — A Form With Validation**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a form with
                   validation, protect one correct submission and a recoverable
                   mistake.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a keyboard-only
          submit with invalid, valid, and server-rejected input; the guard is: The swap test
          fails for a competitor.
   - Context intervention: keep labels visible, associate errors programmatically, and never discard
                           input.

## A Chart Detail View

For a chart detail view, protect the change that matters and its source. The stress case that exposes
lazy defaults is missing data, an outlier, and a rainbow legend.

451. **Three Equal Feature Cards As The Whole Argument — A Chart Detail View**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   chart detail view, protect the change that matters and its source.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a table fallback
          plus a keyboard tooltip and contrast check; the guard is: A reader can explain why
          one point follows another.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

452. **A Purple-To-Indigo Gradient Wash — A Chart Detail View**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a table fallback plus
          a keyboard tooltip and contrast check; the guard is: Each hue has a named job in the
          brief.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

453. **Glassmorphism On Every Panel — A Chart Detail View**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Use opaque surfaces with one elevation language. Use a table fallback plus a keyboard tooltip
          and contrast check; the guard is: Text remains legible over every approved
          background.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

454. **All-Caps Eyebrows Above Every Heading — A Chart Detail View**
   - Why it fails: Repeated caps add noise without adding information. For a chart detail view, protect
                   the change that matters and its source.
   - Fix: Use the eyebrow only where it names a category or step. Use a table fallback plus a keyboard
          tooltip and contrast check; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

455. **Middle-Dot Meta Strings Everywhere — A Chart Detail View**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a table
          fallback plus a keyboard tooltip and contrast check; the guard is: Each item answers
          a reader question.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

456. **An Arrow On Every Link — A Chart Detail View**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Reserve directional marks for navigation or a real next step. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: Inline text links read cleanly.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

457. **Typographic Polish As The Only Identity — A Chart Detail View**
   - Why it fails: Typography alone rarely creates specificity. For a chart detail view, protect the
                   change that matters and its source.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: The headline still makes sense
          read aloud without styling.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

458. **Emoji As Interface Icons — A Chart Detail View**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Use one accessible icon set with consistent labels. Use a table fallback plus a keyboard
          tooltip and contrast check; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

459. **Fade-Up On Every Section — A Chart Detail View**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Animate one meaningful transition and keep the rest static. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

460. **Hover Lift On Every Card — A Chart Detail View**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Use hover feedback only on real controls and links. Use a table fallback plus a keyboard
          tooltip and contrast check; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

461. **Invented 99.9% Proof — A Chart Detail View**
   - Why it fails: Unsupported precision destroys trust instantly. For a chart detail view, protect the
                   change that matters and its source.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: A reviewer can find the
          denominator and source.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

462. **Placeholder Text Used As A Label — A Chart Detail View**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a chart detail view,
                   protect the change that matters and its source.
   - Fix: Use a persistent label plus concise helper text. Use a table fallback plus a keyboard tooltip
          and contrast check; the guard is: The field remains understandable when filled.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

463. **Color As The Only State Cue — A Chart Detail View**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   chart detail view, protect the change that matters and its source.
   - Fix: Pair color with text, icon, shape, or position. Use a table fallback plus a keyboard tooltip
          and contrast check; the guard is: A grayscale screenshot still communicates state.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

464. **Outline:None With No Replacement — A Chart Detail View**
   - Why it fails: It removes the keyboard user's location. For a chart detail view, protect the change
                   that matters and its source.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: Tab reaches every control
          visibly.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

465. **Pure Black Dark Mode With Neon Glow — A Chart Detail View**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a chart detail view,
                   protect the change that matters and its source.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a table fallback plus a keyboard
          tooltip and contrast check; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

466. **Five Shadow Recipes In One Page — A Chart Detail View**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a chart detail view,
                   protect the change that matters and its source.
   - Fix: Define one or two elevation steps tied to real layers. Use a table fallback plus a keyboard
          tooltip and contrast check; the guard is: A user can tell what is above what.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

467. **Three Font Families For No Reason — A Chart Detail View**
   - Why it fails: Extra faces add requests and dilute voice. For a chart detail view, protect the
                   change that matters and its source.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a table fallback plus
          a keyboard tooltip and contrast check; the guard is: Each family has a specific job
          and fallback.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

468. **A Centered Hero With Two Buttons By Default — A Chart Detail View**
   - Why it fails: The default layout avoids deciding what the product actually does. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Let the product mechanism determine the first viewport. Use a table fallback plus a keyboard
          tooltip and contrast check; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

469. **Fake Browser Chrome As Decoration — A Chart Detail View**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: The visual can be traced to a
          shipped or specified behavior.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

470. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Chart Detail View**
   - Why it fails: Competing fixed layers steal space from the content. For a chart detail view, protect
                   the change that matters and its source.
   - Fix: Keep at most one persistent navigation aid. Use a table fallback plus a keyboard tooltip and
          contrast check; the guard is: The primary content still fits at 320px and 200% zoom.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

471. **A Modal For A Lightweight Menu — A Chart Detail View**
   - Why it fails: A modal interrupts the task for a few links. For a chart detail view, protect the
                   change that matters and its source.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: Focus and context are not trapped
          unnecessarily.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

472. **A Toast For Every Success — A Chart Detail View**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Change the underlying view and reserve live regions for status. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: The result is visible after the
          toast disappears.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

473. **Disabled Submit As The Only Validation — A Chart Detail View**
   - Why it fails: Users cannot discover what is wrong or recover. For a chart detail view, protect the
                   change that matters and its source.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a table fallback
          plus a keyboard tooltip and contrast check; the guard is: Keyboard and screen-reader
          users get the same error detail.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

474. **Arbitrary Tailwind Values Everywhere — A Chart Detail View**
   - Why it fails: One-off values erode the token system and make themes brittle. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

475. **Unlabeled Icon-Only Buttons — A Chart Detail View**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a chart detail view, protect the change that matters
                   and its source.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a table
          fallback plus a keyboard tooltip and contrast check; the guard is: A screen reader
          says what the control does.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

476. **A Chart With A Rainbow And No Lightness Discipline — A Chart Detail View**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a chart detail view,
                   protect the change that matters and its source.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: A grayscale print still reveals
          the trend.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

477. **A Table Forced Into Horizontal Scroll On Mobile — A Chart Detail View**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a table fallback
          plus a keyboard tooltip and contrast check; the guard is: The task can be completed
          at 320px.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

478. **Decorative Numbers With No Sequence — A Chart Detail View**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a chart detail
                   view, protect the change that matters and its source.
   - Fix: Use real values with units and sources or replace with a structural index. Use a table
          fallback plus a keyboard tooltip and contrast check; the guard is: A reader can tell
          what the numbers mean.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

479. **A Carousel That Hides The Primary Action — A Chart Detail View**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a chart
                   detail view, protect the change that matters and its source.
   - Fix: Use a static, ordered presentation with one visible action. Use a table fallback plus a
          keyboard tooltip and contrast check; the guard is: The action is present without
          waiting or guessing.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

480. **A Signature Copied From A Trend List — A Chart Detail View**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a chart detail view,
                   protect the change that matters and its source.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a table
          fallback plus a keyboard tooltip and contrast check; the guard is: The swap test
          fails for a competitor.
   - Context intervention: annotate the key change, include units/source, and offer a nonvisual summary.

## A Command Palette

For a command palette, protect one matched command and its consequence. The stress case that exposes
lazy defaults is ambiguous synonyms, 500 results, and a destructive command.

481. **Three Equal Feature Cards As The Whole Argument — A Command Palette**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   command palette, protect one matched command and its consequence.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: A reader can explain why
          one point follows another.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

482. **A Purple-To-Indigo Gradient Wash — A Command Palette**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: Each hue has a named job
          in the brief.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

483. **Glassmorphism On Every Panel — A Command Palette**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Use opaque surfaces with one elevation language. Use a type/arrow/enter keyboard test plus a
          no-results screenshot; the guard is: Text remains legible over every approved
          background.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

484. **All-Caps Eyebrows Above Every Heading — A Command Palette**
   - Why it fails: Repeated caps add noise without adding information. For a command palette, protect
                   one matched command and its consequence.
   - Fix: Use the eyebrow only where it names a category or step. Use a type/arrow/enter keyboard test
          plus a no-results screenshot; the guard is: Removing it does not make a section
          unclear.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

485. **Middle-Dot Meta Strings Everywhere — A Command Palette**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a
          type/arrow/enter keyboard test plus a no-results screenshot; the guard is: Each item
          answers a reader question.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

486. **An Arrow On Every Link — A Command Palette**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Reserve directional marks for navigation or a real next step. Use a type/arrow/enter keyboard
          test plus a no-results screenshot; the guard is: Inline text links read cleanly.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

487. **Typographic Polish As The Only Identity — A Command Palette**
   - Why it fails: Typography alone rarely creates specificity. For a command palette, protect one
                   matched command and its consequence.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: The headline still makes
          sense read aloud without styling.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

488. **Emoji As Interface Icons — A Command Palette**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Use one accessible icon set with consistent labels. Use a type/arrow/enter keyboard test plus
          a no-results screenshot; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

489. **Fade-Up On Every Section — A Command Palette**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Animate one meaningful transition and keep the rest static. Use a type/arrow/enter keyboard
          test plus a no-results screenshot; the guard is: Reduced motion leaves the reading
          path intact.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

490. **Hover Lift On Every Card — A Command Palette**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Use hover feedback only on real controls and links. Use a type/arrow/enter keyboard test plus
          a no-results screenshot; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

491. **Invented 99.9% Proof — A Command Palette**
   - Why it fails: Unsupported precision destroys trust instantly. For a command palette, protect one
                   matched command and its consequence.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a type/arrow/enter keyboard
          test plus a no-results screenshot; the guard is: A reviewer can find the denominator
          and source.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

492. **Placeholder Text Used As A Label — A Command Palette**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a command palette,
                   protect one matched command and its consequence.
   - Fix: Use a persistent label plus concise helper text. Use a type/arrow/enter keyboard test plus a
          no-results screenshot; the guard is: The field remains understandable when filled.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

493. **Color As The Only State Cue — A Command Palette**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   command palette, protect one matched command and its consequence.
   - Fix: Pair color with text, icon, shape, or position. Use a type/arrow/enter keyboard test plus a
          no-results screenshot; the guard is: A grayscale screenshot still communicates
          state.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

494. **Outline:None With No Replacement — A Command Palette**
   - Why it fails: It removes the keyboard user's location. For a command palette, protect one matched
                   command and its consequence.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a type/arrow/enter keyboard
          test plus a no-results screenshot; the guard is: Tab reaches every control visibly.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

495. **Pure Black Dark Mode With Neon Glow — A Command Palette**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a command palette, protect
                   one matched command and its consequence.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a type/arrow/enter keyboard test
          plus a no-results screenshot; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

496. **Five Shadow Recipes In One Page — A Command Palette**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a command palette,
                   protect one matched command and its consequence.
   - Fix: Define one or two elevation steps tied to real layers. Use a type/arrow/enter keyboard test
          plus a no-results screenshot; the guard is: A user can tell what is above what.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

497. **Three Font Families For No Reason — A Command Palette**
   - Why it fails: Extra faces add requests and dilute voice. For a command palette, protect one matched
                   command and its consequence.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: Each family has a specific
          job and fallback.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

498. **A Centered Hero With Two Buttons By Default — A Command Palette**
   - Why it fails: The default layout avoids deciding what the product actually does. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Let the product mechanism determine the first viewport. Use a type/arrow/enter keyboard test
          plus a no-results screenshot; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

499. **Fake Browser Chrome As Decoration — A Command Palette**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: The visual can be traced
          to a shipped or specified behavior.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

500. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Command Palette**
   - Why it fails: Competing fixed layers steal space from the content. For a command palette, protect
                   one matched command and its consequence.
   - Fix: Keep at most one persistent navigation aid. Use a type/arrow/enter keyboard test plus a no-
          results screenshot; the guard is: The primary content still fits at 320px and 200%
          zoom.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

501. **A Modal For A Lightweight Menu — A Command Palette**
   - Why it fails: A modal interrupts the task for a few links. For a command palette, protect one
                   matched command and its consequence.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: Focus and context are not
          trapped unnecessarily.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

502. **A Toast For Every Success — A Command Palette**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Change the underlying view and reserve live regions for status. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: The result is visible
          after the toast disappears.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

503. **Disabled Submit As The Only Validation — A Command Palette**
   - Why it fails: Users cannot discover what is wrong or recover. For a command palette, protect one
                   matched command and its consequence.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a
          type/arrow/enter keyboard test plus a no-results screenshot; the guard is: Keyboard
          and screen-reader users get the same error detail.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

504. **Arbitrary Tailwind Values Everywhere — A Command Palette**
   - Why it fails: One-off values erode the token system and make themes brittle. For a command palette,
                   protect one matched command and its consequence.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a type/arrow/enter keyboard
          test plus a no-results screenshot; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

505. **Unlabeled Icon-Only Buttons — A Command Palette**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a command palette, protect one matched command and its
                   consequence.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a
          type/arrow/enter keyboard test plus a no-results screenshot; the guard is: A screen
          reader says what the control does.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

506. **A Chart With A Rainbow And No Lightness Discipline — A Command Palette**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a command palette,
                   protect one matched command and its consequence.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: A grayscale print still
          reveals the trend.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

507. **A Table Forced Into Horizontal Scroll On Mobile — A Command Palette**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a type/arrow/enter
          keyboard test plus a no-results screenshot; the guard is: The task can be completed
          at 320px.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

508. **Decorative Numbers With No Sequence — A Command Palette**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Use real values with units and sources or replace with a structural index. Use a
          type/arrow/enter keyboard test plus a no-results screenshot; the guard is: A reader
          can tell what the numbers mean.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

509. **A Carousel That Hides The Primary Action — A Command Palette**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a command
                   palette, protect one matched command and its consequence.
   - Fix: Use a static, ordered presentation with one visible action. Use a type/arrow/enter keyboard
          test plus a no-results screenshot; the guard is: The action is present without
          waiting or guessing.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

510. **A Signature Copied From A Trend List — A Command Palette**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a command palette,
                   protect one matched command and its consequence.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a
          type/arrow/enter keyboard test plus a no-results screenshot; the guard is: The swap
          test fails for a competitor.
   - Context intervention: rank by recent and safe actions, expose scope, and require confirmation for
                           destructive commands.

## A Multi-Step Wizard

For a multi-step wizard, protect one decision per step and a truthful summary. The stress case that
exposes lazy defaults is back navigation with lost data, a long review, and a failed final submit.

511. **Three Equal Feature Cards As The Whole Argument — A Multi-Step Wizard**
   - Why it fails: Equal cards flatten cause, consequence, and proof into interchangeable claims. For a
                   multi-step wizard, protect one decision per step and a truthful
                   summary.
   - Fix: Sequence the argument: mechanism, consequence, evidence, then action. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: A reader can
          explain why one point follows another.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

512. **A Purple-To-Indigo Gradient Wash — A Multi-Step Wizard**
   - Why it fails: A trend gradient often replaces a color decision tied to the subject. For a multi-
                   step wizard, protect one decision per step and a truthful summary.
   - Fix: Derive a palette from real materials, artifacts, or semantic states. Use a back/forward/resume
          walk plus a final review screenshot; the guard is: Each hue has a named job in the
          brief.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

513. **Glassmorphism On Every Panel — A Multi-Step Wizard**
   - Why it fails: Transparency reduces contrast and makes elevation inconsistent. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Use opaque surfaces with one elevation language. Use a back/forward/resume walk plus a final
          review screenshot; the guard is: Text remains legible over every approved
          background.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

514. **All-Caps Eyebrows Above Every Heading — A Multi-Step Wizard**
   - Why it fails: Repeated caps add noise without adding information. For a multi-step wizard, protect
                   one decision per step and a truthful summary.
   - Fix: Use the eyebrow only where it names a category or step. Use a back/forward/resume walk plus a
          final review screenshot; the guard is: Removing it does not make a section unclear.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

515. **Middle-Dot Meta Strings Everywhere — A Multi-Step Wizard**
   - Why it fails: Decorative separators imitate editorial density without real metadata. For a multi-
                   step wizard, protect one decision per step and a truthful summary.
   - Fix: Use structured metadata only when date, author, or source changes a decision. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: Each item
          answers a reader question.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

516. **An Arrow On Every Link — A Multi-Step Wizard**
   - Why it fails: The arrow stops signaling direction and becomes visual stutter. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Reserve directional marks for navigation or a real next step. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: Inline text links read cleanly.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

517. **Typographic Polish As The Only Identity — A Multi-Step Wizard**
   - Why it fails: Typography alone rarely creates specificity. For a multi-step wizard, protect one
                   decision per step and a truthful summary.
   - Fix: Write a claim that names the subject, mechanism, or consequence. Use a back/forward/resume
          walk plus a final review screenshot; the guard is: The headline still makes sense
          read aloud without styling.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

518. **Emoji As Interface Icons — A Multi-Step Wizard**
   - Why it fails: Emoji render differently across platforms and carry unintended tone. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Use one accessible icon set with consistent labels. Use a back/forward/resume walk plus a
          final review screenshot; the guard is: Every icon has a text alternative where
          needed.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

519. **Fade-Up On Every Section — A Multi-Step Wizard**
   - Why it fails: Repeated entrance motion slows reading and signals no state change. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Animate one meaningful transition and keep the rest static. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: Reduced motion leaves the reading path
          intact.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

520. **Hover Lift On Every Card — A Multi-Step Wizard**
   - Why it fails: Universal lift makes every item seem interactive and equally important. For a multi-
                   step wizard, protect one decision per step and a truthful summary.
   - Fix: Use hover feedback only on real controls and links. Use a back/forward/resume walk plus a
          final review screenshot; the guard is: Pointer and keyboard behavior agree.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

521. **Invented 99.9% Proof — A Multi-Step Wizard**
   - Why it fails: Unsupported precision destroys trust instantly. For a multi-step wizard, protect one
                   decision per step and a truthful summary.
   - Fix: Replace with a sourced, dated, and scoped claim or remove it. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: A reviewer can find the denominator
          and source.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

522. **Placeholder Text Used As A Label — A Multi-Step Wizard**
   - Why it fails: Placeholder labels vanish and fail autofill and translation. For a multi-step wizard,
                   protect one decision per step and a truthful summary.
   - Fix: Use a persistent label plus concise helper text. Use a back/forward/resume walk plus a final
          review screenshot; the guard is: The field remains understandable when filled.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

523. **Color As The Only State Cue — A Multi-Step Wizard**
   - Why it fails: Color vision, forced colors, and low-contrast displays can erase the meaning. For a
                   multi-step wizard, protect one decision per step and a truthful
                   summary.
   - Fix: Pair color with text, icon, shape, or position. Use a back/forward/resume walk plus a final
          review screenshot; the guard is: A grayscale screenshot still communicates state.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

524. **Outline:None With No Replacement — A Multi-Step Wizard**
   - Why it fails: It removes the keyboard user's location. For a multi-step wizard, protect one
                   decision per step and a truthful summary.
   - Fix: Style :focus-visible with a high-contrast outline or ring. Use a back/forward/resume walk plus
          a final review screenshot; the guard is: Tab reaches every control visibly.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

525. **Pure Black Dark Mode With Neon Glow — A Multi-Step Wizard**
   - Why it fails: Extreme contrast and bloom cause halation and fatigue. For a multi-step wizard,
                   protect one decision per step and a truthful summary.
   - Fix: Re-derive surfaces and accents with measured contrast. Use a back/forward/resume walk plus a
          final review screenshot; the guard is: Body, muted, and disabled text all pass.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

526. **Five Shadow Recipes In One Page — A Multi-Step Wizard**
   - Why it fails: Multiple shadows make elevation impossible to interpret. For a multi-step wizard,
                   protect one decision per step and a truthful summary.
   - Fix: Define one or two elevation steps tied to real layers. Use a back/forward/resume walk plus a
          final review screenshot; the guard is: A user can tell what is above what.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

527. **Three Font Families For No Reason — A Multi-Step Wizard**
   - Why it fails: Extra faces add requests and dilute voice. For a multi-step wizard, protect one
                   decision per step and a truthful summary.
   - Fix: Choose one text face and, only if needed, one display or mono face. Use a back/forward/resume
          walk plus a final review screenshot; the guard is: Each family has a specific job
          and fallback.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

528. **A Centered Hero With Two Buttons By Default — A Multi-Step Wizard**
   - Why it fails: The default layout avoids deciding what the product actually does. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Let the product mechanism determine the first viewport. Use a back/forward/resume walk plus a
          final review screenshot; the guard is: A stranger can name the product's job in
          three seconds.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

529. **Fake Browser Chrome As Decoration — A Multi-Step Wizard**
   - Why it fails: It presents an illustration as evidence without a real artifact. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Show a real, captioned product screenshot or an honest diagram. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: The visual can be traced to a shipped
          or specified behavior.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

530. **Sticky Header, Sticky Sidebar, And Sticky Cta Together — A Multi-Step Wizard**
   - Why it fails: Competing fixed layers steal space from the content. For a multi-step wizard, protect
                   one decision per step and a truthful summary.
   - Fix: Keep at most one persistent navigation aid. Use a back/forward/resume walk plus a final review
          screenshot; the guard is: The primary content still fits at 320px and 200% zoom.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

531. **A Modal For A Lightweight Menu — A Multi-Step Wizard**
   - Why it fails: A modal interrupts the task for a few links. For a multi-step wizard, protect one
                   decision per step and a truthful summary.
   - Fix: Use an inline disclosure, navigation region, or non-modal popover. Use a back/forward/resume
          walk plus a final review screenshot; the guard is: Focus and context are not trapped
          unnecessarily.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

532. **A Toast For Every Success — A Multi-Step Wizard**
   - Why it fails: Transient messages hide outcomes and create announcement noise. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Change the underlying view and reserve live regions for status. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: The result is visible after the toast
          disappears.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

533. **Disabled Submit As The Only Validation — A Multi-Step Wizard**
   - Why it fails: Users cannot discover what is wrong or recover. For a multi-step wizard, protect one
                   decision per step and a truthful summary.
   - Fix: Keep submit available, validate at a sensible moment, and explain errors. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: Keyboard and
          screen-reader users get the same error detail.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

534. **Arbitrary Tailwind Values Everywhere — A Multi-Step Wizard**
   - Why it fails: One-off values erode the token system and make themes brittle. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Promote repeated values to semantic tokens or a small scale. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: A theme swap changes roles, not
          hundreds of classes.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

535. **Unlabeled Icon-Only Buttons — A Multi-Step Wizard**
   - Why it fails: The control's purpose is invisible to assistive technology and often to sighted
                   users. For a multi-step wizard, protect one decision per step and
                   a truthful summary.
   - Fix: Add an accessible name and consider a visible label for high-risk actions. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: A screen
          reader says what the control does.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

536. **A Chart With A Rainbow And No Lightness Discipline — A Multi-Step Wizard**
   - Why it fails: Many hues without an ordering cue make comparison harder. For a multi-step wizard,
                   protect one decision per step and a truthful summary.
   - Fix: Use lightness, one accent, direct labels, and a table fallback. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: A grayscale print still reveals the
          trend.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

537. **A Table Forced Into Horizontal Scroll On Mobile — A Multi-Step Wizard**
   - Why it fails: Hidden columns destroy comparison and often hide the primary action. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Choose key columns, reflow rows, or provide a deliberate detail view. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: The task can
          be completed at 320px.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

538. **Decorative Numbers With No Sequence — A Multi-Step Wizard**
   - Why it fails: Numbers imply measurement but supply no scale, source, or order. For a multi-step
                   wizard, protect one decision per step and a truthful summary.
   - Fix: Use real values with units and sources or replace with a structural index. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: A reader can
          tell what the numbers mean.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

539. **A Carousel That Hides The Primary Action — A Multi-Step Wizard**
   - Why it fails: Auto-advancing content buries the decision and fights keyboard focus. For a multi-
                   step wizard, protect one decision per step and a truthful summary.
   - Fix: Use a static, ordered presentation with one visible action. Use a back/forward/resume walk
          plus a final review screenshot; the guard is: The action is present without waiting
          or guessing.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.

540. **A Signature Copied From A Trend List — A Multi-Step Wizard**
   - Why it fails: A borrowed signature makes the work generic despite polish. For a multi-step wizard,
                   protect one decision per step and a truthful summary.
   - Fix: Derive one memorable decision from the subject's artifacts or constraints. Use a
          back/forward/resume walk plus a final review screenshot; the guard is: The swap test
          fails for a competitor.
   - Context intervention: persist state, show a compact review, and keep the final consequence
                           explicit.
