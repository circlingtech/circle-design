# Appendix: Design Vocabulary

A shared vocabulary keeps critique specific. Each term is paired with a decision, a check, a misuse to
avoid, and applied examples in real interface contexts.

| Term | Working definition | Decision it changes |
| --- | --- | --- |
| Accent | A scarce color reserved for one or two meaningful jobs. | Reserve the accent for one meaningful action or state per viewport. |
| Affordance | A cue that suggests how an object can be used. | Make the interactive shape and label agree with the actual behavior. |
| Anti-slop | A tell that appears because it is a default, not a decision. | Name the default tell before proposing a replacement. |
| ARIA | Accessible Rich Internet Markup: semantics added only where HTML falls short. | Add only the semantics native HTML cannot express. |
| Baseline grid | A repeating vertical rhythm that aligns type and spacing across a page. | Align recurring vertical gaps to one rhythm. |
| Breakpoint | The content width where a layout must change, not a device name. | Trigger layout change at an observed content failure. |
| Chanel rule | Remove one accessory before shipping; decoration must earn its place. | Remove one accessory after the design feels finished. |
| Color token | A named custom property that expresses a role, not a hue. | Name colors by role and expose only semantic tokens to components. |
| Compositor | The browser layer where transform and opacity changes run cheaply. | Animate transform and opacity for cheap, predictable movement. |
| Container query | A size query against a container instead of the viewport. | Let a component respond to its own available inline size. |
| Contrast ratio | The WCAG luminance relationship between two colors, from 1:1 to 21:1. | Measure the luminance relationship for every text/state pair. |
| Design plan | A one-page record of subject, tokens, layout, signature, and principles. | Write the subject, mode, signature, and constraints before code. |
| Design system | Shared tokens, primitives, patterns, and rules that a team builds against. | Share tokens, primitives, patterns, and rules across teams. |
| Empty state | The first screen a user sees when there is no data yet. | Explain the first useful object and one way to create it. |
| Focus-visible | The keyboard-only focus style that pointer interaction does not trigger. | Give keyboard focus a high-contrast, non-destructive indicator. |
| Hierarchy | The order in which size, weight, space, and color ask the eye to read. | Order importance through size, weight, space, and color. |
| Hit area | The full pointer target of a control, including padding. | Make the full target at least 44px, including padding. |
| Information scent | How well a label predicts what a link or control will do. | Use labels and previews that predict the destination. |
| Landmark | A semantic region such as main, nav, or footer that assistive tech can jump between. | Expose main, nav, header, and footer regions semantically. |
| Line length | The character count of a text line; body copy aims for 45 to 75. | Keep body measure between roughly 45 and 75 characters. |
| Mode | The surface class: Persuade, Operate, Read, or Experience. | Choose Persuade, Operate, Read, or Experience from the visitor's job. |
| Motion | Change over time used to explain state, hierarchy, or expression. | Use change over time to explain state, hierarchy, or expression. |
| OKLCH | A perceptual color space with lightness, chroma, and hue axes. | Use perceptual lightness and chroma to build predictable color ramps. |
| Progressive disclosure | Revealing detail only when the task needs it. | Reveal detail only when the task needs it. |
| Reflow | Content re-arranging at narrow widths without horizontal scrolling. | Preserve content and actions at narrow widths and high zoom. |
| Semantic token | A token named for the job it does, not the value it holds. | Name tokens for their role, not their current value. |
| Signature | The one memorable decision the rest of the design supports. | Choose one memorable decision the rest of the page supports. |
| State matrix | The full set of default, hover, focus, disabled, loading, error, and empty states. | Define default, interaction, async, and content states as one contract. |
| Surface mode | The job of a screen: persuade, operate, read, or experience. | Assign one primary job to each screen or section. |
| Swap test | Replacing the brand with a competitor's to test whether the design is specific. | Replace the brand and ask whether the design still fits a competitor. |
| Tabular numerals | Fixed-width digits that keep columns aligned as values change. | Use fixed-width digits where values align or update. |
| Touch target | The finger-sized interactive area of a control, at least 44 by 44 pixels. | Size the physical interactive area for fingers, not just the icon. |
| View transition | A browser-coordinated animation between DOM states. | Coordinate one DOM change with a browser-managed transition. |
| WCAG | The Web Content Accessibility Guidelines. | Use the guidelines as a floor for perceivable, operable, understandable, robust UI. |

## Applied glossary

### Accent

A scarce color reserved for one or two meaningful jobs.

- Decision: Reserve the accent for one meaningful action or state per viewport.
- Check: Count its uses and remove any decorative duplicate.
- Avoid: using it as a background wash
- For a landing page, reserve the accent for one meaningful action or state per viewport. Protect the
      product mechanism and one conversion; stress it with a long headline, missing screenshot,
      and three competing CTAs; use a first-viewport screenshot at 320px and 1280px plus a three-
      second test with a stranger.
- For a dashboard, reserve the accent for one meaningful action or state per viewport. Protect the top
      exception and the next safe action; stress it with a spike day with 10,000 rows and one
      stale value; use a keyboard walk through the exception queue and a screenshot with real
      data.
- For a documentation article, reserve the accent for one meaningful action or state per viewport.
      Protect one narrow question and a working answer; stress it with a long code sample,
      multiple versions, and a missing prerequisite; use a task-completion walk with a first-time
      reader plus copy/paste of the example.

### Affordance

A cue that suggests how an object can be used.

- Decision: Make the interactive shape and label agree with the actual behavior.
- Check: Ask a first-time user what they expect before they click.
- Avoid: styling static text like a control
- For a pricing table, make the interactive shape and label agree with the actual behavior. Protect a
      defensible comparison and one decision; stress it with translated plan names, long feature
      labels, and a discounted annual price; use a side-by-side read at 320px plus a contrast and
      alignment check.
- For an onboarding flow, make the interactive shape and label agree with the actual behavior. Protect
      one meaningful first success; stress it with an interrupted session, invalid import, and a
      skipped permission; use a fresh-account walkthrough plus a resume-from-error test.
- For a settings screen, make the interactive shape and label agree with the actual behavior. Protect a
      safe change and its consequence; stress it with unsaved changes, a destructive toggle, and a
      long permission label; use a save/cancel keyboard walk plus a screen-reader spot-check.

### Anti-slop

A tell that appears because it is a default, not a decision.

- Decision: Name the default tell before proposing a replacement.
- Check: Compare against the generic answer to the same prompt.
- Avoid: adding another trend to hide the first one
- For a checkout, name the default tell before proposing a replacement. Protect the exact purchase and a
      recoverable payment; stress it with a declined card, a changed shipping estimate, and a long
      address; use an end-to-end purchase with failed payment and a 320px screenshot.
- For a search results view, name the default tell before proposing a replacement. Protect the best next
      result and why it matched; stress it with zero results, 10,000 results, and a 120-character
      title; use a query log plus screenshots for zero, one, and many results.
- For a mobile drawer, name the default tell before proposing a replacement. Protect one temporary task
      and a clear exit; stress it with a tall keyboard, a long menu, and a background scroll; use
      a 320px touch walk with Escape, focus return, and reduced motion enabled.

### ARIA

Accessible Rich Internet Markup: semantics added only where HTML falls short.

- Decision: Add only the semantics native HTML cannot express.
- Check: Inspect the accessibility tree after removing unnecessary roles.
- Avoid: using roles to patch div soup
- For an empty workspace, add only the semantics native HTML cannot express. Protect the first useful
      object and the reason to create it; stress it with no projects, no teammates, and an
      invitation pending; use a first-run screenshot plus a keyboard path to the first object.
- For an error recovery screen, add only the semantics native HTML cannot express. Protect what failed,
      what survived, and the next action; stress it with offline retry, a 500 response, and a
      partially saved form; use a forced-error test plus a screen-reader announcement check.
- For a data-heavy table, add only the semantics native HTML cannot express. Protect the row that needs
      action and the column that explains it; stress it with 40 columns, a 64-character cell, and
      a mixed-status sort; use a keyboard sort/filter walk plus 200% zoom and a screen-reader
      table check.

### Baseline grid

A repeating vertical rhythm that aligns type and spacing across a page.

- Decision: Align recurring vertical gaps to one rhythm.
- Check: Overlay the scale and inspect headings, cards, and form rows.
- Avoid: mixing arbitrary top margins
- For a portfolio case study, align recurring vertical gaps to one rhythm. Protect one artifact and the
      studio's specific decision; stress it with a huge image, a long caption, and slow media; use
      a scroll recording plus a Lighthouse trace and a three-second impression test.
- For a notification center, align recurring vertical gaps to one rhythm. Protect unread items that
      require action and those that do not; stress it with 50 queued events, one destructive
      action, and a duplicate alert; use a polite-live-region test plus a keyboard clear/archive
      walk.
- For a form with validation, align recurring vertical gaps to one rhythm. Protect one correct
      submission and a recoverable mistake; stress it with autofill, a server error, and a screen-
      reader-only label; use a keyboard-only submit with invalid, valid, and server-rejected
      input.

### Breakpoint

The content width where a layout must change, not a device name.

- Decision: Trigger layout change at an observed content failure.
- Check: Resize slowly and record the failing width.
- Avoid: copying device widths from a framework
- For a chart detail view, trigger layout change at an observed content failure. Protect the change that
      matters and its source; stress it with missing data, an outlier, and a rainbow legend; use a
      table fallback plus a keyboard tooltip and contrast check.
- For a command palette, trigger layout change at an observed content failure. Protect one matched
      command and its consequence; stress it with ambiguous synonyms, 500 results, and a
      destructive command; use a type/arrow/enter keyboard test plus a no-results screenshot.
- For a multi-step wizard, trigger layout change at an observed content failure. Protect one decision
      per step and a truthful summary; stress it with back navigation with lost data, a long
      review, and a failed final submit; use a back/forward/resume walk plus a final review
      screenshot.

### Chanel rule

Remove one accessory before shipping; decoration must earn its place.

- Decision: Remove one accessory after the design feels finished.
- Check: Compare before/after screenshots and keep the clearer one.
- Avoid: removing a functional cue instead of decoration
- For a landing page, remove one accessory after the design feels finished. Protect the product
      mechanism and one conversion; stress it with a long headline, missing screenshot, and three
      competing CTAs; use a first-viewport screenshot at 320px and 1280px plus a three-second test
      with a stranger.
- For a dashboard, remove one accessory after the design feels finished. Protect the top exception and
      the next safe action; stress it with a spike day with 10,000 rows and one stale value; use a
      keyboard walk through the exception queue and a screenshot with real data.
- For a documentation article, remove one accessory after the design feels finished. Protect one narrow
      question and a working answer; stress it with a long code sample, multiple versions, and a
      missing prerequisite; use a task-completion walk with a first-time reader plus copy/paste of
      the example.

### Color token

A named custom property that expresses a role, not a hue.

- Decision: Name colors by role and expose only semantic tokens to components.
- Check: Swap a theme and check that no component knows a hex value.
- Avoid: hard-coding state colors in a component
- For a pricing table, name colors by role and expose only semantic tokens to components. Protect a
      defensible comparison and one decision; stress it with translated plan names, long feature
      labels, and a discounted annual price; use a side-by-side read at 320px plus a contrast and
      alignment check.
- For an onboarding flow, name colors by role and expose only semantic tokens to components. Protect one
      meaningful first success; stress it with an interrupted session, invalid import, and a
      skipped permission; use a fresh-account walkthrough plus a resume-from-error test.
- For a settings screen, name colors by role and expose only semantic tokens to components. Protect a
      safe change and its consequence; stress it with unsaved changes, a destructive toggle, and a
      long permission label; use a save/cancel keyboard walk plus a screen-reader spot-check.

### Compositor

The browser layer where transform and opacity changes run cheaply.

- Decision: Animate transform and opacity for cheap, predictable movement.
- Check: Check the performance trace for layout and paint work.
- Avoid: animating top, left, or width on every frame
- For a checkout, animate transform and opacity for cheap, predictable movement. Protect the exact
      purchase and a recoverable payment; stress it with a declined card, a changed shipping
      estimate, and a long address; use an end-to-end purchase with failed payment and a 320px
      screenshot.
- For a search results view, animate transform and opacity for cheap, predictable movement. Protect the
      best next result and why it matched; stress it with zero results, 10,000 results, and a
      120-character title; use a query log plus screenshots for zero, one, and many results.
- For a mobile drawer, animate transform and opacity for cheap, predictable movement. Protect one
      temporary task and a clear exit; stress it with a tall keyboard, a long menu, and a
      background scroll; use a 320px touch walk with Escape, focus return, and reduced motion
      enabled.

### Container query

A size query against a container instead of the viewport.

- Decision: Let a component respond to its own available inline size.
- Check: Place the component in a sidebar and a full-width region.
- Avoid: using viewport breakpoints for a reusable widget
- For an empty workspace, let a component respond to its own available inline size. Protect the first
      useful object and the reason to create it; stress it with no projects, no teammates, and an
      invitation pending; use a first-run screenshot plus a keyboard path to the first object.
- For an error recovery screen, let a component respond to its own available inline size. Protect what
      failed, what survived, and the next action; stress it with offline retry, a 500 response,
      and a partially saved form; use a forced-error test plus a screen-reader announcement check.
- For a data-heavy table, let a component respond to its own available inline size. Protect the row that
      needs action and the column that explains it; stress it with 40 columns, a 64-character
      cell, and a mixed-status sort; use a keyboard sort/filter walk plus 200% zoom and a screen-
      reader table check.

### Contrast ratio

The WCAG luminance relationship between two colors, from 1:1 to 21:1.

- Decision: Measure the luminance relationship for every text/state pair.
- Check: Run the contrast check and screenshot hover/focus states.
- Avoid: trusting a visual guess on translucent surfaces
- For a portfolio case study, measure the luminance relationship for every text/state pair. Protect one
      artifact and the studio's specific decision; stress it with a huge image, a long caption,
      and slow media; use a scroll recording plus a Lighthouse trace and a three-second impression
      test.
- For a notification center, measure the luminance relationship for every text/state pair. Protect
      unread items that require action and those that do not; stress it with 50 queued events, one
      destructive action, and a duplicate alert; use a polite-live-region test plus a keyboard
      clear/archive walk.
- For a form with validation, measure the luminance relationship for every text/state pair. Protect one
      correct submission and a recoverable mistake; stress it with autofill, a server error, and a
      screen-reader-only label; use a keyboard-only submit with invalid, valid, and server-
      rejected input.

### Design plan

A one-page record of subject, tokens, layout, signature, and principles.

- Decision: Write the subject, mode, signature, and constraints before code.
- Check: Point to the visible consequence of each recorded decision.
- Avoid: filling the template after implementation
- For a chart detail view, write the subject, mode, signature, and constraints before code. Protect the
      change that matters and its source; stress it with missing data, an outlier, and a rainbow
      legend; use a table fallback plus a keyboard tooltip and contrast check.
- For a command palette, write the subject, mode, signature, and constraints before code. Protect one
      matched command and its consequence; stress it with ambiguous synonyms, 500 results, and a
      destructive command; use a type/arrow/enter keyboard test plus a no-results screenshot.
- For a multi-step wizard, write the subject, mode, signature, and constraints before code. Protect one
      decision per step and a truthful summary; stress it with back navigation with lost data, a
      long review, and a failed final submit; use a back/forward/resume walk plus a final review
      screenshot.

### Design system

Shared tokens, primitives, patterns, and rules that a team builds against.

- Decision: Share tokens, primitives, patterns, and rules across teams.
- Check: Build one component from the system without private overrides.
- Avoid: calling a component folder a system
- For a landing page, share tokens, primitives, patterns, and rules across teams. Protect the product
      mechanism and one conversion; stress it with a long headline, missing screenshot, and three
      competing CTAs; use a first-viewport screenshot at 320px and 1280px plus a three-second test
      with a stranger.
- For a dashboard, share tokens, primitives, patterns, and rules across teams. Protect the top exception
      and the next safe action; stress it with a spike day with 10,000 rows and one stale value;
      use a keyboard walk through the exception queue and a screenshot with real data.
- For a documentation article, share tokens, primitives, patterns, and rules across teams. Protect one
      narrow question and a working answer; stress it with a long code sample, multiple versions,
      and a missing prerequisite; use a task-completion walk with a first-time reader plus
      copy/paste of the example.

### Empty state

The first screen a user sees when there is no data yet.

- Decision: Explain the first useful object and one way to create it.
- Check: Load a fresh account with no sample data.
- Avoid: showing only a decorative illustration
- For a pricing table, explain the first useful object and one way to create it. Protect a defensible
      comparison and one decision; stress it with translated plan names, long feature labels, and
      a discounted annual price; use a side-by-side read at 320px plus a contrast and alignment
      check.
- For an onboarding flow, explain the first useful object and one way to create it. Protect one
      meaningful first success; stress it with an interrupted session, invalid import, and a
      skipped permission; use a fresh-account walkthrough plus a resume-from-error test.
- For a settings screen, explain the first useful object and one way to create it. Protect a safe change
      and its consequence; stress it with unsaved changes, a destructive toggle, and a long
      permission label; use a save/cancel keyboard walk plus a screen-reader spot-check.

### Focus-visible

The keyboard-only focus style that pointer interaction does not trigger.

- Decision: Give keyboard focus a high-contrast, non-destructive indicator.
- Check: Tab across every surface without a mouse.
- Avoid: removing outlines without a replacement
- For a checkout, give keyboard focus a high-contrast, non-destructive indicator. Protect the exact
      purchase and a recoverable payment; stress it with a declined card, a changed shipping
      estimate, and a long address; use an end-to-end purchase with failed payment and a 320px
      screenshot.
- For a search results view, give keyboard focus a high-contrast, non-destructive indicator. Protect the
      best next result and why it matched; stress it with zero results, 10,000 results, and a
      120-character title; use a query log plus screenshots for zero, one, and many results.
- For a mobile drawer, give keyboard focus a high-contrast, non-destructive indicator. Protect one
      temporary task and a clear exit; stress it with a tall keyboard, a long menu, and a
      background scroll; use a 320px touch walk with Escape, focus return, and reduced motion
      enabled.

### Hierarchy

The order in which size, weight, space, and color ask the eye to read.

- Decision: Order importance through size, weight, space, and color.
- Check: Squint at the view and name the first three things you notice.
- Avoid: making every section bold
- For an empty workspace, order importance through size, weight, space, and color. Protect the first
      useful object and the reason to create it; stress it with no projects, no teammates, and an
      invitation pending; use a first-run screenshot plus a keyboard path to the first object.
- For an error recovery screen, order importance through size, weight, space, and color. Protect what
      failed, what survived, and the next action; stress it with offline retry, a 500 response,
      and a partially saved form; use a forced-error test plus a screen-reader announcement check.
- For a data-heavy table, order importance through size, weight, space, and color. Protect the row that
      needs action and the column that explains it; stress it with 40 columns, a 64-character
      cell, and a mixed-status sort; use a keyboard sort/filter walk plus 200% zoom and a screen-
      reader table check.

### Hit area

The full pointer target of a control, including padding.

- Decision: Make the full target at least 44px, including padding.
- Check: Measure the interactive box, not the glyph.
- Avoid: using a 16px icon as the whole target
- For a portfolio case study, make the full target at least 44px, including padding. Protect one
      artifact and the studio's specific decision; stress it with a huge image, a long caption,
      and slow media; use a scroll recording plus a Lighthouse trace and a three-second impression
      test.
- For a notification center, make the full target at least 44px, including padding. Protect unread items
      that require action and those that do not; stress it with 50 queued events, one destructive
      action, and a duplicate alert; use a polite-live-region test plus a keyboard clear/archive
      walk.
- For a form with validation, make the full target at least 44px, including padding. Protect one correct
      submission and a recoverable mistake; stress it with autofill, a server error, and a screen-
      reader-only label; use a keyboard-only submit with invalid, valid, and server-rejected
      input.

### Information scent

How well a label predicts what a link or control will do.

- Decision: Use labels and previews that predict the destination.
- Check: Ask a reader to choose a path and explain why.
- Avoid: generic Learn more links
- For a chart detail view, use labels and previews that predict the destination. Protect the change that
      matters and its source; stress it with missing data, an outlier, and a rainbow legend; use a
      table fallback plus a keyboard tooltip and contrast check.
- For a command palette, use labels and previews that predict the destination. Protect one matched
      command and its consequence; stress it with ambiguous synonyms, 500 results, and a
      destructive command; use a type/arrow/enter keyboard test plus a no-results screenshot.
- For a multi-step wizard, use labels and previews that predict the destination. Protect one decision
      per step and a truthful summary; stress it with back navigation with lost data, a long
      review, and a failed final submit; use a back/forward/resume walk plus a final review
      screenshot.

### Landmark

A semantic region such as main, nav, or footer that assistive tech can jump between.

- Decision: Expose main, nav, header, and footer regions semantically.
- Check: List landmarks with a screen reader or accessibility inspector.
- Avoid: wrapping everything in divs
- For a landing page, expose main, nav, header, and footer regions semantically. Protect the product
      mechanism and one conversion; stress it with a long headline, missing screenshot, and three
      competing CTAs; use a first-viewport screenshot at 320px and 1280px plus a three-second test
      with a stranger.
- For a dashboard, expose main, nav, header, and footer regions semantically. Protect the top exception
      and the next safe action; stress it with a spike day with 10,000 rows and one stale value;
      use a keyboard walk through the exception queue and a screenshot with real data.
- For a documentation article, expose main, nav, header, and footer regions semantically. Protect one
      narrow question and a working answer; stress it with a long code sample, multiple versions,
      and a missing prerequisite; use a task-completion walk with a first-time reader plus
      copy/paste of the example.

### Line length

The character count of a text line; body copy aims for 45 to 75.

- Decision: Keep body measure between roughly 45 and 75 characters.
- Check: Measure the widest paragraph at maximum content width.
- Avoid: full-width prose on a large monitor
- For a pricing table, keep body measure between roughly 45 and 75 characters. Protect a defensible
      comparison and one decision; stress it with translated plan names, long feature labels, and
      a discounted annual price; use a side-by-side read at 320px plus a contrast and alignment
      check.
- For an onboarding flow, keep body measure between roughly 45 and 75 characters. Protect one meaningful
      first success; stress it with an interrupted session, invalid import, and a skipped
      permission; use a fresh-account walkthrough plus a resume-from-error test.
- For a settings screen, keep body measure between roughly 45 and 75 characters. Protect a safe change
      and its consequence; stress it with unsaved changes, a destructive toggle, and a long
      permission label; use a save/cancel keyboard walk plus a screen-reader spot-check.

### Mode

The surface class: Persuade, Operate, Read, or Experience.

- Decision: Choose Persuade, Operate, Read, or Experience from the visitor's job.
- Check: Write one success sentence and test the layout against it.
- Avoid: designing a dashboard like a marketing page
- For a checkout, choose Persuade, Operate, Read, or Experience from the visitor's job. Protect the
      exact purchase and a recoverable payment; stress it with a declined card, a changed shipping
      estimate, and a long address; use an end-to-end purchase with failed payment and a 320px
      screenshot.
- For a search results view, choose Persuade, Operate, Read, or Experience from the visitor's job.
      Protect the best next result and why it matched; stress it with zero results, 10,000
      results, and a 120-character title; use a query log plus screenshots for zero, one, and many
      results.
- For a mobile drawer, choose Persuade, Operate, Read, or Experience from the visitor's job. Protect one
      temporary task and a clear exit; stress it with a tall keyboard, a long menu, and a
      background scroll; use a 320px touch walk with Escape, focus return, and reduced motion
      enabled.

### Motion

Change over time used to explain state, hierarchy, or expression.

- Decision: Use change over time to explain state, hierarchy, or expression.
- Check: Name the state change each animation clarifies.
- Avoid: fade-up on every section
- For an empty workspace, use change over time to explain state, hierarchy, or expression. Protect the
      first useful object and the reason to create it; stress it with no projects, no teammates,
      and an invitation pending; use a first-run screenshot plus a keyboard path to the first
      object.
- For an error recovery screen, use change over time to explain state, hierarchy, or expression. Protect
      what failed, what survived, and the next action; stress it with offline retry, a 500
      response, and a partially saved form; use a forced-error test plus a screen-reader
      announcement check.
- For a data-heavy table, use change over time to explain state, hierarchy, or expression. Protect the
      row that needs action and the column that explains it; stress it with 40 columns, a
      64-character cell, and a mixed-status sort; use a keyboard sort/filter walk plus 200% zoom
      and a screen-reader table check.

### OKLCH

A perceptual color space with lightness, chroma, and hue axes.

- Decision: Use perceptual lightness and chroma to build predictable color ramps.
- Check: Check light and dark ramps for consistent contrast steps.
- Avoid: interpolating arbitrary hex values
- For a portfolio case study, use perceptual lightness and chroma to build predictable color ramps.
      Protect one artifact and the studio's specific decision; stress it with a huge image, a long
      caption, and slow media; use a scroll recording plus a Lighthouse trace and a three-second
      impression test.
- For a notification center, use perceptual lightness and chroma to build predictable color ramps.
      Protect unread items that require action and those that do not; stress it with 50 queued
      events, one destructive action, and a duplicate alert; use a polite-live-region test plus a
      keyboard clear/archive walk.
- For a form with validation, use perceptual lightness and chroma to build predictable color ramps.
      Protect one correct submission and a recoverable mistake; stress it with autofill, a server
      error, and a screen-reader-only label; use a keyboard-only submit with invalid, valid, and
      server-rejected input.

### Progressive disclosure

Revealing detail only when the task needs it.

- Decision: Reveal detail only when the task needs it.
- Check: Complete the primary task without opening advanced panels.
- Avoid: hiding the primary action in a menu
- For a chart detail view, reveal detail only when the task needs it. Protect the change that matters
      and its source; stress it with missing data, an outlier, and a rainbow legend; use a table
      fallback plus a keyboard tooltip and contrast check.
- For a command palette, reveal detail only when the task needs it. Protect one matched command and its
      consequence; stress it with ambiguous synonyms, 500 results, and a destructive command; use
      a type/arrow/enter keyboard test plus a no-results screenshot.
- For a multi-step wizard, reveal detail only when the task needs it. Protect one decision per step and
      a truthful summary; stress it with back navigation with lost data, a long review, and a
      failed final submit; use a back/forward/resume walk plus a final review screenshot.

### Reflow

Content re-arranging at narrow widths without horizontal scrolling.

- Decision: Preserve content and actions at narrow widths and high zoom.
- Check: Test 320px and 200% zoom with long strings.
- Avoid: horizontal scroll as the default mobile strategy
- For a landing page, preserve content and actions at narrow widths and high zoom. Protect the product
      mechanism and one conversion; stress it with a long headline, missing screenshot, and three
      competing CTAs; use a first-viewport screenshot at 320px and 1280px plus a three-second test
      with a stranger.
- For a dashboard, preserve content and actions at narrow widths and high zoom. Protect the top
      exception and the next safe action; stress it with a spike day with 10,000 rows and one
      stale value; use a keyboard walk through the exception queue and a screenshot with real
      data.
- For a documentation article, preserve content and actions at narrow widths and high zoom. Protect one
      narrow question and a working answer; stress it with a long code sample, multiple versions,
      and a missing prerequisite; use a task-completion walk with a first-time reader plus
      copy/paste of the example.

### Semantic token

A token named for the job it does, not the value it holds.

- Decision: Name tokens for their role, not their current value.
- Check: Change the value without renaming the token or editing components.
- Avoid: calling a token --blue-button
- For a pricing table, name tokens for their role, not their current value. Protect a defensible
      comparison and one decision; stress it with translated plan names, long feature labels, and
      a discounted annual price; use a side-by-side read at 320px plus a contrast and alignment
      check.
- For an onboarding flow, name tokens for their role, not their current value. Protect one meaningful
      first success; stress it with an interrupted session, invalid import, and a skipped
      permission; use a fresh-account walkthrough plus a resume-from-error test.
- For a settings screen, name tokens for their role, not their current value. Protect a safe change and
      its consequence; stress it with unsaved changes, a destructive toggle, and a long permission
      label; use a save/cancel keyboard walk plus a screen-reader spot-check.

### Signature

The one memorable decision the rest of the design supports.

- Decision: Choose one memorable decision the rest of the page supports.
- Check: Describe it in one sentence and point to it in the first viewport.
- Avoid: adding three unrelated unique effects
- For a checkout, choose one memorable decision the rest of the page supports. Protect the exact
      purchase and a recoverable payment; stress it with a declined card, a changed shipping
      estimate, and a long address; use an end-to-end purchase with failed payment and a 320px
      screenshot.
- For a search results view, choose one memorable decision the rest of the page supports. Protect the
      best next result and why it matched; stress it with zero results, 10,000 results, and a
      120-character title; use a query log plus screenshots for zero, one, and many results.
- For a mobile drawer, choose one memorable decision the rest of the page supports. Protect one
      temporary task and a clear exit; stress it with a tall keyboard, a long menu, and a
      background scroll; use a 320px touch walk with Escape, focus return, and reduced motion
      enabled.

### State matrix

The full set of default, hover, focus, disabled, loading, error, and empty states.

- Decision: Define default, interaction, async, and content states as one contract.
- Check: Render every row of the matrix with real copy.
- Avoid: shipping only the happy path
- For an empty workspace, define default, interaction, async, and content states as one contract.
      Protect the first useful object and the reason to create it; stress it with no projects, no
      teammates, and an invitation pending; use a first-run screenshot plus a keyboard path to the
      first object.
- For an error recovery screen, define default, interaction, async, and content states as one contract.
      Protect what failed, what survived, and the next action; stress it with offline retry, a 500
      response, and a partially saved form; use a forced-error test plus a screen-reader
      announcement check.
- For a data-heavy table, define default, interaction, async, and content states as one contract.
      Protect the row that needs action and the column that explains it; stress it with 40
      columns, a 64-character cell, and a mixed-status sort; use a keyboard sort/filter walk plus
      200% zoom and a screen-reader table check.

### Surface mode

The job of a screen: persuade, operate, read, or experience.

- Decision: Assign one primary job to each screen or section.
- Check: Remove sections that serve a different success shape.
- Avoid: mixing conversion and dense editing in one view
- For a portfolio case study, assign one primary job to each screen or section. Protect one artifact and
      the studio's specific decision; stress it with a huge image, a long caption, and slow media;
      use a scroll recording plus a Lighthouse trace and a three-second impression test.
- For a notification center, assign one primary job to each screen or section. Protect unread items that
      require action and those that do not; stress it with 50 queued events, one destructive
      action, and a duplicate alert; use a polite-live-region test plus a keyboard clear/archive
      walk.
- For a form with validation, assign one primary job to each screen or section. Protect one correct
      submission and a recoverable mistake; stress it with autofill, a server error, and a screen-
      reader-only label; use a keyboard-only submit with invalid, valid, and server-rejected
      input.

### Swap test

Replacing the brand with a competitor's to test whether the design is specific.

- Decision: Replace the brand and ask whether the design still fits a competitor.
- Check: Run the test with a real competitor's name and artifact.
- Avoid: changing only the logo
- For a chart detail view, replace the brand and ask whether the design still fits a competitor. Protect
      the change that matters and its source; stress it with missing data, an outlier, and a
      rainbow legend; use a table fallback plus a keyboard tooltip and contrast check.
- For a command palette, replace the brand and ask whether the design still fits a competitor. Protect
      one matched command and its consequence; stress it with ambiguous synonyms, 500 results, and
      a destructive command; use a type/arrow/enter keyboard test plus a no-results screenshot.
- For a multi-step wizard, replace the brand and ask whether the design still fits a competitor. Protect
      one decision per step and a truthful summary; stress it with back navigation with lost data,
      a long review, and a failed final submit; use a back/forward/resume walk plus a final review
      screenshot.

### Tabular numerals

Fixed-width digits that keep columns aligned as values change.

- Decision: Use fixed-width digits where values align or update.
- Check: Compare 1, 10, and 10,000 in the same column.
- Avoid: proportional figures in a live counter
- For a landing page, use fixed-width digits where values align or update. Protect the product mechanism
      and one conversion; stress it with a long headline, missing screenshot, and three competing
      CTAs; use a first-viewport screenshot at 320px and 1280px plus a three-second test with a
      stranger.
- For a dashboard, use fixed-width digits where values align or update. Protect the top exception and
      the next safe action; stress it with a spike day with 10,000 rows and one stale value; use a
      keyboard walk through the exception queue and a screenshot with real data.
- For a documentation article, use fixed-width digits where values align or update. Protect one narrow
      question and a working answer; stress it with a long code sample, multiple versions, and a
      missing prerequisite; use a task-completion walk with a first-time reader plus copy/paste of
      the example.

### Touch target

The finger-sized interactive area of a control, at least 44 by 44 pixels.

- Decision: Size the physical interactive area for fingers, not just the icon.
- Check: Test with a thumb on a real device at 320px.
- Avoid: 8px padding on a 16px glyph
- For a pricing table, size the physical interactive area for fingers, not just the icon. Protect a
      defensible comparison and one decision; stress it with translated plan names, long feature
      labels, and a discounted annual price; use a side-by-side read at 320px plus a contrast and
      alignment check.
- For an onboarding flow, size the physical interactive area for fingers, not just the icon. Protect one
      meaningful first success; stress it with an interrupted session, invalid import, and a
      skipped permission; use a fresh-account walkthrough plus a resume-from-error test.
- For a settings screen, size the physical interactive area for fingers, not just the icon. Protect a
      safe change and its consequence; stress it with unsaved changes, a destructive toggle, and a
      long permission label; use a save/cancel keyboard walk plus a screen-reader spot-check.

### View transition

A browser-coordinated animation between DOM states.

- Decision: Coordinate one DOM change with a browser-managed transition.
- Check: Verify reduced motion and back/forward navigation.
- Avoid: animating every route for atmosphere
- For a checkout, coordinate one DOM change with a browser-managed transition. Protect the exact
      purchase and a recoverable payment; stress it with a declined card, a changed shipping
      estimate, and a long address; use an end-to-end purchase with failed payment and a 320px
      screenshot.
- For a search results view, coordinate one DOM change with a browser-managed transition. Protect the
      best next result and why it matched; stress it with zero results, 10,000 results, and a
      120-character title; use a query log plus screenshots for zero, one, and many results.
- For a mobile drawer, coordinate one DOM change with a browser-managed transition. Protect one
      temporary task and a clear exit; stress it with a tall keyboard, a long menu, and a
      background scroll; use a 320px touch walk with Escape, focus return, and reduced motion
      enabled.

### WCAG

The Web Content Accessibility Guidelines.

- Decision: Use the guidelines as a floor for perceivable, operable, understandable, robust UI.
- Check: Run keyboard, contrast, zoom, and screen-reader checks.
- Avoid: claiming compliance from a color picker alone
- For an empty workspace, use the guidelines as a floor for perceivable, operable, understandable,
      robust UI. Protect the first useful object and the reason to create it; stress it with no
      projects, no teammates, and an invitation pending; use a first-run screenshot plus a
      keyboard path to the first object.
- For an error recovery screen, use the guidelines as a floor for perceivable, operable, understandable,
      robust UI. Protect what failed, what survived, and the next action; stress it with offline
      retry, a 500 response, and a partially saved form; use a forced-error test plus a screen-
      reader announcement check.
- For a data-heavy table, use the guidelines as a floor for perceivable, operable, understandable,
      robust UI. Protect the row that needs action and the column that explains it; stress it with
      40 columns, a 64-character cell, and a mixed-status sort; use a keyboard sort/filter walk
      plus 200% zoom and a screen-reader table check.
