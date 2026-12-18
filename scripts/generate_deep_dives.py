#!/usr/bin/env python3
"""Deterministically generate the Circle Design deep-dive library.

Run from anywhere:  python3 scripts/generate_deep_dives.py

The knowledge lives in the data tables below; the templates in the second half
turn that knowledge into 48 deep-dive guides plus four appendices and the deep
index. CI regenerates and fails if the committed output drifts.
"""

from __future__ import annotations

import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIDTH = 104

# ---------------------------------------------------------------------------
# Shared rendering helpers
# ---------------------------------------------------------------------------


def wrap(text: str, width: int = WIDTH, subsequent_indent: str = "") -> str:
    """Wrap prose without splitting inline code spans such as skill-root paths."""
    protected: list[str] = []

    def stash(match: re.Match[str]) -> str:
        protected.append(match.group(0))
        return f"@@CODE{len(protected) - 1}@@"

    guarded = re.sub(r"`[^`]+`", stash, text)
    wrapped = textwrap.fill(" ".join(guarded.split()), width=width, subsequent_indent=subsequent_indent)
    for index, original in enumerate(protected):
        wrapped = wrapped.replace(f"@@CODE{index}@@", original)
    return wrapped


def prefixed(prefix: str, text: str, width: int = WIDTH) -> str:
    """Wrap text beneath a fixed Markdown list prefix without breaking code spans."""
    pad = " " * len(prefix)
    return prefix + wrap(text, width=max(48, width - len(prefix)), subsequent_indent=pad)


def cap(text: str) -> str:
    """Capitalize the first character without touching the rest of a phrase."""
    return text[:1].upper() + text[1:]


def sentence(text: str) -> str:
    """Return one clean sentence without duplicated terminal punctuation."""
    return text.rstrip(" .;:") + "."


def h(level: int, text: str) -> list[str]:
    return ["#" * level + " " + text, ""]


def para(text: str) -> list[str]:
    return [wrap(text), ""]


def bullets(items: list[str]) -> list[str]:
    return [prefixed("- ", item) for item in items] + [""]


def numbered(items: list[str]) -> list[str]:
    return [prefixed(f"{index}. ", item) for index, item in enumerate(items, 1)] + [""]


def checks(items: list[str]) -> list[str]:
    return [prefixed("- [ ] ", item) for item in items] + [""]


def table(headers: list[str], rows: list[list[str]]) -> list[str]:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    out += ["| " + " | ".join(str(cell).replace("|", "\\|") for cell in row) + " |" for row in rows]
    return out + [""]


def code_block(lines: list[str], lang: str = "") -> list[str]:
    return ["```" + lang, *lines, "```", ""]


def definition_list(pairs: list[tuple[str, str]]) -> list[str]:
    out: list[str] = []
    for term, body in pairs:
        out.append(prefixed(f"- **{term}** - ", body))
    out.append("")
    return out


# ---------------------------------------------------------------------------
# Appendix knowledge: 18 contexts x 30 roots = 540 entries per appendix
# ---------------------------------------------------------------------------

CONTEXT_DETAILS: dict[str, tuple[str, str, str, str]] = {
    "a landing page": (
        "the product mechanism and one conversion",
        "a long headline, missing screenshot, and three competing CTAs",
        "a first-viewport screenshot at 320px and 1280px plus a three-second test with a stranger",
        "let the product mechanism own the viewport and sequence proof beneath it",
    ),
    "a dashboard": (
        "the top exception and the next safe action",
        "a spike day with 10,000 rows and one stale value",
        "a keyboard walk through the exception queue and a screenshot with real data",
        "keep the exception rail stable and let charts explain causes rather than decorate the shell",
    ),
    "a documentation article": (
        "one narrow question and a working answer",
        "a long code sample, multiple versions, and a missing prerequisite",
        "a task-completion walk with a first-time reader plus copy/paste of the example",
        "put the answer first, keep navigation persistent, and attach version and prerequisite notes",
    ),
    "a pricing table": (
        "a defensible comparison and one decision",
        "translated plan names, long feature labels, and a discounted annual price",
        "a side-by-side read at 320px plus a contrast and alignment check",
        "align plan attributes in rows, mark the recommended plan without color alone, and keep totals visible",
    ),
    "an onboarding flow": (
        "one meaningful first success",
        "an interrupted session, invalid import, and a skipped permission",
        "a fresh-account walkthrough plus a resume-from-error test",
        "show progress, preserve input, and offer a real skip or sample path",
    ),
    "a settings screen": (
        "a safe change and its consequence",
        "unsaved changes, a destructive toggle, and a long permission label",
        "a save/cancel keyboard walk plus a screen-reader spot-check",
        "group by task, name the consequence in copy, and make unsaved state visible",
    ),
    "a checkout": (
        "the exact purchase and a recoverable payment",
        "a declined card, a changed shipping estimate, and a long address",
        "an end-to-end purchase with failed payment and a 320px screenshot",
        "keep the order summary persistent, explain each error inline, and preserve entered data",
    ),
    "a search results view": (
        "the best next result and why it matched",
        "zero results, 10,000 results, and a 120-character title",
        "a query log plus screenshots for zero, one, and many results",
        "show the query, facets, and match reason; cap metadata and keep result actions stable",
    ),
    "a mobile drawer": (
        "one temporary task and a clear exit",
        "a tall keyboard, a long menu, and a background scroll",
        "a 320px touch walk with Escape, focus return, and reduced motion enabled",
        "keep the drawer short, lock background scroll, and return focus to the trigger",
    ),
    "an empty workspace": (
        "the first useful object and the reason to create it",
        "no projects, no teammates, and an invitation pending",
        "a first-run screenshot plus a keyboard path to the first object",
        "replace decorative illustration with one primary action and a concrete example",
    ),
    "an error recovery screen": (
        "what failed, what survived, and the next action",
        "offline retry, a 500 response, and a partially saved form",
        "a forced-error test plus a screen-reader announcement check",
        "name the failure in user language, preserve input, and give one retry or alternate path",
    ),
    "a data-heavy table": (
        "the row that needs action and the column that explains it",
        "40 columns, a 64-character cell, and a mixed-status sort",
        "a keyboard sort/filter walk plus 200% zoom and a screen-reader table check",
        "pin the identifying column, use semantic headers, and collapse secondary columns deliberately",
    ),
    "a portfolio case study": (
        "one artifact and the studio's specific decision",
        "a huge image, a long caption, and slow media",
        "a scroll recording plus a Lighthouse trace and a three-second impression test",
        "lead with the artifact, annotate decisions precisely, and reserve media dimensions",
    ),
    "a notification center": (
        "unread items that require action and those that do not",
        "50 queued events, one destructive action, and a duplicate alert",
        "a polite-live-region test plus a keyboard clear/archive walk",
        "group by object, distinguish status from action, and keep timestamps honest",
    ),
    "a form with validation": (
        "one correct submission and a recoverable mistake",
        "autofill, a server error, and a screen-reader-only label",
        "a keyboard-only submit with invalid, valid, and server-rejected input",
        "keep labels visible, associate errors programmatically, and never discard input",
    ),
    "a chart detail view": (
        "the change that matters and its source",
        "missing data, an outlier, and a rainbow legend",
        "a table fallback plus a keyboard tooltip and contrast check",
        "annotate the key change, include units/source, and offer a nonvisual summary",
    ),
    "a command palette": (
        "one matched command and its consequence",
        "ambiguous synonyms, 500 results, and a destructive command",
        "a type/arrow/enter keyboard test plus a no-results screenshot",
        "rank by recent and safe actions, expose scope, and require confirmation for destructive commands",
    ),
    "a multi-step wizard": (
        "one decision per step and a truthful summary",
        "back navigation with lost data, a long review, and a failed final submit",
        "a back/forward/resume walk plus a final review screenshot",
        "persist state, show a compact review, and keep the final consequence explicit",
    ),
}

CONTEXTS: list[str] = list(CONTEXT_DETAILS)

PATTERN_ROOTS: list[str] = [
    "one focal point per viewport", "a named spacing scale", "a single accent with one job",
    "real content before decoration", "a signature that survives the swap test",
    "explicit states for every component", "contrast checked in every state",
    "logical DOM order", "a clear ending to the page", "structure over ornament",
    "wireframes before CSS", "content-driven breakpoints", "designed empty states",
    "errors that explain recovery", "reduced motion as a design", "native elements first",
    "one icon drawing system", "tabular numerals for data", "semantic color naming",
    "bounded line length", "reflow at 320 pixels", "visible focus everywhere",
    "aligned attribute rows", "persistent visible labels", "state change, not just a toast",
    "real loading shapes", "controlled contrast over imagery", "sourced numbers",
    "recorded design decisions", "one orchestrated motion moment",
]

# Pattern advice, anti-pattern repairs, question levers, and term usage are aligned
# by index with their root lists. The assertions make accidental drift a hard failure.
PATTERN_ADVICE: list[tuple[str, str, str]] = [
    ("Give one region the job of carrying the primary meaning; everything else is support.", "Squint at the rendered view; one region should still own attention.", "A headline, illustration, badge, and CTA all compete for the first glance."),
    ("A small set of named steps makes grouping consistent and reduces arbitrary margins.", "Map every gap to a token; inspect the longest and empty cases.", "Every section invents a new 13px or 27px gap."),
    ("Scarcity lets the accent point to the one action or state that matters.", "Count accent uses in one viewport; each should share the same meaning.", "The same color marks links, borders, icons, charts, and decoration."),
    ("Actual strings, numbers, and states reveal whether the structure works.", "Replace lorem text with long, empty, error, and translated content.", "The layout collapses as soon as a realistic title appears."),
    ("A specific structural or material choice makes the work hard to rebrand.", "Swap the logo and product name; the signature should stop fitting.", "Only the palette and copy distinguish it from a competitor."),
    ("Loading, empty, error, and success are part of the component contract, not cleanup work.", "Render every state from the same API with real copy.", "The happy path is polished and the error path is an afterthought."),
    ("Hover, focus, disabled, error, and dark surfaces change the pair being judged.", "Calculate each pair and screenshot the component in each state.", "Only resting body text passes while the muted error text fails."),
    ("DOM order is the interaction order for keyboard and assistive technology.", "Tab through the primary task without using a mouse.", "Visual reordering sends focus to an unrelated control."),
    ("A clear ending gives the visitor a decision point.", "Reach the end and find a conclusion, summary, or next action.", "The page just keeps generating sections with no close."),
    ("Rows, rules, sequence, and grouping can carry information without extra ornament.", "Remove decorative chrome and see whether the content relationships remain clear.", "Everything is a card, so comparison and hierarchy disappear."),
    ("A cheap sketch exposes hierarchy and content stress before CSS locks it in.", "Compare two wireframes against the primary job and longest content case.", "The first layout idea is implemented without a counter-proposal."),
    ("A breakpoint should fire when the content fails, not at a device cliche.", "Resize slowly and record the exact width where line length or alignment breaks.", "Three media queries are copied from a framework with no observed failure."),
    ("Zero data is the first real experience for many users.", "Load a fresh account and read the first-run screen without explanation.", "The workspace shows a blank rectangle and a generic illustration."),
    ("An error is useful only if it names what happened and what to do next.", "Force a failed submit and check the copy, focus, and preserved input.", "Something went wrong replaces the user's work and offers no path."),
    ("The non-animated version must still explain the state change.", "Enable reduced motion and repeat the primary interaction.", "Only durations shrink; transforms, parallax, and autoplay remain."),
    ("Native elements supply behavior, focus, and accessibility for free.", "Inspect the rendered element before adding roles or attributes.", "A div with role=button reimplements keyboard behavior badly."),
    ("A consistent drawing system keeps small controls legible as a family.", "Place all icons at 16px and compare terminals, corners, and optical weight.", "Mixed filled and outline icons make equal actions look unequal."),
    ("Fixed-width digits let values align and changes stay readable.", "Replace 1 with 10,000 and compare the column edge.", "A live counter shifts the row on every update."),
    ("Naming colors after their role and subject keeps choices intentional.", "Explain each hue from the brief, not from a trend list.", "Every project starts with the same purple gradient."),
    ("A bounded measure keeps long-form reading comfortable.", "Measure the body column at the widest supported width.", "A paragraph spans the full 1600px viewport."),
    ("A narrow CSS width exposes overflow, hidden actions, and weak hierarchy.", "Screenshot at 320px, 200% zoom, and with a long unbroken string.", "The primary action moves offscreen or text is clipped."),
    ("Keyboard users need a persistent answer to where am I.", "Tab across every surface, including media and dark sections.", "outline:none removes the only visible focus cue."),
    ("Aligned rows make attributes and tradeoffs inspectable.", "Ask a reader to find one attribute across all options.", "Three cards repeat the same prose and hide the differences."),
    ("A visible label survives autofill, translation, and error correction.", "Fill the field and re-read it without focusing.", "Placeholder-only labeling vanishes as soon as the user types."),
    ("Completion should alter the interface, not merely announce itself.", "Finish the primary action and observe the resulting object or status.", "A toast disappears and the user cannot tell what changed."),
    ("A shape that mirrors the final view prevents jumps and sets expectations.", "Compare loading and loaded screenshots at the same scroll position.", "A spinner gives no clue whether a title, list, or chart is coming."),
    ("Text over unpredictable imagery needs a controlled luminance relationship.", "Swap in the lightest and darkest approved image.", "White text lands on a pale photograph and fails contrast."),
    ("Quantities, dates, and claims need provenance to be credible.", "Ask what dataset, time window, and unit produced each number.", "99.9% appears with no denominator or source."),
    ("Recording rejected alternatives prevents accidental drift back to defaults.", "Read the plan after implementation and point to the visible consequence of each decision.", "The mood board changes daily and no one remembers why."),
    ("One purposeful transition can explain a change better than many small effects.", "Name the single state change that motion clarifies and remove the rest.", "Every section fades, lifts, and parallaxes independently."),
]

ANTI_ROOTS: list[str] = [
    "three equal feature cards as the whole argument", "a purple-to-indigo gradient wash",
    "glassmorphism on every panel", "all-caps eyebrows above every heading",
    "middle-dot meta strings everywhere", "an arrow on every link",
    "typographic polish as the only identity", "emoji as interface icons",
    "fade-up on every section", "hover lift on every card", "invented 99.9% proof",
    "placeholder text used as a label", "color as the only state cue",
    "outline:none with no replacement", "pure black dark mode with neon glow",
    "five shadow recipes in one page", "three font families for no reason",
    "a centered hero with two buttons by default", "fake browser chrome as decoration",
    "sticky header, sticky sidebar, and sticky CTA together", "a modal for a lightweight menu",
    "a toast for every success", "disabled submit as the only validation",
    "arbitrary Tailwind values everywhere", "unlabeled icon-only buttons",
    "a chart with a rainbow and no lightness discipline", "a table forced into horizontal scroll on mobile",
    "decorative numbers with no sequence", "a carousel that hides the primary action",
    "a signature copied from a trend list",
]

ANTI_FIXES: list[tuple[str, str, str]] = [
    ("Equal cards flatten cause, consequence, and proof into interchangeable claims.", "Sequence the argument: mechanism, consequence, evidence, then action.", "A reader can explain why one point follows another."),
    ("A trend gradient often replaces a color decision tied to the subject.", "Derive a palette from real materials, artifacts, or semantic states.", "Each hue has a named job in the brief."),
    ("Transparency reduces contrast and makes elevation inconsistent.", "Use opaque surfaces with one elevation language.", "Text remains legible over every approved background."),
    ("Repeated caps add noise without adding information.", "Use the eyebrow only where it names a category or step.", "Removing it does not make a section unclear."),
    ("Decorative separators imitate editorial density without real metadata.", "Use structured metadata only when date, author, or source changes a decision.", "Each item answers a reader question."),
    ("The arrow stops signaling direction and becomes visual stutter.", "Reserve directional marks for navigation or a real next step.", "Inline text links read cleanly."),
    ("Typography alone rarely creates specificity.", "Write a claim that names the subject, mechanism, or consequence.", "The headline still makes sense read aloud without styling."),
    ("Emoji render differently across platforms and carry unintended tone.", "Use one accessible icon set with consistent labels.", "Every icon has a text alternative where needed."),
    ("Repeated entrance motion slows reading and signals no state change.", "Animate one meaningful transition and keep the rest static.", "Reduced motion leaves the reading path intact."),
    ("Universal lift makes every item seem interactive and equally important.", "Use hover feedback only on real controls and links.", "Pointer and keyboard behavior agree."),
    ("Unsupported precision destroys trust instantly.", "Replace with a sourced, dated, and scoped claim or remove it.", "A reviewer can find the denominator and source."),
    ("Placeholder labels vanish and fail autofill and translation.", "Use a persistent label plus concise helper text.", "The field remains understandable when filled."),
    ("Color vision, forced colors, and low-contrast displays can erase the meaning.", "Pair color with text, icon, shape, or position.", "A grayscale screenshot still communicates state."),
    ("It removes the keyboard user's location.", "Style :focus-visible with a high-contrast outline or ring.", "Tab reaches every control visibly."),
    ("Extreme contrast and bloom cause halation and fatigue.", "Re-derive surfaces and accents with measured contrast.", "Body, muted, and disabled text all pass."),
    ("Multiple shadows make elevation impossible to interpret.", "Define one or two elevation steps tied to real layers.", "A user can tell what is above what."),
    ("Extra faces add requests and dilute voice.", "Choose one text face and, only if needed, one display or mono face.", "Each family has a specific job and fallback."),
    ("The default layout avoids deciding what the product actually does.", "Let the product mechanism determine the first viewport.", "A stranger can name the product's job in three seconds."),
    ("It presents an illustration as evidence without a real artifact.", "Show a real, captioned product screenshot or an honest diagram.", "The visual can be traced to a shipped or specified behavior."),
    ("Competing fixed layers steal space from the content.", "Keep at most one persistent navigation aid.", "The primary content still fits at 320px and 200% zoom."),
    ("A modal interrupts the task for a few links.", "Use an inline disclosure, navigation region, or non-modal popover.", "Focus and context are not trapped unnecessarily."),
    ("Transient messages hide outcomes and create announcement noise.", "Change the underlying view and reserve live regions for status.", "The result is visible after the toast disappears."),
    ("Users cannot discover what is wrong or recover.", "Keep submit available, validate at a sensible moment, and explain errors.", "Keyboard and screen-reader users get the same error detail."),
    ("One-off values erode the token system and make themes brittle.", "Promote repeated values to semantic tokens or a small scale.", "A theme swap changes roles, not hundreds of classes."),
    ("The control's purpose is invisible to assistive technology and often to sighted users.", "Add an accessible name and consider a visible label for high-risk actions.", "A screen reader says what the control does."),
    ("Many hues without an ordering cue make comparison harder.", "Use lightness, one accent, direct labels, and a table fallback.", "A grayscale print still reveals the trend."),
    ("Hidden columns destroy comparison and often hide the primary action.", "Choose key columns, reflow rows, or provide a deliberate detail view.", "The task can be completed at 320px."),
    ("Numbers imply measurement but supply no scale, source, or order.", "Use real values with units and sources or replace with a structural index.", "A reader can tell what the numbers mean."),
    ("Auto-advancing content buries the decision and fights keyboard focus.", "Use a static, ordered presentation with one visible action.", "The action is present without waiting or guessing."),
    ("A borrowed signature makes the work generic despite polish.", "Derive one memorable decision from the subject's artifacts or constraints.", "The swap test fails for a competitor."),
]

QUESTION_ROOTS: list[str] = [
    "What is the one thing a stranger understands in three seconds?", "Which element owns the viewport?",
    "Would this still fit a competitor after a logo swap?", "Which choice came from the subject's world?",
    "What did the generic answer to this prompt look like?", "What is the smallest change that makes it specific?",
    "Which state is missing from the component?", "Does every error explain recovery?", "Is focus visible on every control?",
    "What happens at 320px and 200% zoom?", "Is motion explaining a change or decorating one?", "What did reduced motion remove?",
    "Which number needs a source?", "Which label uses system vocabulary instead of user vocabulary?",
    "Where is the accent doing a second job?", "Which border encodes meaning?", "Which spacing step groups related content?",
    "Is the primary action unique in this view?", "What happens with zero items and 10,000 items?", "Is the longest title survivable?",
    "Did the plan change after the challenge step?", "What evidence would falsify this direction?", "Which accessory can be removed?",
    "Is the chosen library justified by this brief?", "Are native elements doing the accessibility work?", "Is the contrast checked on hover?",
    "Does the dark mode re-derive elevation?", "Is the page close an actual ending?", "What is the smallest next fix?",
    "Which action would be most costly to take by mistake?",
]

QUESTION_LEVERS: list[str] = [
    "Rewrite the first viewport around one subject and one action.",
    "Reduce competing accents until one region wins the squint test.",
    "Change the signature, structure, or domain-specific artifact.",
    "Replace a decorative cue with a real artifact, unit, or vocabulary.",
    "Name the default and remove at least one of its tells.",
    "Make one precise content or structure change, then re-run the swap test.",
    "Add the missing state, copy, focus behavior, and recovery path.",
    "Rewrite errors with cause, preserved data, and one next step.",
    "Add a high-contrast :focus-visible style and re-run the keyboard walk.",
    "Reflow the failing region and remove clipped or hidden actions.",
    "Delete decorative transitions and keep one state-explaining motion.",
    "Remove transforms and autoplay rather than shortening duration.",
    "Add source, unit, and time window or delete the number.",
    "Rewrite it with the user's noun and a concrete verb.",
    "Reclaim scarcity by removing the nonessential accent use.",
    "Name the state the border represents or remove it as decoration.",
    "Map gaps to the named scale so grouping is consistent.",
    "Demote competing actions and keep one clear next step.",
    "Design the empty path, paging or virtualization, and stable totals.",
    "Set wrapping, min-width: 0, and a longest-case screenshot.",
    "Record the critique-driven revision in the design plan.",
    "Run the named test before defending the direction.",
    "Apply the Chanel rule and remove one decorative element.",
    "Shortlist three catalog entries and record license, a11y, and bundle fit.",
    "Replace custom roles with semantic HTML where possible.",
    "Calculate the hover and focus pairs, not just the resting pair.",
    "Rebuild surfaces, borders, and shadows from the semantic token layer.",
    "Add a conclusion, summary, or decision point instead of infinite scroll.",
    "Stop summarizing and implement one observable change.",
    "Add confirmation, undo, or clearer consequence copy to that action.",
]

TERMS: list[tuple[str, str]] = [
    ("Accent", "A scarce color reserved for one or two meaningful jobs."),
    ("Affordance", "A cue that suggests how an object can be used."),
    ("Anti-slop", "A tell that appears because it is a default, not a decision."),
    ("ARIA", "Accessible Rich Internet Markup: semantics added only where HTML falls short."),
    ("Baseline grid", "A repeating vertical rhythm that aligns type and spacing across a page."),
    ("Breakpoint", "The content width where a layout must change, not a device name."),
    ("Chanel rule", "Remove one accessory before shipping; decoration must earn its place."),
    ("Color token", "A named custom property that expresses a role, not a hue."),
    ("Compositor", "The browser layer where transform and opacity changes run cheaply."),
    ("Container query", "A size query against a container instead of the viewport."),
    ("Contrast ratio", "The WCAG luminance relationship between two colors, from 1:1 to 21:1."),
    ("Design plan", "A one-page record of subject, tokens, layout, signature, and principles."),
    ("Design system", "Shared tokens, primitives, patterns, and rules that a team builds against."),
    ("Empty state", "The first screen a user sees when there is no data yet."),
    ("Focus-visible", "The keyboard-only focus style that pointer interaction does not trigger."),
    ("Hierarchy", "The order in which size, weight, space, and color ask the eye to read."),
    ("Hit area", "The full pointer target of a control, including padding."),
    ("Information scent", "How well a label predicts what a link or control will do."),
    ("Landmark", "A semantic region such as main, nav, or footer that assistive tech can jump between."),
    ("Line length", "The character count of a text line; body copy aims for 45 to 75."),
    ("Mode", "The surface class: Persuade, Operate, Read, or Experience."),
    ("Motion", "Change over time used to explain state, hierarchy, or expression."),
    ("OKLCH", "A perceptual color space with lightness, chroma, and hue axes."),
    ("Progressive disclosure", "Revealing detail only when the task needs it."),
    ("Reflow", "Content re-arranging at narrow widths without horizontal scrolling."),
    ("Semantic token", "A token named for the job it does, not the value it holds."),
    ("Signature", "The one memorable decision the rest of the design supports."),
    ("State matrix", "The full set of default, hover, focus, disabled, loading, error, and empty states."),
    ("Surface mode", "The job of a screen: persuade, operate, read, or experience."),
    ("Swap test", "Replacing the brand with a competitor's to test whether the design is specific."),
    ("Tabular numerals", "Fixed-width digits that keep columns aligned as values change."),
    ("Touch target", "The finger-sized interactive area of a control, at least 44 by 44 pixels."),
    ("View transition", "A browser-coordinated animation between DOM states."),
    ("WCAG", "The Web Content Accessibility Guidelines."),
]

TERM_USAGE: dict[str, tuple[str, str, str]] = {
    "Accent": ("Reserve the accent for one meaningful action or state per viewport.", "Count its uses and remove any decorative duplicate.", "using it as a background wash"),
    "Affordance": ("Make the interactive shape and label agree with the actual behavior.", "Ask a first-time user what they expect before they click.", "styling static text like a control"),
    "Anti-slop": ("Name the default tell before proposing a replacement.", "Compare against the generic answer to the same prompt.", "adding another trend to hide the first one"),
    "ARIA": ("Add only the semantics native HTML cannot express.", "Inspect the accessibility tree after removing unnecessary roles.", "using roles to patch div soup"),
    "Baseline grid": ("Align recurring vertical gaps to one rhythm.", "Overlay the scale and inspect headings, cards, and form rows.", "mixing arbitrary top margins"),
    "Breakpoint": ("Trigger layout change at an observed content failure.", "Resize slowly and record the failing width.", "copying device widths from a framework"),
    "Chanel rule": ("Remove one accessory after the design feels finished.", "Compare before/after screenshots and keep the clearer one.", "removing a functional cue instead of decoration"),
    "Color token": ("Name colors by role and expose only semantic tokens to components.", "Swap a theme and check that no component knows a hex value.", "hard-coding state colors in a component"),
    "Compositor": ("Animate transform and opacity for cheap, predictable movement.", "Check the performance trace for layout and paint work.", "animating top, left, or width on every frame"),
    "Container query": ("Let a component respond to its own available inline size.", "Place the component in a sidebar and a full-width region.", "using viewport breakpoints for a reusable widget"),
    "Contrast ratio": ("Measure the luminance relationship for every text/state pair.", "Run the contrast check and screenshot hover/focus states.", "trusting a visual guess on translucent surfaces"),
    "Design plan": ("Write the subject, mode, signature, and constraints before code.", "Point to the visible consequence of each recorded decision.", "filling the template after implementation"),
    "Design system": ("Share tokens, primitives, patterns, and rules across teams.", "Build one component from the system without private overrides.", "calling a component folder a system"),
    "Empty state": ("Explain the first useful object and one way to create it.", "Load a fresh account with no sample data.", "showing only a decorative illustration"),
    "Focus-visible": ("Give keyboard focus a high-contrast, non-destructive indicator.", "Tab across every surface without a mouse.", "removing outlines without a replacement"),
    "Hierarchy": ("Order importance through size, weight, space, and color.", "Squint at the view and name the first three things you notice.", "making every section bold"),
    "Hit area": ("Make the full target at least 44px, including padding.", "Measure the interactive box, not the glyph.", "using a 16px icon as the whole target"),
    "Information scent": ("Use labels and previews that predict the destination.", "Ask a reader to choose a path and explain why.", "generic Learn more links"),
    "Landmark": ("Expose main, nav, header, and footer regions semantically.", "List landmarks with a screen reader or accessibility inspector.", "wrapping everything in divs"),
    "Line length": ("Keep body measure between roughly 45 and 75 characters.", "Measure the widest paragraph at maximum content width.", "full-width prose on a large monitor"),
    "Mode": ("Choose Persuade, Operate, Read, or Experience from the visitor's job.", "Write one success sentence and test the layout against it.", "designing a dashboard like a marketing page"),
    "Motion": ("Use change over time to explain state, hierarchy, or expression.", "Name the state change each animation clarifies.", "fade-up on every section"),
    "OKLCH": ("Use perceptual lightness and chroma to build predictable color ramps.", "Check light and dark ramps for consistent contrast steps.", "interpolating arbitrary hex values"),
    "Progressive disclosure": ("Reveal detail only when the task needs it.", "Complete the primary task without opening advanced panels.", "hiding the primary action in a menu"),
    "Reflow": ("Preserve content and actions at narrow widths and high zoom.", "Test 320px and 200% zoom with long strings.", "horizontal scroll as the default mobile strategy"),
    "Semantic token": ("Name tokens for their role, not their current value.", "Change the value without renaming the token or editing components.", "calling a token --blue-button"),
    "Signature": ("Choose one memorable decision the rest of the page supports.", "Describe it in one sentence and point to it in the first viewport.", "adding three unrelated unique effects"),
    "State matrix": ("Define default, interaction, async, and content states as one contract.", "Render every row of the matrix with real copy.", "shipping only the happy path"),
    "Surface mode": ("Assign one primary job to each screen or section.", "Remove sections that serve a different success shape.", "mixing conversion and dense editing in one view"),
    "Swap test": ("Replace the brand and ask whether the design still fits a competitor.", "Run the test with a real competitor's name and artifact.", "changing only the logo"),
    "Tabular numerals": ("Use fixed-width digits where values align or update.", "Compare 1, 10, and 10,000 in the same column.", "proportional figures in a live counter"),
    "Touch target": ("Size the physical interactive area for fingers, not just the icon.", "Test with a thumb on a real device at 320px.", "8px padding on a 16px glyph"),
    "View transition": ("Coordinate one DOM change with a browser-managed transition.", "Verify reduced motion and back/forward navigation.", "animating every route for atmosphere"),
    "WCAG": ("Use the guidelines as a floor for perceivable, operable, understandable, robust UI.", "Run keyboard, contrast, zoom, and screen-reader checks.", "claiming compliance from a color picker alone"),
}

assert len(PATTERN_ROOTS) == len(PATTERN_ADVICE) == 30
assert len(ANTI_ROOTS) == len(ANTI_FIXES) == 30
assert len(QUESTION_ROOTS) == len(QUESTION_LEVERS) == 30
assert len(CONTEXTS) == 18
assert set(CONTEXT_DETAILS) == set(CONTEXTS)
assert set(TERM_USAGE) == {term for term, _ in TERMS}
assert len(TERMS) == 34

# ---------------------------------------------------------------------------
# Domain knowledge: 12 domain guides
# ---------------------------------------------------------------------------

DOMAINS: list[dict] = [
    {
        "slug": "saas-dashboard",
        "title": "SaaS Dashboard",
        "mode": "Operate",
        "subject": "a subscription analytics product for operations teams",
        "job": "surface the top exception and the next safe action",
        "audience": "returning operators who scan daily, not prospects",
        "success": "an operator spots the outlier, understands its cause, and acts without leaving the view",
        "signatures": [
            ("exception rail", "A persistent left rail lists what needs attention now; charts explain causes rather than decorate the shell.", "Screenshot the first viewport; the rail must be the first thing the eye lands on."),
            ("one chart language", "Every chart shares one accent, one grid rhythm, and one annotation style so cross-reading is instant.", "Overlay two charts; their grids and labels should align without adjustment."),
            ("live numbers with tabular figures", "KPI values use tabular numerals and stable widths so updates never shift the row.", "Change 1 to 10,000 in the DOM; no neighbor may move."),
            ("calm density", "Information density is high but grouping is carried by spacing tokens and hairlines, not boxes.", "Squint at the view; groups should still read without any card borders."),
        ],
        "palette": "Neutral surfaces carry 90% of the screen; the accent marks only the selected series and the primary action. Status colors are semantic (ok / warn / critical) and never decorative. Dark mode re-derives elevation from surfaces, not shadows.",
        "type": "One grotesque for UI plus tabular numerals for data. KPI scale uses clamp() so 320px and 1440px share one ratio. Labels sit at 12-13px with >= 4.5:1 contrast; never below 12px for anything actionable.",
        "layout": "Shell grid: fixed nav, flexible content, optional detail drawer. The first viewport answers what changed, what needs me, and what is safe to ignore. Charts sit above tables; tables keep a pinned identity column.",
        "wireframe": [
            "+------------------+--------------------------------------+",
            "| nav  | exception  |  KPI row (tabular numerals)          |",
            "|      | rail       |  trend chart (one accent, annotated) |",
            "|      | needs now  |  breakdown table (pinned column)     |",
            "|      | ---------- |  secondary panels (hairline rules)   |",
            "+------------------+--------------------------------------+",
        ],
        "motion": "Only data changes animate: numbers tween with tabular figures, chart series morph, the exception rail inserts with a single 120ms slide. No entrance animation on load. Reduced motion swaps all of it for instant updates.",
        "components": [
            ("data-table", "Pinned identity column, semantic headers, keyboard sort/filter", "--component data-table --mode operate"),
            ("chart", "One accent, direct labels, table fallback", "--component chart"),
            ("command-palette", "Keyboard jump between views and saved queries", "--component command-palette"),
            ("date-picker", "Relative ranges (7d/30d/QTD) as the default", "--component date-picker"),
            ("toast", "Only for completed background jobs, never for data state", "--component notification"),
        ],
        "states": [
            ("loading", "Reserve final geometry; skeleton rows match column widths; no centered spinner."),
            ("empty", "Name the missing connection or window; one action to fix it."),
            ("stale", "Show last-updated time and a refresh control; never imply live data when it is not."),
            ("partial", "Render what loaded and label the failed slice instead of blanking the panel."),
            ("error", "Inline in the panel with retry; the shell keeps working."),
            ("zero-result", "Say which filter excluded everything; offer to clear it."),
        ],
        "content": [
            "Use operator vocabulary (payout, retry, mismatch), not marketing nouns.",
            "Every metric carries unit, window, and comparison basis.",
            "Annotations name causes in one line: 'Retry volume up after 14:02 deploy'.",
            "Timestamps show local time with a tooltip for UTC.",
            "Money uses tabular numerals and a fixed decimal policy per currency.",
            "Destructive row actions confirm with the object name, not 'Are you sure?'.",
        ],
        "a11y": [
            "Charts have a table fallback with the same numbers and a text summary of the trend.",
            "The exception rail is a labeled nav region; each item is a link, not a div.",
            "Live updates use polite live regions only for job completion, not every tick.",
            "Color-blind safe status: icon plus text plus color on every state.",
            "Keyboard order follows visual order: rail, KPIs, chart controls, table.",
            "200% zoom keeps the KPI row wrapping without horizontal scroll.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component data-table --stack react --mode operate --limit 5",
            "python3 scripts/query_catalog.py --component chart --license MIT --limit 5",
            "python3 scripts/query_catalog.py --query \"date picker\" --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the operator, the exception they fear, and the action they take next.",
            "Plan: exception rail + KPI row + one annotated chart; write the three principles.",
            "Challenge: swap test against a generic analytics template; change the most default chart.",
            "Build: shell first with real data shapes, then the rail, then one chart end to end.",
            "Critique: squint test, keyboard walk, 320px screenshot, contrast on every status pair.",
            "Iterate: fix the one thing the stranger noticed; re-run the critique.",
        ],
        "critique": [
            "Does the first viewport answer what changed and what needs me?",
            "Is exactly one series/accent carrying meaning per chart?",
            "Do KPI numbers stay put when values change width?",
            "Is every status readable in grayscale (icon + text)?",
            "Does the table work at 320px without hiding the identity column?",
            "Are loading, empty, stale, partial, error, and zero-result all designed?",
            "Does reduced motion leave every state change understandable?",
            "Would a competitor's logo swap fail this layout?",
        ],
        "failures": [
            "Twelve equal KPI cards with no reading order.",
            "Rainbow charts whose colors mean nothing.",
            "Tables that scroll horizontally on mobile with the action column offscreen.",
            "Spinners that replace the whole shell on every filter change.",
            "Toasts for every row update, burying the exception rail.",
        ],
        "copy": [
            ("Something went wrong", "Retry failed: payout service timed out at 14:02 UTC. Your data is safe."),
            ("No data", "No payouts in the last 7 days. Connect a source or widen the range."),
            ("Are you sure?", "Cancel the $4,120 payout to Northwind? This cannot be undone."),
            ("Updated", "Synced 2 minutes ago - 14 accounts, 0 errors"),
        ],
        "handoff": [
            "Ship the state matrix with the component, not after it.",
            "Record which catalog entries were chosen and why in the design plan.",
            "Pin the chart annotation style in the design system doc.",
            "Keep the exception rail copy in the repo so it can be reviewed as content.",
        ],
    },
    {
        "slug": "documentation-site",
        "title": "Documentation Site",
        "mode": "Read",
        "subject": "technical documentation for a developer tool",
        "job": "answer one narrow question and get the reader to a working answer",
        "audience": "developers mid-task, scanning, often mid-error",
        "success": "a reader finds the answer, copies a working snippet, and leaves without opening a ticket",
        "signatures": [
            ("answer-first article", "The first screen states the answer; context and caveats follow beneath it.", "Hide everything below the fold; the answer must still be complete."),
            ("persistent map", "A sidebar tree plus on-page TOC keeps position visible during long scrolls.", "Scroll 80% down; the sidebar must still show where you are."),
            ("versioned truth", "Every page declares version, last-verified date, and prerequisites.", "Check any snippet; its version context is one glance away."),
            ("copyable proof", "Every code block runs as shown, with language, filename, and copy control.", "Paste any block into a clean environment without edits."),
        ],
        "palette": "One neutral ramp for chrome, one accent for links and the current nav item. Code blocks get their own surface token so light/dark themes never invert them accidentally. Focus rings use the accent at >= 3:1 against both surfaces.",
        "type": "UI face plus a mono face for code and inline identifiers. Body measure 65-75ch. Headings use a stepping scale so the TOC outline matches the visual outline. Inline code gets a tinted background, not just a font change.",
        "layout": "Three columns on wide screens: nav tree, article, on-page TOC. Below 960px the TOC collapses to a disclosure; below 720px nav becomes a drawer. Code blocks scroll horizontally inside themselves, never the page.",
        "wireframe": [
            "+------------+---------------------------+----------+",
            "| nav tree   | article                   | on-page  |",
            "| (sticky)   |  h1 + answer              | TOC      |",
            "|            |  code blocks + callouts   | (sticky) |",
            "|            |  prev/next footer         |          |",
            "+------------+---------------------------+----------+",
        ],
        "motion": "Almost none. Anchor jumps smooth-scroll only when reduced motion is off; the TOC active indicator moves instantly. Copy-button feedback is a 150ms label swap. Search results render without animation.",
        "components": [
            ("tabs", "Version or language switching without page reload", "--component tabs"),
            ("accordion", "FAQ and troubleshooting disclosure", "--component accordion"),
            ("code-block", "Filename, language, copy control, line highlights", "--query \"code block\""),
            ("command-palette", "Keyboard search across docs", "--component command-palette"),
            ("callout", "Warning/note with icon + text, not color alone", "--query callout"),
        ],
        "states": [
            ("loading", "Show article chrome immediately; content streams in place."),
            ("empty-search", "Suggest rephrased terms and link the getting-started page."),
            ("404", "Explain the page moved with search and the nav tree, not a bare error."),
            ("outdated", "Banner with last-verified date and a link to the current version."),
            ("snippet-error", "Inline note under the block with the fix, kept in the repo."),
            ("offline", "Serve the last cached article with a visible stale marker."),
        ],
        "content": [
            "Start with the verb-form question the reader typed: 'How do I ...'.",
            "Prerequisites appear before the first command, not in a footnote.",
            "Every command shows its expected output so readers can verify.",
            "Warn before irreversible steps with the exact consequence.",
            "Link the concept page once; repeat the snippet, not the explanation.",
            "Date every 'as of' claim next to the version selector.",
        ],
        "a11y": [
            "Semantic article/nav/aside landmarks; heading levels never skip.",
            "Skip link to content is the first focusable element.",
            "Code blocks are scrollable regions with tabindex=0 and an accessible name.",
            "The on-page TOC marks the current section with aria-current.",
            "Search combobox follows the ARIA combobox pattern with live result counts.",
            "Anchor targets scroll into view without hiding under the sticky header.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component tabs --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"documentation\" --limit 5",
            "python3 scripts/query_catalog.py --query \"search\" --stack react --limit 5",
        ],
        "workflow": [
            "Ground: list the top ten questions support actually receives.",
            "Plan: answer-first template, version banner, three-column shell.",
            "Challenge: similar-prompt test against the default docs template.",
            "Build: one complete article end to end, including error and offline states.",
            "Critique: task-completion walk with a first-time reader; copy/paste every snippet.",
            "Iterate: rewrite whatever confused the reader; re-run the walk.",
        ],
        "critique": [
            "Is the answer visible before any scroll on the target page?",
            "Does every snippet state version and prerequisites?",
            "Is the measure within 65-75 characters at max width?",
            "Does the nav show current position at every scroll depth?",
            "Are code blocks independently scrollable with visible focus?",
            "Does search empty-state offer a real next step?",
            "Is the 404 page a recovery path, not a dead end?",
            "Would the layout survive a competitor's logo swap?",
        ],
        "failures": [
            "A hero image pushing the answer below the fold.",
            "Code blocks that scroll the whole page sideways.",
            "Version selectors that silently show wrong-version snippets.",
            "Dead prev/next links at the start and end of a section.",
            "Anchor jumps that land under the sticky header.",
        ],
        "copy": [
            ("Learn more", "How retries work: exponential backoff after the 2nd failure"),
            ("Coming soon", "This page covers v3.2. For v3.0, see the migration guide."),
            ("Error 404", "That page moved. Search the docs or start with Getting started."),
            ("Note", "Requires the CLI v2.4+ - run `tool --version` to check."),
        ],
        "handoff": [
            "Ship the article template with its states as a component.",
            "Keep the snippet inventory in the repo so CI can smoke-test commands.",
            "Record the version-banner policy in the design system doc.",
            "Hand over the search index format with the UI.",
        ],
    },
    {
        "slug": "ecommerce-storefront",
        "title": "E-commerce Storefront",
        "mode": "Persuade",
        "subject": "a direct-to-consumer store for a single product line",
        "job": "move a hesitant visitor from interest to a confident purchase",
        "audience": "first-time buyers comparing options on a phone",
        "success": "the buyer understands the offer, trusts the terms, and completes checkout without surprises",
        "signatures": [
            ("product-first hero", "The product in use owns the viewport; copy states the one differentiator, not three claims.", "Squint at 320px; the product must still be recognizable."),
            ("honest comparison", "Specs and fit are compared in aligned rows, not three equal marketing cards.", "Ask a reader to find one attribute across options; it takes one glance."),
            ("trust near the decision", "Shipping, returns, and warranty sit beside the buy button, not in the footer.", "Screenshot the add-to-cart moment; terms are visible without scrolling."),
            ("one accent path", "The buy action is the only filled accent button on the page.", "Count filled accent buttons in the viewport; the answer must be one."),
        ],
        "palette": "Neutral canvas so product photography carries color. One accent reserved for purchase actions and stock status. Sale styling uses text + badge, never a second accent. Contrast pairs are checked on image overlays with the lightest approved photo.",
        "type": "Display face only for the product name; everything else one UI face. Prices use tabular numerals. Body measure stays tight for mobile scanning; spec tables get mono figures for alignment.",
        "layout": "Mobile-first single column: product, proof, variants, terms, related. Desktop adds a sticky media gallery left, decision column right. The buy bar pins to the bottom on mobile once the inline CTA scrolls away - one persistent action, not two competing ones.",
        "wireframe": [
            "+----------------+------------------------+",
            "| media gallery  | title, price, variants |",
            "| (sticky on     | stock + terms inline   |",
            "|  desktop)      | [ add to cart ]        |",
            "|                | trust row              |",
            "+----------------+------------------------+",
            "| proof: reviews, specs table, shipping    |",
            "+------------------------------------------+",
        ],
        "motion": "Variant switches crossfade the image in 120ms; the cart count nudges once on add. No carousels auto-advance. Reduced motion makes variant swaps instant. Page transitions stay native.",
        "components": [
            ("image-gallery", "Thumb strip, zoom, keyboard arrows", "--component carousel"),
            ("select", "Size/variant pickers with stock state", "--component select"),
            ("accordion", "Shipping, returns, size guide", "--component accordion"),
            ("toast", "Add-to-cart confirmation with a link to cart", "--component notification"),
            ("data-table", "Spec comparison at desktop widths", "--component data-table"),
        ],
        "states": [
            ("loading", "Reserve image aspect-ratio; text and price render first."),
            ("out-of-stock", "Variant disables with a restock notice, not a dead button."),
            ("sale", "Original price struck through with the discount stated in text."),
            ("cart-empty", "Show the last viewed product and one continue-shopping path."),
            ("payment-error", "Inline on the field with the issuer's reason; form keeps input."),
            ("promo-invalid", "Explain which code failed and why; keep the cart intact."),
        ],
        "content": [
            "Lead with the specific difference: material, fit, or guarantee.",
            "Sizes link to a real guide with measurements, not 'true to size'.",
            "Shipping estimate states a date range before checkout, not after.",
            "Reviews show rating distribution and verified-purchase marks.",
            "Stock messages are honest: '3 left' only when the data says so.",
            "Fine print is readable at 14px; contrast never sacrificed for style.",
        ],
        "a11y": [
            "Variant radios are a real radio group with fieldset and legend.",
            "Price changes announce via polite live region on variant switch.",
            "Images have alt text describing the product, not 'image1.jpg'.",
            "The mobile buy bar does not cover focused inputs at 200% zoom.",
            "Focus moves to the cart confirmation, not nowhere.",
            "All controls meet 44px touch targets with visible focus.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component select --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"product gallery\" --limit 5",
            "python3 scripts/query_catalog.py --component form --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the product, the buyer's doubt, and the proof that resolves it.",
            "Plan: product-first hero, aligned spec rows, trust-near-decision.",
            "Challenge: similar-prompt test against the default store template.",
            "Build: PDP end to end including variant, stock, and payment-error states.",
            "Critique: 320px purchase walk, contrast on image overlays, keyboard variant test.",
            "Iterate: fix the biggest surprise between add-to-cart and order review.",
        ],
        "critique": [
            "Is exactly one filled accent button visible per viewport?",
            "Do shipping and returns appear beside the buy action?",
            "Does the spec comparison survive a grayscale screenshot?",
            "Are variant controls real radios with visible focus?",
            "Does the payment-error state preserve all input?",
            "Is the mobile buy bar out of the way at 200% zoom?",
            "Do prices and totals use tabular numerals?",
            "Would a competitor's logo swap fail this page?",
        ],
        "failures": [
            "Three equal feature cards replacing the actual product story.",
            "Auto-advancing carousels hiding the buy action.",
            "Placeholder-only variant labels that vanish when selected.",
            "Trust badges in the footer, far from the decision.",
            "Rainbow sale styling that fails contrast on photography.",
        ],
        "copy": [
            ("Free shipping!", "Free standard shipping on orders over $50 - arrives Dec 18-20"),
            ("Hurry!", "3 left in Slate/M - restock expected Jan 4"),
            ("Buy now", "Add to cart - $128, ships free, 30-day returns"),
            ("Error", "Card declined (do_not_honor). Your cart is saved - try another card."),
        ],
        "handoff": [
            "Ship the PDP with all variant and payment states wired to fixtures.",
            "Record the trust-copy placement in the design plan.",
            "Hand over the price formatting helper with the tabular-numeral spec.",
            "Keep the spec-table alignment rules in the design system doc.",
        ],
    },
    {
        "slug": "fintech-dashboard",
        "title": "Fintech Dashboard",
        "mode": "Operate",
        "subject": "a business banking and treasury product",
        "job": "make money movement safe, legible, and reversible",
        "audience": "finance operators who fear irreversible mistakes",
        "success": "every amount, counterparty, and consequence is verifiable before anything is submitted",
        "signatures": [
            ("amounts as the hero", "Balances and movements use large tabular figures with currency and account context attached.", "Cover the labels; the numbers must still say whose money and when."),
            ("two-step confirmation", "Irreversible actions show a review step with the exact delta, not a modal warning.", "Submit flow: the review screen names amount, counterparty, and effect."),
            ("audit trail in the UI", "Every state change leaves a visible, timestamped entry the operator can read.", "After any action, the trail shows what happened without leaving the page."),
            ("risk as hierarchy", "Risk level is carried by position and wording, not by alarming color.", "Screenshot in grayscale; the riskiest item still reads first."),
        ],
        "palette": "Near-neutral surfaces; one accent for the primary safe action; semantic status for pending/cleared/failed. Danger states use wording plus icon, with red reserved for confirmed loss. Dark mode re-derives every pair from tokens.",
        "type": "Tabular numerals everywhere money appears; aligned decimal columns. Labels name the account and currency. Small text never below 12px, and every amount keeps >= 4.5:1 contrast including muted history rows.",
        "layout": "Overview answers what needs approval today. Detail views keep the amount rail sticky while the transaction list scrolls. Approve and reject sit at the end of a review column, never floating over the data.",
        "wireframe": [
            "+--------+-------------------------------+",
            "| nav    | balances (tabular figures)    |",
            "|        | approvals queue (risk order)  |",
            "|        | review column: amount, delta, |",
            "|        | counterparty, [approve][reject]|",
            "+--------+-------------------------------+",
        ],
        "motion": "Status transitions are the only motion: pending to cleared slides one row. Number changes tween only when delta is small; otherwise they swap. No celebratory animation after transfers. Reduced motion is instant.",
        "components": [
            ("data-table", "Sortable, filterable transaction ledger", "--component data-table --mode operate"),
            ("dialog", "Review-and-confirm for irreversible actions", "--component dialog"),
            ("date-picker", "Statement ranges and schedule dates", "--component date-picker"),
            ("tabs", "Accounts, cards, beneficiaries views", "--component tabs"),
            ("command-palette", "Jump to account, payee, or action", "--component command-palette"),
        ],
        "states": [
            ("pending", "Shown as pending with expected clear time, never as done."),
            ("failed", "Names the failure reason and the safe next step; funds shown where they are."),
            ("limit", "Explains which limit was hit, the number, and how to raise it."),
            ("mfa", "Step-up prompt preserves the in-progress action."),
            ("stale-balance", "Timestamp on the balance; refresh offered, never silent."),
            ("disputed", "Dispute state is distinct from failed with its own trail entry."),
        ],
        "content": [
            "Amounts always carry currency and account nickname.",
            "Counterparty names are the stored legal name, not a nickname, at confirm.",
            "Fees are broken out before submission, not netted silently.",
            "Dates show timezone for anything scheduled.",
            "Plain-language explanations of holds and pending windows.",
            "Confirmation copy states reversibility: 'Cannot be undone' where true.",
        ],
        "a11y": [
            "Review steps are real forms with fieldsets, not div dialogs.",
            "Amount changes announce politely; no auto-focus on destructive controls.",
            "Error summaries link to fields and appear before the field list.",
            "Status is never color-only: icon, text, and color together.",
            "Keyboard approval flow completes without a mouse, including step-up.",
            "Statements remain readable at 200% zoom without clipped figures.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component data-table --mode operate --limit 5",
            "python3 scripts/query_catalog.py --component dialog --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"date picker\" --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the money movement, the fear, and the verification that calms it.",
            "Plan: amount-first layout, two-step confirm, audit trail in the UI.",
            "Challenge: default-dependency test on the confirm modal; justify or replace.",
            "Build: transfer flow end to end including limit, MFA, and failed states.",
            "Critique: keyboard-only transfer, grayscale risk test, 320px amount check.",
            "Iterate: remove every place where an amount could be misread.",
        ],
        "critique": [
            "Does every amount show currency and account context?",
            "Is the review step before every irreversible action?",
            "Does the audit trail update without a page reload?",
            "Is risk legible in grayscale?",
            "Do failure states name cause and next step?",
            "Are focus and live regions correct through step-up MFA?",
            "Do tabular figures keep decimal columns aligned at 320px?",
            "Would a competitor's logo swap fail this layout?",
        ],
        "failures": [
            "A warning modal as the only review before a transfer.",
            "Amounts in proportional figures that shift columns.",
            "Green/red as the only status cue.",
            "Silent fee netting at the confirm step.",
            "A spinner replacing the whole form on validation errors.",
        ],
        "copy": [
            ("Are you sure?", "Send $12,400 to Northwind Ltd? Arrives Dec 19. Cannot be undone."),
            ("Something failed", "Transfer declined: exceeds your $10,000 single-payment limit. Raise the limit or split the payment."),
            ("Success", "Sent $12,400 to Northwind Ltd - reference TX-8841, visible in Activity."),
            ("Pending", "Pending: expected to clear by Dec 19, 5:00 PM UTC"),
        ],
        "handoff": [
            "Ship the transfer flow with fixture-driven limit and MFA states.",
            "Record reversibility rules for each action type in the design plan.",
            "Hand over number formatting with the tabular-numeral spec.",
            "Keep audit-trail copy reviewable in the repo.",
        ],
    },
    {
        "slug": "health-portal",
        "title": "Health Portal",
        "mode": "Operate",
        "subject": "a patient portal for appointments, records, and messaging",
        "job": "reduce anxiety by making the next health action obvious",
        "audience": "patients of varying ability, often stressed or in a hurry",
        "success": "a patient finds the next appointment, the needed record, or the right message thread in under a minute",
        "signatures": [
            ("next-action card", "The top of every screen shows the single most time-sensitive action with its deadline.", "Squint at the first viewport; one action must read as 'now'."),
            ("plain-language records", "Clinical terms are paired with everyday wording, never replaced by jargon.", "Read any lab row aloud; a non-clinician should understand the direction."),
            ("calm status system", "Status uses icon, text, and a restrained color so nothing screams.", "Screenshot in grayscale; urgency still reads correctly."),
            ("human contact path", "Every screen keeps one visible path to a real person.", "On any page, the route to help is visible without scrolling."),
        ],
        "palette": "Soft neutral surfaces; one accent for primary actions; status colors desaturated and always paired with text. No red floods. Contrast checked for body, muted, and disabled text in both themes.",
        "type": "Highly legible UI face at generous sizes; body never below 16px on mobile. Numbers (dates, dosages) use tabular figures. Reading measure stays 60-70ch for instructions.",
        "layout": "Mobile-first single column ordered by urgency: next action, upcoming, recent results, messages. Desktop adds a quiet left nav. Forms group by task with persistent labels; error recovery stays in place.",
        "wireframe": [
            "+----------+-------------------------------+",
            "| nav      | NEXT ACTION (deadline visible)|",
            "| (quiet)  | upcoming appointment           |",
            "|          | recent results (plain words)  |",
            "|          | messages                      |",
            "+----------+-------------------------------+",
        ],
        "motion": "Minimal. Status changes are instant; the only motion is a 120ms disclosure for record details. No pulsing urgent badges. Reduced motion removes even the disclosures' transition.",
        "components": [
            ("dialog", "Confirmations for cancel/reschedule with consequences", "--component dialog"),
            ("form", "Intake forms with save-and-resume", "--component form"),
            ("tabs", "Appointments / Records / Messages", "--component tabs"),
            ("accordion", "Record details and instructions disclosure", "--component accordion"),
            ("toast", "Save confirmations with a link to the item", "--component notification"),
        ],
        "states": [
            ("loading", "Reserve rows; never blank the next-action card."),
            ("no-appointments", "Offer booking plus phone scheduling."),
            ("message-unread", "Unread marked with weight and text, not color alone."),
            ("record-pending", "State who ordered it and when it is expected."),
            ("form-error", "Summary links to fields; entered data persists."),
            ("session-expiring", "Warn with time remaining and a continue action."),
        ],
        "content": [
            "Pair clinical terms with plain words: 'Hemoglobin A1C (blood sugar average)'.",
            "Dates always include day of week for appointments.",
            "Instructions use numbered steps with the action verb first.",
            "Consent and privacy copy is short, linked, and never pre-checked.",
            "Cost estimates state what is included and what may change.",
            "Urgent symptoms route to emergency wording, not a portal message.",
        ],
        "a11y": [
            "Forms use persistent labels, autocomplete tokens, and field-level errors.",
            "Error summaries appear before the form and move focus on submit.",
            "Status announcements are polite; urgent ones are assertive and rare.",
            "Touch targets are 44px minimum; phone numbers are tel: links.",
            "Instructions remain readable at 200% zoom with no horizontal scroll.",
            "Every icon-only control has an accessible name.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component form --stack react --limit 5",
            "python3 scripts/query_catalog.py --component dialog --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"calendar\" --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the patient's anxious moment and the action that resolves it.",
            "Plan: next-action card, plain-language pairing, one help path per screen.",
            "Challenge: anti-slop sweep - remove decorative wellness imagery.",
            "Build: appointments view end to end including cancel and session-expiry states.",
            "Critique: keyboard booking walk, grayscale status test, 320px form check.",
            "Iterate: simplify whatever required a second read.",
        ],
        "critique": [
            "Is the next action obvious in the first viewport?",
            "Are clinical terms paired with plain words?",
            "Does every status survive grayscale?",
            "Is the help path visible on every screen?",
            "Do forms preserve input through errors?",
            "Are touch targets 44px on mobile?",
            "Does 200% zoom keep instructions readable?",
            "Would a competitor's logo swap fail this portal?",
        ],
        "failures": [
            "Decorative wellness photography replacing the next action.",
            "Red alert banners for non-urgent results.",
            "Jargon-only lab names with no plain-language pairing.",
            "Session expiry that silently discards a half-filled form.",
            "Icon-only buttons with no accessible name.",
        ],
        "copy": [
            ("Lab result abnormal", "A1C: 7.2% (high) - above your 7.0% target. Your care team has been notified."),
            ("Appointment cancelled", "Cancelled: Dr. Rao, Dec 18, 9:30 AM. Rebook? Next opening is Dec 19."),
            ("Error", "We could not save this page. Your answers are still here - try again."),
            ("Urgent", "If this is an emergency, call your local emergency number now. Do not wait for a message reply."),
        ],
        "handoff": [
            "Ship intake forms with save-and-resume wired to fixtures.",
            "Record the plain-language pairing rule in the design plan.",
            "Hand over the status icon set with its text labels.",
            "Keep urgent-wording templates reviewable in the repo.",
        ],
    },
    {
        "slug": "editorial-magazine",
        "title": "Editorial Magazine",
        "mode": "Read",
        "subject": "an independent digital magazine with long-form reporting",
        "job": "earn and hold deep reading attention",
        "audience": "readers who arrive for one story and stay for the voice",
        "success": "a reader finishes the piece, understands the argument, and reaches the next-story recommendation",
        "signatures": [
            ("typographic masthead", "The publication's voice is carried by one display treatment used once per page.", "Remove the logo; the type treatment alone should still say who published this."),
            ("argument-first lede", "The standfirst states the piece's claim before any image or decoration.", "Read only the first three lines; the thesis must be clear."),
            ("margin as apparatus", "Pull quotes, captions, and sources live in a real margin, not floating boxes.", "At desktop width, the margin carries apparatus only - no ads mid-sentence."),
            ("quiet recirculation", "Next-story links appear at the natural ending, not as infinite scroll.", "Reach the end; a deliberate choice of what to read next is offered."),
        ],
        "palette": "Paper-like neutral background; ink for text; one accent for links and the section marker. Photography carries color. Dark mode is a warm charcoal, not pure black, with measured contrast on every pair.",
        "type": "Serif for body at 18-21px with 1.55-1.7 line height; one sans or grotesque for furniture (nav, captions, labels). Measure 60-70ch. Drop cap only where the house style calls for it.",
        "layout": "Article page: full-bleed opener, then a stable reading column with an optional margin apparatus above 1100px. Below that, apparatus inlines after the referencing paragraph. Sticky share controls collapse to one button.",
        "wireframe": [
            "+------------------------------------------------+",
            "| masthead / section nav                          |",
            "+------------------------------------------------+",
            "| headline + standfirst (the claim)              |",
            "| byline, date, reading time                     |",
            "+-------------------+----------------------------+",
            "| reading column    | margin: captions, quotes,  |",
            "| (60-70ch)         | sources                    |",
            "+-------------------+----------------------------+",
            "| ending: author note + next-story choice        |",
            "+------------------------------------------------+",
        ],
        "motion": "Only functional: reading progress indicator, image fade on load, share menu disclosure. No parallax, no scroll-jacking. Reduced motion disables the progress animation.",
        "components": [
            ("rich-text-editor", "Authoring side of the same typography", "--component rich-text-editor"),
            ("accordion", "Methodology and correction disclosures", "--component accordion"),
            ("tabs", "Print / web / audio versions of a piece", "--component tabs"),
            ("newsletter-form", "Inline signup at the natural ending", "--component form"),
            ("data-table", "Data journalism tables with sources", "--component data-table"),
        ],
        "states": [
            ("loading", "Reserve headline and image aspect ratios; no layout jump."),
            ("paywall", "Show the standfirst and first paragraphs, then a clear offer."),
            ("correction", "Dated correction note attached to the paragraph it fixes."),
            ("no-results", "Search suggests section pages and the archive."),
            ("slow-network", "Text renders first; images lazy-load with dimensions reserved."),
            ("archived", "Banner with original publication date and update history."),
        ],
        "content": [
            "Standfirst states the claim; deck copy never repeats the headline.",
            "Captions name who and where, with credit lines.",
            "Sources are linked at the point of claim, not dumped at the end only.",
            "Bylines carry role (reported by / edited by) where it matters.",
            "Correction language is plain: what was wrong, what is right, when.",
            "Related-story modules use editorial judgment, not pure engagement rank.",
        ],
        "a11y": [
            "Article body is one h1 with logical h2/h3 structure.",
            "Figure/figcaption pairs; decorative images get empty alt.",
            "Reading progress has a non-visual equivalent (section list).",
            "Share controls are labeled buttons, not icon soup.",
            "Contrast checked for body, captions, and pull quotes in both themes.",
            "Keyboard players for any audio/video have visible focus.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component rich-text-editor --limit 5",
            "python3 scripts/query_catalog.py --query \"newsletter\" --limit 5",
            "python3 scripts/query_catalog.py --component accordion --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the reader, the section voice, and the claim of the sample piece.",
            "Plan: masthead type treatment, argument-first lede, margin apparatus.",
            "Challenge: swap test against a generic news template.",
            "Build: one article page end to end including correction and paywall states.",
            "Critique: 3-second test, long-read scroll at 320px, contrast on captions.",
            "Iterate: remove whatever competes with the sentence being read.",
        ],
        "critique": [
            "Does the standfirst state the piece's claim?",
            "Is the type treatment used once, not everywhere?",
            "Does the margin apparatus inline cleanly below 1100px?",
            "Is the ending a deliberate next-story choice?",
            "Do captions and credits meet contrast in both themes?",
            "Are corrections attached to the fixed paragraph?",
            "Does reduced motion leave reading uninterrupted?",
            "Would a competitor's logo swap fail this page?",
        ],
        "failures": [
            "Infinite scroll with no natural ending.",
            "Three unrelated 'recommended' modules mid-article.",
            "Parallax hero that fights the headline.",
            "Caption text below 4.5:1 on photography.",
            "Share widgets that steal focus on load.",
        ],
        "copy": [
            ("Breaking!!!", "Correction, Dec 18: an earlier version misstated the vote count as 214; it was 241."),
            ("You may also like", "Next in this investigation: How the zoning vote was scheduled"),
            ("Read more", "8 min read - reported from Lucknow"),
            ("Subscribe now", "One email each Sunday: the week's three best reads. Unsubscribe anytime."),
        ],
        "handoff": [
            "Ship the article template with correction and paywall states.",
            "Record the type hierarchy and measure in the design system doc.",
            "Hand over the caption/credit pattern with the figure component.",
            "Keep related-story rules (editorial, not pure rank) in the plan.",
        ],
    },
    {
        "slug": "portfolio-studio",
        "title": "Portfolio / Studio Site",
        "mode": "Persuade",
        "subject": "a design studio's portfolio of client work",
        "job": "prove the studio's judgment, not just its output",
        "audience": "prospective clients scanning for fit and rigor",
        "success": "a visitor can name the studio's specialty and the decision-making behind one project within a minute",
        "signatures": [
            ("artifact-first grid", "Work leads with real artifacts at generous size; metadata sits beneath, quiet.", "Squint at the index; the work, not the chrome, should own the grid."),
            ("decision annotations", "Case studies annotate the choice made and the alternative rejected.", "Read one case study; the 'why' is as visible as the 'what'."),
            ("one signature transition", "A single shared-element move connects index to case study.", "With reduced motion on, navigation is instant and still clear."),
            ("voice in the margins", "Studio principles appear as short margin notes, not a manifesto page.", "A visitor can quote one principle after a single scroll."),
        ],
        "palette": "Gallery-neutral background so project imagery carries all color. One accent for links and the active filter. Project-specific palettes live inside case studies only.",
        "type": "One display treatment for project titles, one UI face for everything else. Captions are small but >= 4.5:1. Titles wrap without clipping at 320px.",
        "layout": "Index: two-column artifact grid on desktop, single column on mobile, with filters as a quiet toolbar. Case study: full-bleed opener, then a stable narrative column with image breakouts. Contact is one scroll away from anywhere.",
        "wireframe": [
            "+------------------------------------------------+",
            "| studio name            work / about / contact  |",
            "+------------------------------------------------+",
            "| filter toolbar (quiet)                         |",
            "+----------------------+-------------------------+",
            "| artifact        meta | artifact           meta |",
            "| artifact        meta | artifact           meta |",
            "+----------------------+-------------------------+",
            "| case study: opener, narrative column, breakout |",
            "+------------------------------------------------+",
        ],
        "motion": "One shared-element transition index to case study; image reveal on scroll is opacity-only. Filter changes reflow without animation. Reduced motion makes navigation instant.",
        "components": [
            ("tabs", "Work filters by discipline", "--component tabs"),
            ("dialog", "Lightbox for artifact detail", "--component dialog"),
            ("accordion", "Services and engagement details", "--component accordion"),
            ("form", "Project inquiry with budget range", "--component form"),
            ("command-palette", "Jump to project or discipline", "--component command-palette"),
        ],
        "states": [
            ("loading", "Reserve artifact aspect ratios; titles render first."),
            ("filter-empty", "Explain the filter combination and offer to clear it."),
            ("case-study-missing", "Honest placeholder with expected publication, not a 404."),
            ("inquiry-sent", "Confirmation restates what was sent and the reply window."),
            ("image-error", "Project title and meta still render with a neutral placeholder."),
            ("offline", "Cached index with a stale marker and working case-study text."),
        ],
        "content": [
            "Project titles name the client and the outcome, not a mood.",
            "Each case study states the constraint that made the work interesting.",
            "Metrics carry source and window; no invented percentages.",
            "Services copy describes engagements, not adjectives.",
            "Contact states response time and fit criteria honestly.",
            "Captions credit collaborators where credit is due.",
        ],
        "a11y": [
            "Filter toolbar is a labeled group with aria-pressed states.",
            "Grid items are links with descriptive accessible names.",
            "Lightbox traps focus, closes on Escape, and restores focus.",
            "Decorative motion respects prefers-reduced-motion.",
            "All imagery has meaningful alt or empty alt when decorative.",
            "Contact form errors are linked and announced.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component dialog --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"masonry\" --limit 5",
            "python3 scripts/query_catalog.py --component form --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the studio's specialty and the skepticism of the visitor.",
            "Plan: artifact-first grid, decision annotations, one signature transition.",
            "Challenge: similar-prompt test against five other studio sites.",
            "Build: index plus one full case study including filter-empty and lightbox states.",
            "Critique: 3-second specialty test, 320px grid, keyboard lightbox walk.",
            "Iterate: strengthen the one decision that makes the studio recognizable.",
        ],
        "critique": [
            "Can a stranger name the specialty in three seconds?",
            "Does every case study show the decision, not just the deliverable?",
            "Is there exactly one signature transition?",
            "Do filters expose their state to assistive tech?",
            "Does the lightbox restore focus on close?",
            "Are project images' aspect ratios reserved (no CLS)?",
            "Is contact reachable from every page in one action?",
            "Would a competitor's logo swap fail this site?",
        ],
        "failures": [
            "A grid of identical thumbnails with no hierarchy.",
            "Case studies that only show final renders.",
            "Three competing hover treatments across the grid.",
            "Muted gray captions below 4.5:1.",
            "A contact page that is a dead end instead of a form.",
        ],
        "copy": [
            ("We craft beautiful experiences", "We design checkout systems for grocery retailers - see 3 rebuilds"),
            ("Learn more", "Read the case study: cutting checkout abandonment by redesigning address entry"),
            ("Get in touch", "New projects: reply within 2 business days. Fit: product teams of 5-50."),
            ("Coming soon", "Case study publishing Jan 2027 - the product ships in Q4."),
        ],
        "handoff": [
            "Ship index and one case study as the reference implementation.",
            "Record the signature transition spec with its reduced-motion fallback.",
            "Hand over the filter state model with the toolbar component.",
            "Keep collaborator credits in the content model, not hardcoded.",
        ],
    },
    {
        "slug": "education-platform",
        "title": "Education Platform",
        "mode": "Read",
        "subject": "a course platform for self-paced technical learning",
        "job": "keep a learner moving from lesson to completed exercise",
        "audience": "motivated beginners who lose momentum at friction points",
        "success": "a learner finishes the current lesson, submits the exercise, and knows exactly what is next",
        "signatures": [
            ("progress as map", "Progress is a persistent map showing done, current, and locked - not a percent bar alone.", "Cover the numbers; the map alone must show where the learner is."),
            ("try-before-read", "Each lesson opens with the exercise the reader will complete.", "Read only the lesson opener; the goal is explicit."),
            ("feedback beside work", "Exercise feedback appears next to the submitted code, not in a separate inbox.", "Submit an answer; the critique is on the same screen."),
            ("streak without guilt", "Continuity is shown calmly; missed days never shame the learner.", "Skip a day; the return path is encouraging and concrete."),
        ],
        "palette": "Calm neutral base; one accent for the current lesson and primary action; success styling is restrained and text-paired. Code blocks keep their own surface in both themes.",
        "type": "UI face plus mono for code. Lesson body at 17-19px, measure 60-70ch. Exercise prompts use weight and spacing, not color, to stand apart.",
        "layout": "Two-pane on desktop: lesson content left, exercise and feedback right. Single column on mobile with the exercise pinned after the concept. The map is always reachable in one tap.",
        "wireframe": [
            "+------------+------------------+------------+",
            "| lesson map | lesson content   | exercise   |",
            "| (done,     | concept + example| prompt,    |",
            "|  current,  |                  | editor,    |",
            "|  locked)   |                  | feedback   |",
            "+------------+------------------+------------+",
        ],
        "motion": "Lesson transitions are a 150ms crossfade; completion checkmarks draw once. No confetti. Reduced motion makes map changes instant.",
        "components": [
            ("tabs", "Lesson / Exercise / Discussion views", "--component tabs"),
            ("rich-text-editor", "Exercise code input with run control", "--component rich-text-editor"),
            ("accordion", "Hint disclosure that does not spoil", "--component accordion"),
            ("dialog", "Destructive actions: reset exercise, leave path", "--component dialog"),
            ("toast", "Run and submit confirmations", "--component notification"),
        ],
        "states": [
            ("not-started", "Lesson shows estimated time and the skill it unlocks."),
            ("in-progress", "Resume button lands at the exact scroll and exercise state."),
            ("attempt-failed", "Feedback names the failing expectation, keeps the attempt."),
            ("completed", "Checkmark plus the next lesson title, one tap away."),
            ("locked", "Shows the prerequisite lesson as the unlock path."),
            ("offline", "Downloaded lesson works; sync state is visible."),
        ],
        "content": [
            "Every lesson states one observable outcome in verb form.",
            "Examples run as shown; expected output is printed beneath.",
            "Hints escalate: nudge, then pattern, never the full answer.",
            "Prerequisites link directly to the lesson, not a glossary.",
            "Completion copy names the skill gained, not just 'done'.",
            "Discussion prompts ask for the decision, not the definition.",
        ],
        "a11y": [
            "Lesson map is a labeled nav with aria-current on the active lesson.",
            "Exercise editor is a real textarea or a labeled code editor region.",
            "Run/submit feedback uses polite live regions.",
            "Keyboard learners can complete a full lesson without a mouse.",
            "Contrast passes for code tokens, comments, and errors in both themes.",
            "200% zoom keeps the two-pane layout stacking without loss.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component rich-text-editor --limit 5",
            "python3 scripts/query_catalog.py --query \"code editor\" --limit 5",
            "python3 scripts/query_catalog.py --component tabs --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the learner, the stuck point, and the moment of momentum.",
            "Plan: map-first progress, try-before-read, feedback beside work.",
            "Challenge: default-dependency test on gamification badges; justify or cut.",
            "Build: one lesson end to end including failed attempt and locked states.",
            "Critique: complete the lesson by keyboard, 320px, reduced motion on.",
            "Iterate: remove every step that does not serve finishing the exercise.",
        ],
        "critique": [
            "Does the map alone show done, current, and locked?",
            "Does each lesson open with its exercise?",
            "Is feedback beside the submitted work?",
            "Do failed attempts keep the learner's input?",
            "Is completion one tap from the next lesson?",
            "Are hints escalating rather than spoiling?",
            "Does the full lesson work by keyboard alone?",
            "Would a competitor's logo swap fail this layout?",
        ],
        "failures": [
            "Confetti and streaks that shame a missed day.",
            "Feedback in a separate notifications inbox.",
            "A percent bar with no map of what remains.",
            "Locked lessons with no visible unlock path.",
            "Code blocks that scroll the page sideways on mobile.",
        ],
        "copy": [
            ("Great job!", "Lesson 4 complete: you can now trace a request through middleware."),
            ("Wrong answer", "Not quite - your loop runs before the data loads. Try awaiting the fetch first."),
            ("Streak lost", "Welcome back. Pick up at Lesson 4 - your progress is saved."),
            ("Locked", "Complete 'CSS cascade' to unlock 'Specificity in the wild'."),
        ],
        "handoff": [
            "Ship the lesson template with all progress states wired.",
            "Record the hint-escalation policy in the content model.",
            "Hand over the map component with its aria-current behavior.",
            "Keep exercise fixtures in the repo for CI smoke tests.",
        ],
    },
    {
        "slug": "nonprofit-campaign",
        "title": "Nonprofit Campaign",
        "mode": "Persuade",
        "subject": "a single-issue advocacy campaign with donation and petition actions",
        "job": "convert concern into one concrete action",
        "audience": "sympathetic visitors with limited time and trust to spend",
        "success": "a visitor donates or signs within two minutes and receives an immediate, honest confirmation",
        "signatures": [
            ("one action above all", "The first viewport offers one primary action; secondary paths wait below the fold.", "Squint at the hero; exactly one action reads as the thing to do."),
            ("impact with receipts", "Every impact claim carries a figure, its source, and its date.", "Check any number; the denominator and date are present."),
            ("trust adjacent to payment", "Financial accountability and refund policy sit beside the donate form.", "Screenshot the payment step; trust evidence is in frame."),
            ("dignity in imagery", "Photographs show agency and context, not helplessness.", "Read the caption; the subject is named with agency, not pity."),
        ],
        "palette": "One accent for the action path; neutrals everywhere else; status colors only for form states. Dark mode re-derives surfaces; donation amounts never rely on color to show selection.",
        "type": "Strong display for the ask; highly legible body for the case. Amounts use tabular figures. Body measure stays 60-70ch so the case reads quickly on a phone.",
        "layout": "Mobile-first: case, impact proof, action form. Desktop pairs the case column with a sticky action card. The form is short: amount, payment, confirmation - nothing else before the ask.",
        "wireframe": [
            "+----------------+------------------------+",
            "| headline (ask) | action card (sticky)   |",
            "| case in three  | amounts (radios)       |",
            "| proof points   | payment                |",
            "| impact figures | [ give now ]           |",
            "|                | trust row              |",
            "+----------------+------------------------+",
        ],
        "motion": "Amount selection updates the impact line instantly; the confirmation draws a single check. No autoplay video. Reduced motion removes the check animation.",
        "components": [
            ("form", "Donation and petition forms", "--component form"),
            ("tabs", "One-time / monthly giving", "--component tabs"),
            ("dialog", "Payment review with the exact amount", "--component dialog"),
            ("accordion", "Where the money goes, accountability", "--component accordion"),
            ("toast", "Signed/donated confirmation with receipt link", "--component notification"),
        ],
        "states": [
            ("amount-selected", "Impact line restates what the amount funds, sourced."),
            ("payment-declined", "Inline retry with card reason; form keeps all input."),
            ("already-signed", "Recognizes a returning signer; offers share instead."),
            ("processing", "Button shows progress; double-submit prevented."),
            ("goal-progress", "Progress states the goal, raised, and date - never fake urgency."),
            ("offline", "Form saves locally and states that it will submit when back."),
        ],
        "content": [
            "The ask is a verb: 'Sign the petition', 'Give $25'.",
            "Impact claims carry figure, source, date - no orphan percentages.",
            "Privacy copy states exactly what happens to the email.",
            "Receipts restate amount, date, and tax status where applicable.",
            "Update emails are promised with a cadence, not 'newsletters'.",
            "Urgency is real (deadline) or absent - never manufactured.",
        ],
        "a11y": [
            "Amount choices are a radio group with a visible selected state.",
            "Form errors are field-level with a summary that receives focus.",
            "Impact updates are polite live regions, not focus stealers.",
            "The sticky action card never covers focused fields at 200% zoom.",
            "All controls meet 44px targets with visible focus rings.",
            "Petition success moves focus to the confirmation heading.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component form --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"donation\" --limit 5",
            "python3 scripts/query_catalog.py --component accordion --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the cause, the skeptic's objection, and the proof that answers it.",
            "Plan: one-action hero, sourced impact, trust beside payment.",
            "Challenge: similar-prompt test against five campaign templates.",
            "Build: donate flow end to end including declined payment and already-signed states.",
            "Critique: two-minute mobile donation walk, grayscale amount test, keyboard sign.",
            "Iterate: cut every field and claim that does not serve the action.",
        ],
        "critique": [
            "Is exactly one primary action in the first viewport?",
            "Does every impact claim carry figure, source, and date?",
            "Is trust evidence beside the payment form?",
            "Do amount radios expose selection without color alone?",
            "Does declined payment preserve all input?",
            "Is urgency real or absent - never manufactured?",
            "Does the confirmation move focus and offer a receipt?",
            "Would a competitor's logo swap fail this page?",
        ],
        "failures": [
            "Manufactured countdown timers over the donate button.",
            "Orphan statistics with no source.",
            "A six-field form before the ask.",
            "Pity imagery with no agency or naming.",
            "Color-only amount selection that fails grayscale.",
        ],
        "copy": [
            ("Donate now", "Give $25 - funds one week of legal aid for one family (source: 2026 impact report)"),
            ("Sign up", "Sign: your name joins 48,213 others. We email only campaign updates, twice a month."),
            ("Urgence", "The vote is scheduled Dec 20 - signatures close Dec 19, 11:59 PM."),
            ("Thanks", "Signed. Here is your receipt and the three things happening next."),
        ],
        "handoff": [
            "Ship the donate and petition flows with all payment states.",
            "Record the sourced-claim rule in the content model.",
            "Hand over the amount radio group with its grayscale-safe selected state.",
            "Keep trust-copy templates reviewable in the repo.",
        ],
    },
    {
        "slug": "hospitality-booking",
        "title": "Hospitality Booking",
        "mode": "Persuade",
        "subject": "a boutique hotel direct-booking site",
        "job": "replace the OTA habit with a confident direct booking",
        "audience": "travelers comparing options, wary of hidden fees",
        "success": "a guest picks dates, sees the true total, and books without a fee surprise",
        "signatures": [
            ("real rooms, real light", "Room photography shows the actual room in daylight; no wide-angle fiction.", "Compare the photo to the room list; what you see is what is bookable."),
            ("total-price honesty", "The price shown includes taxes and fees before checkout.", "Screenshot any room card; the total is already there."),
            ("availability as design", "Dates, occupancy, and rate plan are one compact control, not three modals.", "Book from a phone in one thumb path without a modal maze."),
            ("place in the margins", "Neighborhood and house facts sit beside booking, not buried in tabs.", "On the booking card, the reason to stay is in frame."),
        ],
        "palette": "Warm neutral surfaces from the property's materials; one accent for availability and the book action; unavailable dates are muted with text, not just gray. Contrast checked on photo overlays.",
        "type": "Editorial display for the property name; UI face for booking; tabular figures for rates and totals. Body never below 16px on mobile.",
        "layout": "Mobile-first: hero photo, room list with inline booking bar, place facts, policy. Desktop keeps a sticky booking bar with dates and total. Room cards are rows with aligned rates, not a grid of equal tiles.",
        "wireframe": [
            "+------------------------------------------------+",
            "| hero: real room photo, property name           |",
            "+------------------------------------------------+",
            "| booking bar: dates | guests | total | [book]  |",
            "+-------------------+----------------------------+",
            "| room rows: photo  | name, bed, view, rate,     |",
            "| (real)            | total-included, [select]   |",
            "+-------------------+----------------------------+",
            "| place facts + house rules (beside booking)    |",
            "+------------------------------------------------+",
        ],
        "motion": "Date selection updates availability instantly; room rows expand in place for detail. No hero video autoplay. Reduced motion makes all of it instant.",
        "components": [
            ("date-picker", "Range with availability baked in", "--component date-picker"),
            ("select", "Occupancy and rate plan", "--component select"),
            ("accordion", "Policies, breakfast, parking", "--component accordion"),
            ("dialog", "Booking review with the true total", "--component dialog"),
            ("toast", "Hold confirmation with expiry", "--component notification"),
        ],
        "states": [
            ("available", "Rate shows total incl. taxes; cancellation terms in the same row."),
            ("sold-out", "Dates disable with an alternative suggestion."),
            ("rate-plan", "Each plan lists what is included, not just the price."),
            ("hold-expiring", "Room hold shows a countdown and extend action."),
            ("booking-error", "Inline on payment; dates and room stay selected."),
            ("closed-for-season", "Honest closure with the reopening date and waitlist."),
        ],
        "content": [
            "Rates always state what is included: breakfast, taxes, resort fee.",
            "Cancellation windows are plain: 'Free until 48 hours before arrival'.",
            "Room names match the photos; no 'deluxe' without a view description.",
            "House rules that matter (quiet hours, pets) appear before booking.",
            "Neighborhood copy names real distances and transport, not adjectives.",
            "Confirmation restates dates, room, total, and the change policy.",
        ],
        "a11y": [
            "Date picker is keyboard-operable with clear selected/range states.",
            "Unavailable dates expose disabled state to AT, not color alone.",
            "The booking bar does not obscure focused inputs at 200% zoom.",
            "Room photos have alt text describing the actual room.",
            "Price changes announce politely when dates change.",
            "The hold countdown has a non-visual equivalent (text).",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component date-picker --limit 5",
            "python3 scripts/query_catalog.py --component select --stack react --limit 5",
            "python3 scripts/query_catalog.py --query \"booking\" --limit 5",
        ],
        "workflow": [
            "Ground: name the guest, the OTA habit, and the trust that replaces it.",
            "Plan: real rooms, total-price honesty, availability as one control.",
            "Challenge: swap test against three chain-hotel templates.",
            "Build: room list plus booking bar end to end including sold-out and hold states.",
            "Critique: phone booking walk, grayscale availability test, keyboard date range.",
            "Iterate: remove every fee surprise and modal between dates and book.",
        ],
        "critique": [
            "Is the total shown before checkout, taxes included?",
            "Do photos match the actual bookable rooms?",
            "Is availability legible without color alone?",
            "Can a phone guest book in one thumb path?",
            "Do room rows align rates for comparison?",
            "Are cancellation terms in the same row as the rate?",
            "Does the hold countdown work without vision?",
            "Would a competitor's logo swap fail this site?",
        ],
        "failures": [
            "Resort fees revealed only at checkout.",
            "Wide-angle room photos that lie about the space.",
            "Three modals between dates and confirmation.",
            "Grayed-out dates with no text state.",
            "A hero video that delays the booking bar.",
        ],
        "copy": [
            ("From $189/night", "$189 total - taxes included, breakfast for two, free cancellation until Dec 16"),
            ("Book now", "Hold this room for 20 minutes - no charge yet"),
            ("Sold out", "These dates are full. Nearest opening: Dec 22-24. Join the waitlist?"),
            ("Confirm", "Confirmed: Courtyard King, Dec 20-23, $567 total. Change free until Dec 18."),
        ],
        "handoff": [
            "Ship the room list and booking bar with all availability states.",
            "Record the total-price rule in the pricing component.",
            "Hand over the date picker with its keyboard and AT behavior.",
            "Keep policy copy templates in the repo for review.",
        ],
    },
    {
        "slug": "government-services",
        "title": "Government Services",
        "mode": "Operate",
        "subject": "a civic services portal for permits and renewals",
        "job": "let a resident complete a bureaucratic task without a help desk call",
        "audience": "residents of every ability, often on old devices and slow connections",
        "success": "a resident submits a correct application and knows its status without phoning anyone",
        "signatures": [
            ("plain-language first", "Every service page states who is eligible and what happens next in plain words.", "Read the first paragraph aloud; a non-citizen should follow it."),
            ("status you can trust", "Application status shows the stage, the expected wait, and who to contact.", "Check any application; stage and wait are visible together."),
            ("save and resume", "Long forms save progress and return the resident exactly where they stopped.", "Close mid-form; reopening restores every field."),
            ("documents as design", "Required documents are listed with formats, sizes, and samples before the form starts.", "Start a service; the document checklist precedes the first field."),
        ],
        "palette": "Official neutral palette; one accent for primary actions; status colors paired with text always. No decorative color anywhere. Both themes checked for every text pair.",
        "type": "Highly legible UI face; body at 16-18px; measure 60-70ch. Legal terms are glossed inline. Dates and reference numbers use tabular figures.",
        "layout": "Single column, task-ordered: eligibility, documents, form, review, confirmation. Desktop adds a quiet step indicator. Nothing is behind hover; every action has a text label.",
        "wireframe": [
            "+------------------------------------------------+",
            "| service name        language | help | search   |",
            "+------------------------------------------------+",
            "| step indicator: eligible > docs > form > done  |",
            "+------------------------------------------------+",
            "| current step content (single column, 60-70ch)  |",
            "| [ back ]                      [ continue ]     |",
            "+------------------------------------------------+",
        ],
        "motion": "Step transitions are instant; the only motion is a 100ms progress fill. No decorative animation at all. Reduced motion changes nothing visible - the design assumes it is off.",
        "components": [
            ("form", "Multi-step applications with save/resume", "--component form"),
            ("accordion", "Eligibility and requirement disclosure", "--component accordion"),
            ("tabs", "Related services grouped by task", "--component tabs"),
            ("dialog", "Withdraw and delete confirmations", "--component dialog"),
            ("data-table", "Application history with status", "--component data-table"),
        ],
        "states": [
            ("draft", "Saved with timestamp; resume button on the service home."),
            ("submitted", "Reference number immediately, with what happens next."),
            ("in-review", "Stage plus expected wait from published SLAs."),
            ("action-needed", "What is missing, how to supply it, and the deadline."),
            ("approved", "The document itself, downloadable, plus validity dates."),
            ("rejected", "The reason in plain words and the appeal path."),
        ],
        "content": [
            "Eligibility is a checklist, not a paragraph of qualifiers.",
            "Fees are stated before the form with the payment methods accepted.",
            "Every acronym is expanded on first use on the page.",
            "Wait times come from published data with a 'last updated' stamp.",
            "Rejection reasons cite the specific rule, linked.",
            "Confirmation pages state the reference number in text, selectable.",
        ],
        "a11y": [
            "Forms use persistent labels, autocomplete, and field-level errors.",
            "Error summary precedes the form and receives focus on failed submit.",
            "The step indicator exposes current step to AT with aria-current.",
            "Language of the page is declared; translated pages declare theirs.",
            "Works at 200% zoom and 320px with no horizontal scroll.",
            "Every action is reachable and operable by keyboard alone.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component form --stack react --limit 5",
            "python3 scripts/query_catalog.py --component accordion --stack vanilla --limit 5",
            "python3 scripts/query_catalog.py --component data-table --limit 5",
        ],
        "workflow": [
            "Ground: name the resident, the task, and the failure that sends them to the phone.",
            "Plan: plain-language first, save/resume, documents before forms.",
            "Challenge: anti-slop sweep - remove anything decorative from the flow.",
            "Build: one complete service including action-needed and rejected states.",
            "Critique: keyboard-only submission, 320px walk, screen-reader status check.",
            "Iterate: cut every field that validation can derive or that another agency holds.",
        ],
        "critique": [
            "Is eligibility a plain checklist?",
            "Do documents precede the first form field?",
            "Does save/resume restore every field exactly?",
            "Do status stages show expected wait from published SLAs?",
            "Are rejection reasons specific and linked to rules?",
            "Does the error summary receive focus on failed submit?",
            "Does everything work at 200% zoom and 320px?",
            "Would a competitor's logo swap fail - and should it?",
        ],
        "failures": [
            "Jargon-first service pages with eligibility buried.",
            "Forms that lose data on session timeout.",
            "Status shown as an opaque 'In progress'.",
            "Document requirements discovered after the form.",
            "Decorative civic imagery pushing the task down the page.",
        ],
        "copy": [
            ("In progress", "In review since Dec 12 - published wait is 10 business days. Reference PERM-2026-04412."),
            ("Error", "We could not submit: proof of address is missing (page 2). Your answers are saved."),
            ("Rejected", "Not approved: the lot survey is older than 6 months (rule 14(b)). Appeal within 30 days."),
            ("Approved", "Approved - permit PERM-2026-04412 is valid until Jun 30, 2027. Download the PDF."),
        ],
        "handoff": [
            "Ship one full service as the reference flow with all states.",
            "Record the plain-language review step in the content model.",
            "Hand over the status pattern with its published-SLA source.",
            "Keep error and rejection templates reviewable in the repo.",
        ],
    },
    {
        "slug": "media-streaming",
        "title": "Media Streaming",
        "mode": "Experience",
        "subject": "a video streaming product's browse and detail experience",
        "job": "get a viewer watching the right thing within one minute",
        "audience": "evening viewers deciding, often on a TV or phone",
        "success": "a viewer starts an appropriate title, or finds the saved one, without browsing loops",
        "signatures": [
            ("art that tells the story", "Hero art is the title's real key art at generous scale; copy states the hook.", "Squint at the hero; the title and its genre must be readable instantly."),
            ("rows with reasons", "Every row is named by a reason to watch it, not 'Recommended'.", "Read the row titles alone; each is a distinct reason."),
            ("continue is king", "Continue Watching is the first row for returning viewers, with progress.", "Open the app; resume is one click from anywhere."),
            ("quiet chrome", "Navigation disappears when playback starts and returns on intent.", "During playback, only the controls that matter are present."),
        ],
        "palette": "Near-black base so artwork carries color; one accent for play and progress; rating/maturity marks use text plus icon. All overlays on art are scrimmed to keep >= 4.5:1.",
        "type": "One UI face; title treatments may use the show's own logo as an image with a text fallback. Progress and durations use tabular figures. Body stays 16px minimum on TV and mobile.",
        "layout": "Browse: hero plus horizontally scrollable named rows. Detail: hero, metadata strip, episodes or related. Player: full-bleed with controls that fade but never trap focus. 10-foot UI scales targets for remote navigation.",
        "wireframe": [
            "+------------------------------------------------+",
            "| hero: key art, title, hook, [ play ]           |",
            "+------------------------------------------------+",
            "| > continue watching (progress bars)            |",
            "| > because you watched X                        |",
            "| > new this week                                |",
            "+------------------------------------------------+",
            "| detail: metadata, episodes, related            |",
            "+------------------------------------------------+",
        ],
        "motion": "Hero art may crossfade once; rows never auto-scroll; progress bars update smoothly. Playback transitions are instant under reduced motion. Nothing animates that delays a play action.",
        "components": [
            ("carousel", "Named content rows with keyboard paging", "--component carousel"),
            ("dialog", "Profile gate, maturity confirm", "--component dialog"),
            ("tabs", "Episodes / extras / details", "--component tabs"),
            ("accordion", "Episode synopsis disclosure", "--component accordion"),
            ("command-palette", "Search across titles and people", "--component command-palette"),
        ],
        "states": [
            ("loading", "Hero and first row geometry reserved; no layout jump."),
            ("no-results", "Suggest a genre browse and the full catalog path."),
            ("unavailable", "Title states region or rights limit with an alternative row."),
            ("playback-error", "Inline retry with the failed timestamp preserved."),
            ("downloaded", "Offline badge with storage size and expiry."),
            ("expired-profile", "Kids profile gate with a plain explanation."),
        ],
        "content": [
            "Row titles are reasons: 'Because you watched ...', not 'More like this' alone.",
            "Maturity ratings show the standard mark plus a plain-language summary.",
            "Episode cards state season, episode number, and duration.",
            "Descriptions are one hook paragraph, expandable for the full synopsis.",
            "Availability notes (leaving Dec 31) appear before the play button.",
            "Search results name why they matched (title, person, genre).",
        ],
        "a11y": [
            "Rows are labeled regions; items are links with full titles in the name.",
            "The player's controls are operable by keyboard and remote; focus is visible on dark art.",
            "Progress has a text equivalent (time remaining) for AT.",
            "Autoplay is off by default; previews respect reduced motion.",
            "Captions and audio-description controls are first-class in the player.",
            "TV targets are at least 44px with a clear focused state.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component carousel --limit 5",
            "python3 scripts/query_catalog.py --query \"video player\" --limit 5",
            "python3 scripts/query_catalog.py --component dialog --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the viewer, the moment (evening, tired), and the decision friction.",
            "Plan: real key art, reason-named rows, continue-first for returners.",
            "Challenge: similar-prompt test against three streaming homepages.",
            "Build: browse plus one detail page including playback-error and unavailable states.",
            "Critique: remote/keyboard walk, scrim contrast on art, 320px row paging.",
            "Iterate: cut whatever delays the play action by one click.",
        ],
        "critique": [
            "Is Continue Watching the first row for returners?",
            "Does every row title state a reason?",
            "Is text over art scrimmed to >= 4.5:1?",
            "Are player controls keyboard and remote operable?",
            "Does reduced motion remove previews and autoplay?",
            "Do availability notes precede the play button?",
            "Do rows page horizontally without trapping focus?",
            "Would a competitor's logo swap fail this layout?",
        ],
        "failures": [
            "Infinite undifferentiated recommendation rows.",
            "White text on untreated key art.",
            "Auto-advancing hero carousels over the play button.",
            "Focus that vanishes on dark surfaces.",
            "Ratings as color-only dots.",
        ],
        "copy": [
            ("Recommended for you", "Because you watched 'Harbor Lights' - slow-burn mysteries"),
            ("Play", "Play S2 E1 - 48 min, subtitles available"),
            ("Unavailable", "Not available in your region. Similar titles are in this row."),
            ("Leaving", "Leaving Dec 31 - add to My List to get a reminder"),
        ],
        "handoff": [
            "Ship browse and detail with all availability states wired.",
            "Record the row-naming taxonomy in the content model.",
            "Hand over the player control pattern with its focus spec on dark art.",
            "Keep scrim contrast pairs in assets/contrast-pairs.json.",
        ],
    },
    {
        "slug": "community-social",
        "title": "Community / Social",
        "mode": "Experience",
        "subject": "a niche community network around a shared craft",
        "job": "help members give and receive useful feedback",
        "audience": "craft practitioners who value signal over noise",
        "success": "a member posts work, gets specific feedback, and returns to respond within a day",
        "signatures": [
            ("critique-first composer", "Posting asks for the feedback wanted, shaping replies before they arrive.", "Open the composer; the question field comes before the upload."),
            ("signal-ranked feed", "Ranking favors substantive replies and the author's own threads over raw engagement.", "Inspect a feed; the top item is useful, not merely popular."),
            ("context beside every post", "Work-in-progress status, tools, and constraints sit with the post, not in a bio.", "Read any post; the making context is in frame."),
            ("calm moderation", "Moderation states explain the rule and the path back, without public shaming.", "Trigger a removal; the notice names the rule and the appeal."),
        ],
        "palette": "Neutral base so member work carries color; one accent for the primary post action and unread; moderation states use text plus icon. Dark mode re-derives all pairs.",
        "type": "Legible UI face; member work keeps its own typography inside posts. Handles and timestamps use tabular figures. Long-form posts keep a 60-70ch measure.",
        "layout": "Feed is a single stable column; detail views open beside it on desktop, full-screen on mobile. The composer docks at the bottom on mobile without covering focused inputs.",
        "wireframe": [
            "+------------+-------------------------------+",
            "| nav /      | feed: post, context, replies   |",
            "| filters    | composer (docked on mobile)   |",
            "|            |                               |",
            "+------------+-------------------------------+",
            "| detail pane (desktop): thread + critique  |",
            "+-------------------------------------------+",
        ],
        "motion": "New replies insert without shifting the reading position; the unread marker moves once. No like-count animations. Reduced motion makes inserts instant.",
        "components": [
            ("rich-text-editor", "Composer with critique prompt fields", "--component rich-text-editor"),
            ("dialog", "Report and moderation confirmations", "--component dialog"),
            ("tabs", "Latest / Following / Critique queue", "--component tabs"),
            ("toast", "Post submitted with a link to the thread", "--component notification"),
            ("accordion", "Rule disclosure inside moderation notices", "--component accordion"),
        ],
        "states": [
            ("empty-feed", "Suggest three members to follow and one prompt to post."),
            ("no-replies", "Author sees 'no critiques yet' plus share and save prompts."),
            ("under-review", "Post shows review state to the author only."),
            ("removed", "Rule cited with appeal path; thread structure preserved."),
            ("rate-limited", "Explain the limit and the exact time it lifts."),
            ("offline", "Draft saved locally with sync state visible."),
        ],
        "content": [
            "The composer asks: what feedback do you want on this piece?",
            "Replies are structured: what works, what to try, one question.",
            "Engagement counts are secondary to critique depth in ranking.",
            "Every moderation notice cites the specific rule with a link.",
            "Handles are stable; display names change with history preserved.",
            "Notifications state the reason: 'replied to your critique', not just a badge.",
        ],
        "a11y": [
            "The feed is a labeled region; each post is an article with a heading.",
            "Unread state is exposed with text, not color alone.",
            "The composer announces reply counts politely.",
            "Report and moderation dialogs trap and restore focus.",
            "Focus remains visible on member-uploaded imagery (scrim or ring).",
            "The full post-and-reply flow works by keyboard alone.",
        ],
        "queries": [
            "python3 scripts/query_catalog.py --component rich-text-editor --limit 5",
            "python3 scripts/query_catalog.py --query \"feed\" --stack react --limit 5",
            "python3 scripts/query_catalog.py --component dialog --stack react --limit 5",
        ],
        "workflow": [
            "Ground: name the craft, the feedback that helps, and the noise that ruins it.",
            "Plan: critique-first composer, signal ranking, context beside posts.",
            "Challenge: default-dependency test on engagement metrics as ranking.",
            "Build: feed plus thread end to end including removed and rate-limited states.",
            "Critique: post-and-critique round trip by keyboard, 320px composer check.",
            "Iterate: remove whatever rewards volume over substance.",
        ],
        "critique": [
            "Does the composer ask what feedback is wanted first?",
            "Does ranking favor substance over raw engagement?",
            "Is making context visible with every post?",
            "Do moderation notices cite the rule and an appeal path?",
            "Is unread state exposed as text, not color alone?",
            "Does focus stay visible on member imagery?",
            "Does the full flow work by keyboard alone?",
            "Would a competitor's logo swap fail this product?",
        ],
        "failures": [
            "Engagement-bait ranking with vanity counts in bold.",
            "A composer that starts with the image, not the question.",
            "Removals that vanish threads without explanation.",
            "Unread dots that fail grayscale.",
            "A docked composer covering focused inputs at 200% zoom.",
        ],
        "copy": [
            ("No comments yet", "No critiques yet. Share the thread, or save it and come back after the studio session."),
            ("Removed", "Removed: off-topic promotion (rule 3). Your draft is saved. Appeal within 14 days."),
            ("Notify", "Aria replied to your critique on 'Night glaze test' - open the thread"),
            ("Rate limit", "You have posted 5 times in an hour. New posts open at 14:20."),
        ],
        "handoff": [
            "Ship feed and thread with all moderation states wired.",
            "Record the critique structure in the content model.",
            "Hand over the ranking signals with their moderation rules.",
            "Keep notice templates reviewable in the repo.",
        ],
    },
]

# ---------------------------------------------------------------------------
# Stack knowledge: 8 stack guides
# ---------------------------------------------------------------------------

STACKS: list[dict] = [
    {
        "slug": "react",
        "title": "React",
        "job": "composable stateful UI without leaking accessibility into effects",
        "fit": "apps with rich interaction, teams already on React, projects that need a component ecosystem",
        "principles": [
            "Let semantic HTML render the interaction; add ARIA only where the platform has no equivalent.",
            "Keep design tokens in CSS custom properties; React owns state, CSS owns presentation.",
            "One source of truth per UI fact; derive the rest instead of syncing two states.",
            "Server data belongs in a data layer, not in component state.",
            "Effects are for integrating with external systems, not for computing render output.",
        ],
        "tokens": [
            ("Theming", "CSS custom properties on :root and [data-theme]; components read roles, never hex values."),
            ("Spacing", "A named scale (--space-1..--space-9) mapped from a rhythm; no one-off margins in JSX."),
            ("Motion", "Tokens for duration and easing; one orchestrated moment per view."),
            ("Breakpoints", "Content-driven media/container queries in CSS; JS breakpoints only when behavior truly changes."),
        ],
        "forms": [
            "Controlled inputs keep value in state; validation runs on blur and submit, with errors linked by aria-describedby.",
            "Native <form> submit works without JS first; enhance after.",
            "File and date inputs start native; custom UI only when the native one fails the brief.",
        ],
        "a11y": [
            "Focus management on route and dialog changes lives in one hook, tested by keyboard.",
            "Live regions are declarative components, not scattered aria-live attributes.",
            "Headings and landmarks come from the layout components, so every page inherits them.",
        ],
        "motion": [
            "Prefer CSS transitions on transform/opacity; use the Web Animations API only for orchestration.",
            "Gate every animation behind prefers-reduced-motion in the token layer, not per component.",
            "View transitions: enable with a feature check and a reduced-motion fallback.",
        ],
        "testing": [
            "Test behavior with user-centric queries (getByRole), not test ids on everything.",
            "Every dialog, menu, and form gets a keyboard-path test in CI.",
            "Visual checks: 320px and 1280px screenshots for each primary view.",
        ],
        "gotchas": [
            "Hydration mismatch from Date.now() or locale differences - compute consistently on both passes.",
            "useEffect chains that mirror derived state - replace with useMemo or direct derivation.",
            "Index keys on reordering lists - use stable ids.",
            "Context spread causing full-tree re-renders - split contexts by change frequency.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack react --component dialog --limit 5",
    },
    {
        "slug": "nextjs",
        "title": "Next.js",
        "job": "server-first rendering with progressive enhancement for every interaction",
        "fit": "content-rich and commerce surfaces that need fast first paint, SEO, and forms that work without JS",
        "principles": [
            "Default to server components; ship client components only where interaction requires them.",
            "Forms use server actions or progressive enhancement first; JS enhancements second.",
            "Fonts, images, and CLS are part of the quality floor, not a later pass.",
            "Caching and revalidation decisions are recorded in the design plan with the data freshness they imply.",
        ],
        "tokens": [
            ("Theming", "Root layout sets tokens; themes switch via a cookie the server can read to avoid a flash."),
            ("Spacing", "Same scale as React; server-rendered markup carries the same class names."),
            ("Motion", "Client components import shared motion tokens; no motion in the server payload."),
            ("Breakpoints", "Container queries for components; viewport queries only for page shell changes."),
        ],
        "forms": [
            "Progressive enhancement: the form submits and errors render before hydration.",
            "Optimistic UI for low-risk mutations; never for destructive or financial actions.",
            "Preserve input on server validation failure - never redirect to a clean form.",
        ],
        "a11y": [
            "The root layout owns skip links, landmarks, and font loading policy.",
            "Route changes announce via a polite live region; focus moves to the new main heading.",
            "Image component requires alt; decorative images pass empty alt explicitly.",
        ],
        "motion": [
            "Animate only in client components; keep the server HTML static and complete.",
            "Loading.tsx skeletons match final geometry to avoid shift.",
            "prefers-reduced-motion is checked in the shared motion token file.",
        ],
        "testing": [
            "Test the no-JS path of every form in CI.",
            "Lighthouse budgets: LCP under 2.5s on mid-tier mobile for key routes.",
            "Keyboard walkthrough of the route-change focus behavior.",
        ],
        "gotchas": [
            "use client islands that swallow the whole tree - push interactivity to leaves.",
            "Hydration errors from browser-only APIs - guard with dynamic imports.",
            "Image optimization ignored for remote hosts - configure patterns deliberately.",
            "Cookie-based theme flashing - set the theme class in the server layout.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack next --component form --limit 5",
    },
    {
        "slug": "vue",
        "title": "Vue",
        "job": "approachable reactivity with templates that keep accessibility obvious",
        "fit": "teams that want clear single-file components and gentle ergonomics",
        "principles": [
            "Templates stay declarative; computed values express derived state.",
            "Design tokens remain CSS custom properties; v-bind style props only for dynamic tokens.",
            "Composables own integration (focus traps, media queries) and are tested like units.",
            "Transitions are declared in the template and respect the reduced-motion token.",
        ],
        "tokens": [
            ("Theming", "Tokens on :root; theme switching toggles an attribute the CSS targets."),
            ("Spacing", "Scale in :root; components consume var(--space-*)."),
            ("Motion", "Shared easing tokens; transition names centralized per feature."),
            ("Breakpoints", "Container queries for cards and panels; media queries for the shell."),
        ],
        "forms": [
            "v-model on native inputs; validation with clear error slots tied to aria-describedby.",
            "Keep the native form element; custom controls wrap, never replace, semantics.",
        ],
        "a11y": [
            "Focus trap composable used by every dialog, tested with Tab and Shift+Tab.",
            "Route announcements through a single plugin.",
            "v-show vs v-if: keep hidden content out of the a11y tree (v-if or hidden).",
        ],
        "motion": [
            "<Transition> for state changes only; no enter animations on page load.",
            "Reduced motion disables transforms in the shared token file.",
        ],
        "testing": [
            "Component tests assert roles and names, not class names.",
            "Keyboard tests for menu, dialog, and tabs components in CI.",
        ],
        "gotchas": [
            "Reactivity lost on object property addition - use reactive patterns or refs.",
            "Mutating props through events - keep one-way data flow.",
            "Large global stores re-rendering unrelated views - split by domain.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack vue --limit 5",
    },
    {
        "slug": "svelte",
        "title": "Svelte",
        "job": "compiled simplicity where the framework cost approaches zero",
        "fit": "lightweight apps and sites that want rich interaction with minimal runtime",
        "principles": [
            "Let the compiler handle reactivity; keep derived values as reactive statements.",
            "Actions encapsulate focus, outside-click, and media-query integration.",
            "Styles stay scoped; tokens stay global on :root.",
            "Transitions and animations are declared with reduced-motion branches built in.",
        ],
        "tokens": [
            ("Theming", "Global token file imported in the layout; scoped styles consume the vars."),
            ("Spacing", "Scale tokens only; no component-local magic numbers."),
            ("Motion", "transition: and animate: gated by the motion media query."),
            ("Breakpoints", "Container queries in styles; stores only for behavior changes."),
        ],
        "forms": [
            "bind:value on native inputs with clear error slots.",
            "Submit handlers keep the native form semantics and novalidate only when custom messages render.",
        ],
        "a11y": [
            "Focus management via actions reused across dialogs and menus.",
            "Announce route and status changes through a single store.",
            "Scoped styles never remove outlines without :focus-visible replacements.",
        ],
        "motion": [
            "Use transitions for one orchestrated moment; disable via the shared media query.",
            "Prefer transform/opacity; avoid animating layout properties.",
        ],
        "testing": [
            "Testing Library-style queries against roles.",
            "Keyboard-path tests for each interactive primitive.",
        ],
        "gotchas": [
            "Reactivity statements depending on values they also assign - split them.",
            "Hydration mismatches from browser-only reads in onMount.",
            "Store subscriptions leaking - tidy up in component teardown.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack svelte --limit 5",
    },
    {
        "slug": "vanilla",
        "title": "Vanilla HTML/CSS/JS",
        "job": "the smallest correct implementation with zero dependency risk",
        "fit": "static sites, prototypes, embedded widgets, and any project where a framework is not justified",
        "principles": [
            "Start from semantic HTML; JavaScript enhances, it does not define.",
            "Custom properties are the design system; a tokens.css file is the source of truth.",
            "Progressive enhancement keeps the primary task working without JS.",
            "One small module per behavior; no framework-shaped abstractions in vanilla code.",
        ],
        "tokens": [
            ("Theming", "tokens.css with light/dark under prefers-color-scheme and a [data-theme] override."),
            ("Spacing", "Numeric scale in :root; utility classes only where they pay rent."),
            ("Motion", "Custom properties for duration/easing; one @media (prefers-reduced-motion) block rules them all."),
            ("Breakpoints", "@container for components, @media for the page shell, both content-driven."),
        ],
        "forms": [
            "Native validation with custom messages via setCustomValidity, or custom messages after submit.",
            "The form works without JS; enhancements add inline validation.",
        ],
        "a11y": [
            "Focus styles defined once in tokens.css for the whole site.",
            "Dialogs use <dialog> with its native focus behavior where possible.",
            "Skip link, landmarks, and heading order come from the HTML itself.",
        ],
        "motion": [
            "CSS transitions by default; Web Animations API for one orchestrated sequence if needed.",
            "The reduced-motion block sets duration to 0.01ms and disables scroll timelines.",
        ],
        "testing": [
            "No build step: test in the browser with keyboard only first.",
            "HTML validation and a contrast check in CI.",
        ],
        "gotchas": [
            "Inline styles recreating a token system with worse governance.",
            "DOMContentLoaded handlers that run before the parser is done.",
            "Vendor-prefixed properties left in without the unprefixed version.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack vanilla --limit 5",
    },
    {
        "slug": "tailwind",
        "title": "Tailwind CSS",
        "job": "utility velocity without letting arbitrary values bypass the design system",
        "fit": "teams already fluent in utility composition that want tokens mapped to classes",
        "principles": [
            "Configure the theme from the same token names the design system documents; no stray hex in classes.",
            "Arbitrary values are a smell past one occurrence - promote repeats to theme entries.",
            "Component classes (@apply or extracted) group repeated patterns; markup stays readable.",
            "Dark mode and states follow the same token contract as the rest of the system.",
        ],
        "tokens": [
            ("Theming", "tailwind.config theme extends from design tokens; semantic colors map to CSS variables."),
            ("Spacing", "Default spacing scale; custom steps only with a documented reason."),
            ("Motion", "transition-timing and duration from theme tokens; reduced-motion via a variant."),
            ("Breakpoints", "Add breakpoints only at observed content failures; keep the list short."),
        ],
        "forms": [
            "Style native inputs; preserve labels and error slots with utility classes, not custom widgets by default.",
            "Focus rings come from the shared focus token (ring-offset color from theme).",
        ],
        "a11y": [
            "sr-only utilities for accessible names; focus-visible variants everywhere.",
            "Contrast: audit text/bg pairs from the theme, not from memory.",
        ],
        "motion": [
            "transition-* on transform/opacity only; one orchestrated moment per view.",
            "prefers-reduced-motion variant disables transforms globally.",
        ],
        "testing": [
            "Class-name snapshots catch theme drift; role-based tests catch behavior.",
            "Contrast audit script over the generated theme colors.",
        ],
        "gotchas": [
            "Arbitrary values (w-[13px]) recreating the untokenized system.",
            "@apply chains that hide the cascade and specificity.",
            "Dark: variants diverging from the CSS-variable theme contract.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack tailwind --limit 5",
    },
    {
        "slug": "web-components",
        "title": "Web Components",
        "job": "framework-agnostic widgets with encapsulated styles and honest semantics",
        "fit": "design systems serving multiple frameworks, or embeddable widgets on third-party pages",
        "principles": [
            "Custom elements extend HTML; Shadow DOM encapsulates styles, never accessibility.",
            "Attributes are the public API - document them like any interface.",
            "Slots keep content in the light DOM so the page's typography applies.",
            "Forms, labels, and validation integrate with the platform, not around it.",
        ],
        "tokens": [
            ("Theming", "CSS custom properties pierce Shadow DOM by design - define them on the host page."),
            ("Spacing", "Inherit the page scale through custom properties; do not hard-code inside shadows."),
            ("Motion", "Shared duration/easing properties consumed inside the shadow root."),
            ("Breakpoints", "Container queries inside the component; the host page owns the shell."),
        ],
        "forms": [
            "Use ElementInternals (formAssociated) so custom inputs participate in native forms.",
            "Labels connect via the label element and internals labels - test with the platform validator.",
        ],
        "a11y": [
            "ARIA attributes pass through slots; the component adds only what it owns.",
            "Focus is visible inside shadow roots via :focus-visible in the component stylesheet.",
            "Test each component with a screen reader in at least one browser.",
        ],
        "motion": [
            "Component-level transitions only; respect the page's reduced-motion preference via media query inside the shadow.",
        ],
        "testing": [
            "Test in at least two host frameworks plus plain HTML.",
            "Platform-based tests: form participation, focus, and keyboard.",
        ],
        "gotchas": [
            "Styles that cannot be themed because custom properties were not designed in.",
            "Shadow DOM used to hide inaccessible markup instead of encapsulating styles.",
            "Custom events without composed:true failing to cross boundaries.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack web-components --limit 5",
    },
    {
        "slug": "astro",
        "title": "Astro",
        "job": "content-first pages that ship zero JS until interaction earns it",
        "fit": "marketing sites, docs, and content products with islands of interactivity",
        "principles": [
            "Static by default; islands hydrate on interaction (client:visible, client:idle).",
            "Content collections type and validate frontmatter - design content, not just code.",
            "Design tokens ship in the global stylesheet; islands consume them.",
            "Every island degrades: the static HTML must still communicate and link.",
        ],
        "tokens": [
            ("Theming", "One global tokens stylesheet imported in the layout; no island-local token copies."),
            ("Spacing", "Page rhythm defined once; islands align to it via inherited custom properties."),
            ("Motion", "Global reduced-motion block; islands never ship their own duration values."),
            ("Breakpoints", "Page shell media queries; islands use container queries."),
        ],
        "forms": [
            "HTML forms post to server endpoints; islands enhance with inline validation.",
            "Keep the no-JS submission path tested in CI.",
        ],
        "a11y": [
            "Layout components own landmarks and skip links for every page.",
            "Islands hydrate without moving focus unexpectedly on load.",
            "Images use the Astro image pipeline with required alt.",
        ],
        "motion": [
            "Almost all motion is CSS in the global sheet; islands add only what static cannot.",
        ],
        "testing": [
            "Build-size budget: JS per island recorded and enforced.",
            "Lighthouse and keyboard checks on one page per template type.",
        ],
        "gotchas": [
            "client:load on everything - measure and justify each hydration directive.",
            "Islands duplicating styles that belong to the global sheet.",
            "Frontmatter drift breaking content collections silently.",
        ],
        "catalog": "python3 scripts/query_catalog.py --stack astro --limit 5",
    },
]

# ---------------------------------------------------------------------------
# Component knowledge: 12 component deep dives
# ---------------------------------------------------------------------------

COMPONENTS: list[dict] = [
    {
        "slug": "dialog",
        "title": "Dialog",
        "job": "focus attention on one decision without losing the user's place",
        "anatomy": "overlay, container, title (labelledby), description (describedby), close control, content slot, actions",
        "states": [
            ("closed", "Not in the a11y tree; the trigger keeps focus history."),
            ("opening", "Focus moves to the first meaningful control or the dialog itself."),
            ("open", "Focus trapped; background inert; Escape closes; scroll locked on the body."),
            ("submitting", "Actions show progress; double submit prevented; focus stays on the action."),
            ("error", "Error renders inside the dialog with focus moved to the summary."),
            ("closing", "Focus returns to the exact trigger element."),
        ],
        "keyboard": ["Tab / Shift+Tab cycle within the dialog", "Escape closes (unless a destructive submit is in flight)", "Enter submits when a single-line input owns focus", "Focus never escapes to the background"],
        "aria": "role=dialog with aria-modal=true, aria-labelledby on the title, aria-describedby on the description; the background gets inert so AT cannot wander into it.",
        "content": [
            "Title names the decision: 'Cancel the payout?', not 'Confirm'.",
            "Description states the consequence and reversibility in one sentence.",
            "Actions: safe action first or left, destructive last with explicit wording.",
            "Never stack two dialogs; route to a page instead.",
        ],
        "responsive": "Full-height sheet on small screens with the actions pinned above the safe area; content scrolls inside the dialog, not the page.",
        "testing": [
            "Keyboard: open, cycle focus, Escape, focus restored to trigger.",
            "Screen reader: title and description announced on open.",
            "320px screenshot with the longest realistic content.",
            "Reduced motion: no scale/fade, instant appearance.",
        ],
        "failures": [
            "Focus lost to the body after close.",
            "Background scrollable behind the overlay.",
            "Title as an unlabelled close X only.",
            "Nested dialogs and stacked overlays.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component dialog --limit 5",
    },
    {
        "slug": "form",
        "title": "Form",
        "job": "collect correct input with errors that explain recovery",
        "anatomy": "fieldset groups, labels, controls, help text, error text, error summary, actions",
        "states": [
            ("pristine", "No validation messages; submit enabled."),
            ("dirty", "Inline validation may run on blur for expensive checks."),
            ("invalid", "Field error plus summary on submit; focus moves to the summary."),
            ("valid", "Quiet success - a check icon, not a celebration."),
            ("submitting", "Button shows progress; values stay visible and editable."),
            ("server-error", "Summary explains what survived and what to retry."),
        ],
        "keyboard": ["Tab order follows visual order", "Error summary links jump focus to fields", "Enter submits single-line forms", "No keyboard trap in autocomplete suggestions"],
        "aria": "Labels are real <label> elements; errors use aria-invalid and aria-describedby; the summary is a focusable region with role=alert only after submit.",
        "content": [
            "Labels are persistent; placeholders are hints, never labels.",
            "Help text explains format with an example: 'MM/DD/YYYY'.",
            "Error copy names the fix: 'Enter a phone number with 10 digits'.",
            "Required fields are marked in text, not only with an asterisk.",
        ],
        "responsive": "Single column below 640px; two columns only for short, related pairs (city/postcode). Inputs never below 16px on iOS.",
        "testing": [
            "Fill via keyboard only, including autocomplete.",
            "Paste a too-long value; check the error path.",
            "200% zoom: labels, errors, and actions all visible.",
            "Screen reader: each error is announced when focus lands.",
        ],
        "failures": [
            "Placeholder-only labels.",
            "Errors that clear the user's input.",
            "Color-only invalid state.",
            "A spinner replacing the whole form on submit.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component form --limit 5",
    },
    {
        "slug": "data-table",
        "title": "Data Table",
        "job": "make the row that needs action findable and comparable",
        "anatomy": "caption, column headers, row headers, cells, sort controls, filter bar, pagination or virtualization",
        "states": [
            ("unsorted", "Natural order; sort state exposed on headers only when active."),
            ("sorted", "aria-sort on the header; direction icon plus text."),
            ("filtered", "Active filters visible with clear-all; result count announced."),
            ("empty", "Explains which filter excluded everything."),
            ("loading", "Skeleton rows match column widths; header stays put."),
            ("error", "Inline retry above the table; header and filters preserved."),
        ],
        "keyboard": ["Header sort controls are buttons in tab order", "Row actions reachable by Tab within the row", "Pagination controls labelled with page numbers", "No roving tabindex unless a grid pattern is fully implemented"],
        "aria": "<table> with <th scope>, aria-sort on sorted headers, caption naming the table; grid role only if full arrow-key navigation is implemented and tested.",
        "content": [
            "Column headers use user vocabulary, not database names.",
            "Numbers right-align with tabular figures; text left-aligns.",
            "Status cells pair icon, text, and color.",
            "Row actions are labelled, not icon-only, for high-risk operations.",
        ],
        "responsive": "Pin the identity column; collapse secondary columns into a detail row or sheet below 720px; never force horizontal page scroll.",
        "testing": [
            "Sort and filter by keyboard; announce result counts.",
            "200% zoom with the longest cell value.",
            "Screen reader reads headers with each cell.",
            "Grayscale screenshot: status still legible.",
        ],
        "failures": [
            "div-based tables with no semantics.",
            "Hidden action columns on mobile.",
            "Sort indicated by color alone.",
            "Rainbow row striping that fights the data.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component data-table --limit 5",
    },
    {
        "slug": "navigation",
        "title": "Navigation",
        "job": "answer where am I and what is next without stealing the viewport",
        "anatomy": "landmark nav, list of links, current-page marker, disclosure for overflow, skip link",
        "states": [
            ("default", "All destinations visible at the current width."),
            ("current", "aria-current=page plus a non-color marker (weight, underline, bar)."),
            ("collapsed", "Menu button with an accessible name; expanded state exposed."),
            ("overflow", "Secondary items move to a disclosure, not off-screen."),
            ("keyboard-focus", "Focus ring visible on every item, including over imagery."),
        ],
        "keyboard": ["Tab reaches the skip link first", "Menu button toggles with Enter/Space", "Escape closes an open disclosure and returns focus", "Arrow keys only in true menus (menu role)"],
        "aria": "nav landmark with an accessible name when multiple navs exist; aria-current=page on the active link; disclosure buttons carry aria-expanded.",
        "content": [
            "Labels are nouns the user would say aloud.",
            "Current page is stated in text for AT, not only visually.",
            "Footer nav repeats primary destinations for long pages.",
        ],
        "responsive": "Horizontal nav until it wraps, then a drawer; the drawer locks background scroll and returns focus to the trigger on close.",
        "testing": [
            "Keyboard: skip link, all items, disclosure open/close.",
            "Screen reader: landmark list and current page.",
            "320px: no horizontal scroll with the longest label.",
        ],
        "failures": [
            "Mega-menus with no keyboard path.",
            "Current page marked only by a subtle color shift.",
            "Sticky header covering focused content.",
            "Icon-only nav with unlabelled items.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component navigation --limit 5",
    },
    {
        "slug": "tabs",
        "title": "Tabs",
        "job": "switch between peer views without losing context or scroll position",
        "anatomy": "tablist, tabs, tabpanels, active indicator",
        "states": [
            ("active", "Selected tab: aria-selected=true, one tab stop with roving tabindex."),
            ("inactive", "Not in the tab order; reachable with arrows."),
            ("disabled", "aria-disabled with a reason in a tooltip or help text."),
            ("loading-panel", "Panel keeps its geometry; a small progress note, not a blank."),
            ("error-panel", "Inline retry inside the panel; tabs stay usable."),
        ],
        "keyboard": ["Left/Right arrows move focus between tabs", "Home/End jump to first/last", "Enter/Space activates (activation follows focus for automatic tabs)", "Tab from the tablist enters the active panel"],
        "aria": "role=tablist/tab/tabpanel with aria-controls and aria-labelledby; only the active tab is in the tab sequence (roving tabindex).",
        "content": [
            "Tab labels are short nouns; the panel heading repeats the full context.",
            "Two levels of tabs are a sign the information architecture needs work.",
        ],
        "responsive": "Scrollable tablist with edge fades; never wrap to two rows unless the count is tiny.",
        "testing": [
            "Arrow-key walkthrough with focus visible on each tab.",
            "Panel content is reachable and announced after activation.",
            "320px: tablist scrolls without page-level horizontal scroll.",
        ],
        "failures": [
            "Every tab in the tab sequence (no roving tabindex).",
            "Tabs used as an accordion substitute for sequential content.",
            "Selected state by color only.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component tabs --limit 5",
    },
    {
        "slug": "select",
        "title": "Select / Combobox",
        "job": "choose one value from a list with search when the list is long",
        "anatomy": "label, control, listbox, options, optional group headers, selected value, clear",
        "states": [
            ("closed", "Selected value visible; caret indicates disclosure."),
            ("open", "Listbox positioned without clipping; active option aria-activedescendant."),
            ("searching", "Results update politely; count announced."),
            ("empty", "No matches message with a way to clear the filter."),
            ("disabled", "Reason available; not focusable but described in context."),
            ("error", "Field error below with aria-describedby; value preserved."),
        ],
        "keyboard": ["Enter/Space or ArrowDown opens", "Arrows move the active option", "Enter selects; Escape closes and restores the previous value", "Type-ahead filters for native selects"],
        "aria": "Native <select> first; custom listbox follows the combobox pattern with aria-expanded, aria-controls, and aria-activedescendant.",
        "content": [
            "Options use full, unambiguous labels; abbreviations are expanded in the panel.",
            "Selected value is never placeholder text.",
            "Counts shown for filtered results: '12 of 480'.",
        ],
        "responsive": "Full-width on mobile with a bottom sheet pattern; option rows at least 44px for touch.",
        "testing": [
            "Keyboard-only selection including type-ahead.",
            "Screen reader announces expansion, active option, and selection.",
            "Long option labels wrap without clipping at 320px.",
        ],
        "failures": [
            "Custom div dropdowns with no keyboard support.",
            "Placeholder used as the only label.",
            "Listbox clipped by overflow containers.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component select --limit 5",
    },
    {
        "slug": "toast",
        "title": "Toast",
        "job": "confirm a completed background action without hiding the result",
        "anatomy": "message, optional action link, dismiss, timing policy",
        "states": [
            ("info", "Neutral confirmation; auto-dismiss after ~5s."),
            ("success", "Names the object that changed, with a link to it."),
            ("error", "Persists until dismissed; includes retry or explanation."),
            ("stacked", "Queue limited (e.g., 3); older toasts collapse, never cover content."),
            ("paused", "Timer pauses on hover/focus so links are clickable."),
        ],
        "keyboard": ["Dismiss is a real button in the tab order", "Action link is reachable before auto-dismiss", "Focus is never moved to the toast"],
        "aria": "role=status (polite) for success/info; role=alert only for urgent failures; the toast container is an aria-live region, not each toast individually.",
        "content": [
            "State the outcome and the object: 'Payout TX-8841 scheduled'.",
            "Never the only place a result appears - the view must also change.",
            "One action max per toast; more means a different pattern.",
        ],
        "responsive": "Bottom edge on mobile above the safe area; width fits content with a max; never covers primary actions.",
        "testing": [
            "Announced once by a screen reader without focus theft.",
            "Action clickable before auto-dismiss; timer pauses on focus.",
            "Reduced motion: appear/disappear instantly.",
        ],
        "failures": [
            "Toasts as the only success signal.",
            "Stacks covering the primary action.",
            "Auto-dismiss on error messages.",
            "Focus moved into the toast.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component notification --limit 5",
    },
    {
        "slug": "tooltip",
        "title": "Tooltip",
        "job": "explain a control's purpose without becoming its only label",
        "anatomy": "trigger, popover, optional shortcut hint",
        "states": [
            ("closed", "Trigger carries an accessible name independently."),
            ("hover", "Shows after a short delay (~300-500ms)."),
            ("focus", "Shows immediately on keyboard focus."),
            ("dismissed", "Escape hides it; it does not reappear until blur/refocus."),
        ],
        "keyboard": ["Shown on focus, hidden on blur", "Escape dismisses while focus remains", "Never contains the only interactive content"],
        "aria": "The trigger has its own accessible name (aria-label or visible text); the tooltip is aria-describedby. Never aria-label on the trigger pointing at the tooltip as its name.",
        "content": [
            "One sentence; it explains, it does not market.",
            "Icons get a name in the tooltip AND an accessible name - both, always.",
            "Do not put essential instructions here; they belong inline.",
        ],
        "responsive": "Repositions to stay on screen; on touch, shows on tap of an info affordance, not on every tap of the control.",
        "testing": [
            "Keyboard focus shows it; Escape dismisses it.",
            "Screen reader reads the trigger name, then the description.",
            "No tooltip content is required to complete the task.",
        ],
        "failures": [
            "Using title attribute as the accessible name.",
            "Tooltips that appear only on hover (no keyboard path).",
            "Multi-paragraph tooltips containing links.",
        ],
        "catalog": "python3 scripts/query_catalog.py --query tooltip --limit 5",
    },
    {
        "slug": "command-palette",
        "title": "Command Palette",
        "job": "jump anywhere or run anything from the keyboard in one step",
        "anatomy": "input, result list, group labels, selected row, empty state, hint footer",
        "states": [
            ("closed", "Not rendered; focus history preserved."),
            ("open-empty", "Shows recent or suggested commands, not a blank list."),
            ("results", "One row preselected; aria-activedescendant tracks the active row."),
            ("no-results", "Suggests a reformulation or the browse path."),
            ("executing", "Row shows progress; Enter does not double-fire."),
            ("permission-denied", "Explains the missing role and where to request it."),
        ],
        "keyboard": ["Cmd/Ctrl+K opens from anywhere", "Arrows move the active row", "Enter runs; Escape closes and restores focus", "Tab is trapped inside the palette"],
        "aria": "Combobox pattern: aria-expanded, aria-controls, aria-activedescendant on the input; results are a listbox; groups are labelled.",
        "content": [
            "Rows state action and object: 'Create invoice - Northwind'.",
            "Destructive rows are visually and textually distinct and confirm on run.",
            "Show the shortcut hint right-aligned in a stable column.",
        ],
        "responsive": "Full-width sheet on mobile with the input pinned; result rows at least 44px.",
        "testing": [
            "Open, type, arrow, Enter - full run by keyboard.",
            "Focus returns to the invoking element on close.",
            "No-results and permission states screenshot at 320px.",
        ],
        "failures": [
            "Focus not restored on close.",
            "Results announced entirely on every keystroke (no debounce, no count).",
            "Destructive commands indistinguishable from safe ones.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component command-palette --limit 5",
    },
    {
        "slug": "navigation-drawer",
        "title": "Drawer",
        "job": "hold a temporary task without stealing the page underneath",
        "anatomy": "trigger, overlay, panel, close control, focus trap, scroll lock",
        "states": [
            ("closed", "Out of the a11y tree; trigger keeps focus."),
            ("open", "Focus trapped; background inert; scroll locked."),
            ("swiping", "Optional gesture with a visible close affordance; keyboard close always present."),
            ("resizing", "Persistent drawer on wide screens removes trap and lock."),
        ],
        "keyboard": ["Escape closes", "Tab cycles inside", "Close restores focus to the trigger", "Background is inert"],
        "aria": "role=dialog aria-modal=true when modal; a complementary landmark when persistent and non-modal.",
        "content": [
            "Title names the task: 'Filters', not 'Menu'.",
            "One primary action inside, pinned at the bottom.",
            "Long lists scroll inside the panel, not the page.",
        ],
        "responsive": "Edge-anchored panel up to ~90% width on mobile; full-height sheet with safe-area padding.",
        "testing": [
            "320px touch walk with Escape and focus return.",
            "Background scroll locked; no focus escape.",
            "Reduced motion: slide becomes instant.",
        ],
        "failures": [
            "No focus trap or trap without return.",
            "Background scroll bleeding through.",
            "Drawer opened by hover on desktop.",
        ],
        "catalog": "python3 scripts/query_catalog.py --query drawer --limit 5",
    },
    {
        "slug": "date-picker",
        "title": "Date Picker",
        "job": "pick a date or range with locale, keyboard, and constraints intact",
        "anatomy": "input, calendar grid, month nav, today marker, range highlight, clear",
        "states": [
            ("closed", "Input shows the value in the user's locale format."),
            ("open-calendar", "Grid is a labelled table; today and selected are distinct."),
            ("range-picking", "Start/end highlighted; hover shows the pending end."),
            ("constrained", "Disabled dates explain why in a note, not silently."),
            ("invalid", "Field error with the accepted format; input preserved."),
            ("min-max-reached", "Nav buttons disabled at the boundary, not hidden."),
        ],
        "keyboard": ["Arrows move day focus within the grid", "PageUp/PageDown change month", "Shift+Arrows extend a range", "Escape closes and restores focus to the input"],
        "aria": "Grid pattern: role=grid with row/cell navigation, aria-selected, aria-current=date for today; the input has aria-haspopup=dialog.",
        "content": [
            "Format follows locale: DD/MM vs MM/DD stated in help text.",
            "Ranges show both dates and the night/day count.",
            "Disabled dates state the rule: 'Bookings open 90 days ahead'.",
        ],
        "responsive": "Bottom sheet on mobile; grid cells at least 44px for touch; input stays visible above the sheet.",
        "testing": [
            "Full keyboard selection including range extension.",
            "Screen reader announces today, selected, and disabled correctly.",
            "Locale format matches the help text at 320px.",
        ],
        "failures": [
            "Text-only input with no format hint.",
            "Mouse-only calendar with no keyboard grid navigation.",
            "Timezone off-by-one on the selected date.",
        ],
        "catalog": "python3 scripts/query_catalog.py --query \"date picker\" --limit 5",
    },
    {
        "slug": "accordion",
        "title": "Accordion",
        "job": "disclose detail on demand without hiding the primary task",
        "anatomy": "header button, panel, optional badge, chevron with rotation",
        "states": [
            ("collapsed", "Header states what is inside; panel out of the a11y tree."),
            ("expanded", "Panel content is regular document content."),
            ("single-open", "Optional policy: opening one closes siblings (state exposed)."),
            ("loading", "Header shows progress; panel reserves height."),
        ],
        "keyboard": ["Header is a button: Enter/Space toggles", "Tab moves between headers only (panels are not in the tab order when collapsed)", "Optional arrow keys between headers if using the accordion pattern"],
        "aria": "Button carries aria-expanded and aria-controls; the panel is labelled by the header. Native <details>/<summary> is the first choice when styling allows.",
        "content": [
            "Header labels are questions or tasks: 'How do refunds work?'.",
            "Expanded by default only for the content most readers need.",
            "Never accordion away required information (fees, eligibility).",
        ],
        "responsive": "Full-width headers; generous hit area (44px+); chevron rotates under reduced motion as an instant swap.",
        "testing": [
            "Toggle by keyboard; aria-expanded updates.",
            "Collapsed content is not reachable by Tab (or is, if intentionally in flow - be consistent).",
            "320px: longest header wraps without clipping.",
        ],
        "failures": [
            "Accordion wrapping the entire page's primary content.",
            "Headers as divs with click handlers.",
            "Multiple panels open with no exposed state.",
        ],
        "catalog": "python3 scripts/query_catalog.py --component accordion --limit 5",
    },
]

# ---------------------------------------------------------------------------
# Playbook knowledge: 6 end-to-end playbooks
# ---------------------------------------------------------------------------

PLAYBOOKS: list[dict] = [
    {
        "slug": "landing-page",
        "title": "Landing Page",
        "mode": "Persuade",
        "outcome": "a stranger converts after understanding the mechanism in one viewport",
        "phases": [
            ("Ground", [
                "Name the product, the single visitor, and the one conversion that counts.",
                "Collect the proof you actually have: screenshots, numbers with sources, quotes with names.",
                "Write the three-second test sentence: 'This is X for Y - it does Z.'",
            ]),
            ("Plan", [
                "First viewport: mechanism (product in use) + claim + one CTA; nothing else competes.",
                "Sequence: mechanism, consequence, proof, objection handling, secondary action.",
                "Palette: neutral base, one accent for the CTA path only; type: one display for the claim, one UI face.",
                "Signature: pick one - the claim typography, the product shot treatment, or the proof layout.",
            ]),
            ("Challenge", [
                "Swap test: replace the name with a competitor - the page must stop fitting.",
                "Similar-prompt test: name the generic answer (hero + two buttons + gradient) and remove its tells.",
                "Proof audit: every number carries source and date; every quote carries a name and role.",
            ]),
            ("Build", [
                "Real content first: longest headline, real screenshot, actual price.",
                "States: loading, form error, success, and the slow-network path for the hero image.",
                "Quality floor: 320px reflow, focus visible, reduced motion, contrast on every pair, 44px targets.",
            ]),
            ("Critique", [
                "Squint test: one focal point survives blur.",
                "3-second test with a stranger (or a fresh screenshot at arm's length).",
                "Chanel rule: remove one accessory and keep the clearer version.",
                "Form walk: keyboard-only submit including the error path.",
            ]),
        ],
        "handoff": [
            "Record the swap-test result and what changed after critique in the plan.",
            "Ship the form with its error and success states, not just the happy path.",
            "Pin the proof sources next to the claims they support.",
        ],
    },
    {
        "slug": "dashboard",
        "title": "Dashboard",
        "mode": "Operate",
        "outcome": "an operator spots the exception and acts without leaving the view",
        "phases": [
            ("Ground", [
                "Name the operator, the exception they fear, and the action they take next.",
                "List the five questions the dashboard must answer in the first viewport.",
                "Collect real data shapes: worst-case lengths, spike days, empty accounts.",
            ]),
            ("Plan", [
                "Shell: nav, exception rail, KPI row, one annotated chart, detail table.",
                "Reading order = urgency order; the rail carries what needs attention now.",
                "Tokens: neutral surfaces, semantic status (ok/warn/critical), one accent for selection.",
                "Signature: the exception rail or the chart annotation language - choose one.",
            ]),
            ("Challenge", [
                "Default-dependency test: is the chart library choice justified by the data type?",
                "Anti-slop sweep: no rainbow charts, no twelve equal KPI cards, no card soup.",
                "Metric audit: every KPI states unit, window, and comparison basis.",
            ]),
            ("Build", [
                "Shell with real data first, then the rail, then one chart end to end.",
                "States: loading skeletons matching column widths, empty, stale, partial, error, zero-result.",
                "Quality floor: tabular figures, keyboard sort/filter, grayscale-legible status, 320px reflow.",
            ]),
            ("Critique", [
                "First viewport answers what changed and what needs me.",
                "Keyboard walk: rail, KPIs, chart controls, table, actions.",
                "320px and 200% zoom screenshots; no horizontal page scroll.",
                "Reduced motion: every state change still understandable.",
            ]),
        ],
        "handoff": [
            "Ship the state matrix with the component.",
            "Record catalog choices and reasons in the plan.",
            "Pin the chart annotation style in the design system doc.",
        ],
    },
    {
        "slug": "documentation-site",
        "title": "Documentation Site",
        "mode": "Read",
        "outcome": "a reader finds a working answer and leaves without a ticket",
        "phases": [
            ("Ground", [
                "List the top ten questions support actually receives.",
                "Identify the reader's moment: mid-task, mid-error, scanning.",
                "Collect the version matrix: what is current, what is legacy, what is next.",
            ]),
            ("Plan", [
                "Answer-first article template; three-column shell (nav, article, TOC).",
                "Version banner, last-verified date, prerequisites above the first command.",
                "Type: UI face + mono; measure 65-75ch; headings mirror the TOC outline.",
                "Signature: the answer-first layout or the persistent map - one of them.",
            ]),
            ("Challenge", [
                "Similar-prompt test against the default docs template.",
                "Snippet audit: every block runs as shown in a clean environment.",
                "Dead-link audit: prev/next, in-page anchors, cross-references.",
            ]),
            ("Build", [
                "One complete article end to end, including 404, outdated, and offline states.",
                "Search with an empty state that offers rephrasing and a starting page.",
                "Quality floor: skip link, heading order, scrollable code regions, focus under sticky header.",
            ]),
            ("Critique", [
                "Task-completion walk with a first-time reader.",
                "Copy/paste every snippet; verify expected output.",
                "Keyboard: skip link, search combobox, TOC current section.",
                "320px: code blocks scroll inside themselves, never the page.",
            ]),
        ],
        "handoff": [
            "Ship the article template with its states as a component.",
            "Keep the snippet inventory in the repo for CI.",
            "Hand over the search index format with the UI.",
        ],
    },
    {
        "slug": "checkout",
        "title": "Checkout",
        "mode": "Persuade",
        "outcome": "a buyer completes a purchase with no fee or data surprises",
        "phases": [
            ("Ground", [
                "Name the product, the buyer's remaining doubt, and the trust that resolves it.",
                "List every cost: price, tax, shipping, fees - and where each must appear.",
                "Collect failure scenarios: declined card, expired session, address mismatch.",
            ]),
            ("Plan", [
                "Flow: cart review -> details -> payment -> confirmation, with a persistent order summary.",
                "One column on mobile; summary sticky on desktop; no modal mazes.",
                "Type: tabular figures for money; labels persistent; errors inline.",
                "Signature: the honest total (all-in price from the first screen).",
            ]),
            ("Challenge", [
                "Fee audit: any cost revealed after the payment step is a defect.",
                "Similar-prompt test against three generic checkout templates.",
                "Field audit: cut every field validation can derive or another system holds.",
            ]),
            ("Build", [
                "Real card and address data through the whole flow, including failures.",
                "States: processing, declined (with issuer reason), address mismatch, session expiry.",
                "Quality floor: autocomplete tokens, error summary focus, 320px form, 16px inputs.",
            ]),
            ("Critique", [
                "Two-minute purchase walk on a phone, keyboard-only on desktop.",
                "Screenshot the payment step: trust evidence in frame.",
                "Grayscale: selected plan and status legible without color.",
                "Session-expiry test: input preserved or explicitly saved.",
            ]),
        ],
        "handoff": [
            "Ship all payment states wired to fixtures.",
            "Record the fee-visibility rule in the pricing component.",
            "Hand over the money formatting helper with tabular numerals.",
        ],
    },
    {
        "slug": "design-system",
        "title": "Design System",
        "mode": "Operate",
        "outcome": "a team ships consistent UI from shared tokens, primitives, and rules",
        "phases": [
            ("Ground", [
                "Inventory what exists: colors in use, one-off spacing, duplicate components.",
                "Name the consumers: which teams, which frameworks, which products.",
                "Collect the failures consistency should prevent (the real mandate).",
            ]),
            ("Plan", [
                "Token layers: primitive -> semantic -> component; components consume semantic only.",
                "Primitives: button, input, field, dialog, table, toast - each with a full state matrix.",
                "Documentation template: purpose, anatomy, states, a11y, do/don't, code.",
                "Signature: one - either the naming discipline or the theming model; not both at once.",
            ]),
            ("Challenge", [
                "Default-dependency test: every library choice recorded with license and a11y notes.",
                "Adoption test: can a new engineer build a form without reading the source?",
                "Escape-hatch audit: private overrides are bugs, not features.",
            ]),
            ("Build", [
                "Tokens as CSS custom properties; themes swap values, not names.",
                "Each primitive ships with keyboard tests and contrast pairs in CI.",
                "Quality floor applied to the system itself: focus, contrast, reduced motion, 320px.",
            ]),
            ("Critique", [
                "Build one real screen from the system with no private CSS.",
                "Theme swap test: light to dark with zero component edits.",
                "Screen-reader pass over every primitive's states.",
                "Version the system; record breaking changes with migration notes.",
            ]),
        ],
        "handoff": [
            "Publish the token JSON and the component contract together.",
            "Keep the contribution guide and the deprecation policy in the repo.",
            "Run the validator and the accessibility suite on every release.",
        ],
    },
    {
        "slug": "redesign-pass",
        "title": "Redesign Pass",
        "mode": "Persuade",
        "outcome": "a shipped interface improved measurably without a risky big-bang rewrite",
        "phases": [
            ("Ground", [
                "Baseline first: screenshots, task timings, error rates, and the current complaints.",
                "Name the one job the redesign must improve - not everything.",
                "Collect constraints: brand, deadlines, tech debt, the politics of change.",
            ]),
            ("Plan", [
                "Sequence the work: highest-friction flow first, cosmetics last.",
                "Token migration before component changes so themes follow.",
                "Define the signature: what will be visibly different in one screenshot.",
                "Write the stop conditions: what will NOT change in this pass.",
            ]),
            ("Challenge", [
                "Similar-prompt test: make sure the new direction is not just a different default.",
                "Risk audit: which flows can break revenue or accessibility - those get extra tests.",
                "Scope audit: every item needs an owner and a done definition.",
            ]),
            ("Build", [
                "Ship behind flags; measure each increment against the baseline.",
                "Carry the quality floor into every touched component.",
                "Keep a scratch note of what was tried - memory is for humans, notes are for agents.",
            ]),
            ("Critique", [
                "Compare screenshots against the baseline, not against intentions.",
                "Re-run the original task timings; improvement must be measurable.",
                "Accessibility regression pass on everything touched.",
                "Chanel rule: remove one accessory from the new design before shipping.",
            ]),
        ],
        "handoff": [
            "Archive the baseline so the next pass can prove its own improvement.",
            "Record which components were touched and which tests cover them.",
            "Update the design system docs to match what actually shipped.",
        ],
    },
]

# ---------------------------------------------------------------------------
# Checklist knowledge: 4 verification checklists
# ---------------------------------------------------------------------------

CHECKLISTS: list[dict] = [
    {
        "slug": "pre-flight",
        "title": "Pre-flight Checklist",
        "when": "run before every design review or PR that changes visible UI",
        "sections": [
            ("Plan and specificity", [
                "Design plan exists: subject, mode, tokens, layout concept, signature, principles.",
                "Swap test run; the most obvious default was changed.",
                "Component/library choices recorded with id, license, and one-sentence reason.",
            ]),
            ("Content", [
                "Real content everywhere: longest titles, real numbers, plausible copy.",
                "No lorem ipsum, no placeholder labels, no fake metrics.",
                "Every claim that is a number has a source and a date.",
            ]),
            ("Layout and responsive", [
                "320px screenshot with no horizontal page scroll.",
                "200% zoom check; no clipped text or hidden actions.",
                "Breakpoints fire where content failed, not at device cliches.",
            ]),
            ("Interaction", [
                "Keyboard path completes the primary task.",
                "Focus is visible on every interactive element.",
                "Touch targets are at least 44px including padding.",
            ]),
            ("States", [
                "Loading, empty, error, and success designed for every async surface.",
                "Disabled is never the only validation signal.",
                "Destructive actions confirm with the object named.",
            ]),
            ("Motion and polish", [
                "One orchestrated motion moment; no fade-up on every section.",
                "prefers-reduced-motion path verified.",
                "Chanel rule: one accessory removed.",
            ]),
        ],
    },
    {
        "slug": "accessibility",
        "title": "Accessibility Checklist",
        "when": "run on every PR that touches interactive UI - accessibility is design material",
        "sections": [
            ("Perceivable", [
                "Body text contrast >= 4.5:1; large text and meaningful UI boundaries >= 3:1.",
                "Hover, focus, disabled, and dark-surface pairs all checked, not just the resting pair.",
                "Color is never the only cue for status, selection, or error.",
                "Images have meaningful alt, or empty alt when decorative.",
                "Media has captions or a transcript as appropriate.",
            ]),
            ("Operable", [
                "Every task completes with the keyboard alone, including dialogs and menus.",
                "Focus order follows visual order; focus is never lost after overlays close.",
                "Focus-visible style exists and passes contrast on every surface.",
                "No keyboard traps; Escape closes overlays and returns focus to the trigger.",
                "Touch targets >= 44px; no hover-only affordances for essential actions.",
                "Timing: no unexpected timeouts, or a way to extend.",
            ]),
            ("Understandable", [
                "Labels are persistent and programmatically associated.",
                "Errors identify the field, the problem, and the fix - announced on submit.",
                "Language of the page and of changed passages is declared.",
                "Navigation and controls behave consistently across views.",
            ]),
            ("Robust", [
                "Semantic HTML first; ARIA only where native falls short.",
                "Landmarks and heading levels are correct on every page.",
                "Live regions announce async results politely without focus theft.",
                "Works at 200% zoom and at 320px without loss of content or function.",
                "Tested with at least one screen reader on the primary flow.",
            ]),
        ],
    },
    {
        "slug": "visual-craft",
        "title": "Visual Craft Checklist",
        "when": "run during critique, before any polish pass is called done",
        "sections": [
            ("Hierarchy", [
                "Squint test: one focal point per viewport survives blur.",
                "Three-second test: what it is and what to do are clear.",
                "Type scale is a system: each step has a job, no orphan sizes.",
                "Line length sits between roughly 45 and 75 characters for body text.",
            ]),
            ("Color", [
                "Palette derives from the subject, not a trend list.",
                "One accent with one job per viewport; scarcity counted.",
                "Dark mode re-derives elevation from surfaces, not shadows pasted on.",
                "OKLCH ramps check lightness steps and contrast at every step.",
            ]),
            ("Space and structure", [
                "Every gap maps to the named spacing scale.",
                "Borders and rules encode meaning or are removed.",
                "Alignment: rows and columns share edges; tables use tabular figures.",
                "Cards exist only where the content is genuinely a repeated object.",
            ]),
            ("Motion and imagery", [
                "Motion explains one state change; everything else is static.",
                "Images reserve aspect ratio; no layout shift on load.",
                "Icons come from one drawing system at one optical weight.",
                "Chanel rule applied: one accessory removed and the result kept.",
            ]),
        ],
    },
    {
        "slug": "production",
        "title": "Production Checklist",
        "when": "run before merge and before release - the last gate",
        "sections": [
            ("Quality floor", [
                "320px reflow and 200% zoom verified on primary views.",
                "Contrast pairs pass, including hover/focus/disabled and dark theme.",
                "Reduced motion removes transforms, parallax, autoplay, scroll timelines.",
                "Loading and font strategies avoid layout shift; media dimensions reserved.",
            ]),
            ("Content and states", [
                "Real content in every view; no lorem, no placeholder-only labels.",
                "Empty, error, loading, and success states shipped with the feature.",
                "Error copy names cause, preserved data, and next step.",
            ]),
            ("Accessibility", [
                "Keyboard walkthrough of the primary flow, including failure paths.",
                "Screen-reader spot-check of the main view and one dialog.",
                "Focus visible everywhere; no focus lost after navigation or overlays.",
            ]),
            ("Dependencies and data", [
                "Catalog choices recorded: id, version, license, reason.",
                "No new dependency without an a11y and maintenance note.",
                "Remote data (manifests, APIs) validated; failures degrade gracefully.",
            ]),
            ("Engineering hygiene", [
                "Validator and unit tests pass: python3 scripts/validate_skill.py.",
                "Generated files are current if the generator ran.",
                "CHANGELOG updated for user-visible changes.",
                "Screenshots of primary views at 320px and 1280px attached to the PR.",
            ]),
        ],
    },
]

# ---------------------------------------------------------------------------
# Prompt knowledge: 6 prompt libraries
# ---------------------------------------------------------------------------

PROMPT_LIBS: list[dict] = [
    {
        "slug": "research-prompts",
        "title": "Research Prompts",
        "purpose": "ground a design in the subject before any visual decision",
        "prompts": [
            ("Subject mining", "List the ten most specific artifacts, materials, and vocabulary terms from {subject}'s world. For each, say what visual decision it could drive. Exclude anything a competitor could also claim."),
            ("Audience skepticism", "Write the three objections the {audience} member has when they reach this page. For each objection, name where on the page it must be answered and what evidence answers it."),
            ("Mode classification", "Classify this surface as Persuade, Operate, Read, or Experience. Write the one success sentence for that mode, then list what a wrong mode would look like on this exact brief."),
            ("Existing evidence", "Inventory what proof already exists: screenshots, numbers with sources, named quotes, certifications. Mark each as usable now, needs work, or missing - and what the missing ones would take."),
            ("Constraint scan", "List every hard constraint: brand, deadline, tech, legal, performance. For each, say what it forbids and what it forces - constraints are design material, not obstacles."),
        ],
        "output": "A one-page research note with artifacts, objections, mode, proof inventory, and constraints - cited, dated, and specific to this subject.",
    },
    {
        "slug": "concept-prompts",
        "title": "Concept Prompts",
        "purpose": "generate and stress-test visual directions before committing",
        "prompts": [
            ("Three directions", "Propose three visually distinct directions for {subject}, each in one sentence: structural move, material reference, and the one memorable thing. They must not share a palette origin."),
            ("Swap test", "Take direction {n} and replace the product name with its strongest competitor's. Write what still fits. Anything that still fits is a default - change it and say what changed."),
            ("Generic shadow", "Describe the generic AI answer to this brief in three sentences. Then list every tell in your direction that matches that shadow and remove at least the most visible one."),
            ("Signature budget", "Name the single signature of direction {n}. List every other element competing with it and demote or remove each one. Show the before/after element inventory."),
            ("Constraint pressure", "Apply the hardest constraint from research to direction {n}: what breaks, what gets better, and what the design must become as a result."),
        ],
        "output": "Three named directions with swap-test results, demoted elements, and one chosen direction with its recorded reasons.",
    },
    {
        "slug": "critique-prompts",
        "title": "Critique Prompts",
        "purpose": "review your own output like a stranger seeing it for the first time",
        "prompts": [
            ("Three-second test", "Look at the first viewport for three seconds. Write what you think this is, what you can do, and what you'd do next - then compare with the brief's intent and list the gaps."),
            ("Squint hierarchy", "Blur the view. List the first, second, and third things you notice. If the order does not match the content's priority, name the specific change that fixes it."),
            ("Stranger pass", "Write five questions a stranger would ask while scanning. Answer each from what is on the screen alone. Every 'it depends' is a design failure - locate it."),
            ("Chanel rule", "List every decorative element. Remove the one that serves the brief least. Describe the result in one sentence and decide whether to keep the removal."),
            ("State sweep", "For each interactive element, list its default, hover, focus, active, disabled, loading, error, and empty states as shipped. Mark every gap as a defect."),
            ("Floor audit", "Verify the quality floor: 320px, 200% zoom, focus visible, reduced motion, contrast pairs, 44px targets, real content. Report pass/fail per item with evidence."),
        ],
        "output": "A critique note: what a stranger saw, hierarchy order, unanswered questions, removed accessories, state gaps, and floor results - each with a concrete fix.",
    },
    {
        "slug": "implementation-prompts",
        "title": "Implementation Prompts",
        "purpose": "turn a chosen direction into code without losing the decisions",
        "prompts": [
            ("Token translation", "Convert the design plan's palette, type, spacing, and motion into CSS custom properties named by role. No component may reference a raw value that appears twice."),
            ("Component contract", "For component {name}, write its state matrix (default, hover, focus, active, disabled, loading, error, empty) as markup and tokens before writing styles."),
            ("Progressive build", "Build the page in this order: semantic HTML with real content, token layer, layout, component states, motion last. State what each step verified before the next began."),
            ("Dependency fit", "For the chosen catalog entry {id}, verify license, accessibility claims, bundle cost, theming, and SSR support. Record pass/fail per item and the decision that follows."),
            ("Floor first", "Implement 320px reflow, focus-visible, reduced motion, and contrast pairs as part of the component, not as a follow-up ticket. List where each lives in the code."),
        ],
        "output": "Code that matches the plan, with each decision's location noted so a reviewer can trace design intent to implementation.",
    },
    {
        "slug": "refactor-prompts",
        "title": "Refactor Prompts",
        "purpose": "improve an existing interface without breaking what works",
        "prompts": [
            ("Baseline first", "Capture the current state: screenshots at 320px and 1280px, the primary task timing, and the top three complaints. A refactor without a baseline cannot prove improvement."),
            ("Tell inventory", "Walk references/anti-slop.md and list every tell present in the current UI, with file and line. Order by how visible it is to a first-time user."),
            ("Token promotion", "Find repeated raw values (colors, spacing, radii, durations) in the code. Propose the semantic token each becomes and the migration order that avoids visual drift."),
            ("State completion", "List components missing loading, empty, error, or focus states. For each, specify the exact copy and behavior the state needs - then implement."),
            ("Safe sequence", "Order the refactor so each step is shippable: tokens, then primitives, then composition. State the verification for each step before starting the next."),
        ],
        "output": "A refactor plan with a baseline, a prioritized tell list, token migrations, state completions, and a safe shipping sequence.",
    },
    {
        "slug": "handoff-prompts",
        "title": "Handoff Prompts",
        "purpose": "pass finished work to teammates or agents without losing decisions",
        "prompts": [
            ("Decision log", "List the five decisions that most shape this UI, each with the alternative that was rejected and the reason. A reviewer should be able to defend each without asking you."),
            ("State inventory", "Document every component's states with example copy and a screenshot reference. Mark which states have fixtures in the repo."),
            ("Token map", "Publish the token names, their roles, and the values per theme. State which tokens components must never bypass."),
            ("Quality evidence", "Attach the evidence: 320px and 1280px screenshots, keyboard walkthrough notes, contrast pairs, reduced-motion behavior, and the test commands that verify them."),
            ("Next actions", "Write the three most likely next requests and where each would be implemented - file paths and components, not vague areas."),
        ],
        "output": "A handoff note: decision log, state inventory, token map, quality evidence, and next actions - enough for a teammate to continue without a meeting.",
    },
]

# ---------------------------------------------------------------------------
# Guide generators
# ---------------------------------------------------------------------------


def _pick(items: list, slug: str, count: int) -> list:
    """Deterministically pick `count` items for a slug (stable across runs)."""
    start = sum(ord(ch) for ch in slug) % len(items)
    return [items[(start + i) % len(items)] for i in range(count)]


def domain_guide(d: dict) -> list[str]:
    out = h(1, f"{d['title']}: Domain Guide")
    out += para(
        f"A deep dive for {d['subject']}. The surface mode is {d['mode']}; the job is {d['job']}. "
        f"The audience is {d['audience']}. Success looks like this: {d['success']}."
    )
    out += h(2, "Facts at a glance")
    out += table(
        ["Field", "Value"],
        [
            ["Mode", d["mode"]],
            ["Primary job", d["job"]],
            ["Audience", d["audience"]],
            ["Success condition", d["success"]],
        ],
    )
    out += h(2, "Signature directions")
    out += para("Each direction is one memorable decision. Pick one and keep everything else quiet around it.")
    out += numbered([
        prefixed(f"**{name}** - ", f"{desc} Verify: {check}")
        for name, desc, check in d["signatures"]
    ])
    out += h(2, "Color direction")
    out += para(d["palette"])
    out += h(2, "Typography direction")
    out += para(d["type"])
    out += h(2, "Layout concept")
    out += para(d["layout"])
    out += code_block(d["wireframe"])
    out += h(2, "Motion direction")
    out += para(d["motion"])
    out += h(2, "Component strategy")
    out += para(
        "Query the offline catalog for these roles rather than loading 1,000+ entries into context. "
        "Record the chosen id, license, and one-sentence reason in the design plan."
    )
    out += table(
        ["Component", "Why it matters here", "Catalog query"],
        [[name, why, f"`{query}`"] for name, why, query in d["components"]],
    )
    out += h(2, "States and edge cases")
    out += para("Ship these with the feature, not after it.")
    out += table(
        ["State", "What the user sees"],
        [[state, behavior] for state, behavior in d["states"]],
    )
    out += h(2, "Content patterns")
    out += bullets(d["content"])
    out += h(2, "Accessibility floor")
    out += bullets(d["a11y"])
    out += h(2, "Catalog queries")
    out += code_block(d["queries"], lang="bash")
    out += h(2, "Workflow")
    out += numbered(d["workflow"])
    out += h(2, "Critique checklist")
    out += checks(d["critique"])
    out += h(2, "Common failures")
    out += bullets(d["failures"])
    out += h(2, "Copy examples")
    out += table(
        ["Weak", "Better"],
        [[weak, better] for weak, better in d["copy"]],
    )
    # Cross-links into the appendices, picked deterministically per domain.
    out += _cross_links(d["slug"])
    out += h(2, "Handoff notes")
    out += bullets(d["handoff"])
    return out


def _cross_links(slug: str) -> list[str]:
    """Appendix cross-links picked deterministically per guide."""
    out: list[str] = []
    out += h(2, "Patterns to apply here")
    for index in _pick(list(range(len(PATTERN_ROOTS))), slug, 5):
        why, check, failure = PATTERN_ADVICE[index]
        out.append(prefixed(f"- **{cap(PATTERN_ROOTS[index])}** - ", f"{why} Verify: {check} Fails when: {failure}"))
    out.append("")
    out += h(2, "Anti-patterns to sweep for")
    for index in _pick(list(range(len(ANTI_ROOTS))), slug + "anti", 5):
        why, fix, guard = ANTI_FIXES[index]
        out.append(prefixed(f"- **{cap(ANTI_ROOTS[index])}** - ", f"{why} Fix: {fix} Guard: {sentence(guard)}"))
    out.append("")
    out += h(2, "Critique questions")
    for index in _pick(list(range(len(QUESTION_ROOTS))), slug + "q", 5):
        out.append(prefixed(f"- {QUESTION_ROOTS[index]} ", f"Lever: {QUESTION_LEVERS[index]}"))
    out.append("")
    return out


def stack_guide(s: dict) -> list[str]:
    out = h(1, f"{s['title']}: Stack Guide")
    out += para(
        f"Implementation guidance for {s['title']}. The job: {s['job']}. "
        f"Choose this stack when: {s['fit']}."
    )
    out += h(2, "Principles")
    out += bullets(s["principles"])
    out += h(2, "Token and theme strategy")
    out += table(
        ["Concern", "Approach"],
        [[name, approach] for name, approach in s["tokens"]],
    )
    out += h(2, "Forms and validation")
    out += bullets(s["forms"])
    out += h(2, "Accessibility integration")
    out += bullets(s["a11y"])
    out += h(2, "Motion")
    out += bullets(s["motion"])
    out += h(2, "Testing expectations")
    out += bullets(s["testing"])
    out += h(2, "Known gotchas")
    out += bullets(s["gotchas"])
    out += h(2, "Catalog entry point")
    out += code_block([s["catalog"]], lang="bash")
    out += h(2, "Stack-specific critique")
    out += checks([
        "Does any component bypass the semantic token layer with a raw value?",
        "Is focus management centralized and tested by keyboard?",
        "Does reduced motion disable transforms, autoplay, and scroll timelines?",
        "Are the gotchas above searched for in this codebase before review?",
        "Would the swap test fail for a competitor using this same stack setup?",
    ])
    out += _cross_links(s["slug"] + "-stack")
    return out


def component_guide(c: dict) -> list[str]:
    out = h(1, f"{c['title']}: Component Deep Dive")
    out += para(f"The job: {c['job']}. Anatomy: {c['anatomy']}.")
    out += h(2, "State matrix")
    out += table(
        ["State", "Behavior"],
        [[state, behavior] for state, behavior in c["states"]],
    )
    out += h(2, "Keyboard behavior")
    out += bullets(c["keyboard"])
    out += h(2, "ARIA contract")
    out += para(c["aria"])
    out += h(2, "Content rules")
    out += bullets(c["content"])
    out += h(2, "Responsive behavior")
    out += para(c["responsive"])
    out += h(2, "Test plan")
    out += checks(c["testing"])
    out += h(2, "Failure modes")
    out += bullets(c["failures"])
    out += h(2, "Catalog entry point")
    out += code_block([c["catalog"]], lang="bash")
    out += h(2, "Definition of done")
    out += checks([
        "Every row of the state matrix renders with real copy.",
        "The keyboard path in this document completes without a mouse.",
        "The ARIA contract matches the rendered accessibility tree.",
        "320px and 200% zoom keep every action reachable.",
        "Reduced motion leaves every state change understandable.",
    ])
    out += _cross_links(c["slug"] + "-component")
    return out


def playbook_doc(p: dict) -> list[str]:
    out = h(1, f"{p['title']}: End-to-End Playbook")
    out += para(
        f"Surface mode: {p['mode']}. The outcome this playbook drives: {p['outcome']}. "
        "Work the phases in order; do not skip the challenge step because the plan feels good."
    )
    for phase, steps in p["phases"]:
        out += h(2, phase)
        out += numbered(steps)
    out += h(2, "Handoff")
    out += bullets(p["handoff"])
    out += h(2, "Playbook critique")
    out += checks([
        "Did the plan change after the challenge step? Record what changed.",
        "Is the signature visible in the first viewport of the built result?",
        "Did every phase produce an artifact (note, sketch, screenshot, or test)?",
        "Does the result survive the swap test against a competitor?",
        "Is the smallest next fix identified before handoff?",
    ])
    out += _cross_links(p["slug"] + "-playbook")
    return out


def checklist_doc(c: dict) -> list[str]:
    out = h(1, c["title"])
    out += para(f"Run this checklist {c['when']}. Every item is verifiable: if you cannot show evidence, it is not done.")
    for section, items in c["sections"]:
        out += h(2, section)
        out += checks(items)
    out += h(2, "Sign-off")
    out += bullets([
        "All items above are checked, with evidence attached (screenshot, test output, or file path).",
        "Any skipped item has a written reason and an owner for follow-up.",
        "The validator passes: `python3 scripts/validate_skill.py`.",
    ])
    out += _cross_links(c["slug"] + "-checklist")
    return out


def prompt_lib_doc(p: dict) -> list[str]:
    out = h(1, p["title"])
    out += para(f"{p['purpose'].capitalize()}. Each prompt is written to be copied as-is; replace the braces with the brief's specifics.")
    for name, text in p["prompts"]:
        out += h(2, name)
        out += para(text)
    out += h(2, "Expected output")
    out += para(p["output"])
    out += h(2, "Usage rules")
    out += bullets([
        "Run one prompt per pass; do not blend two prompts into one vague request.",
        "Keep the output as a dated note in the workspace so the next pass can see what was tried.",
        "If an answer could apply to any project, it is not specific enough - re-run with the subject's artifacts in view.",
    ])
    out += _cross_links(p["slug"] + "-prompts")
    return out


# ---------------------------------------------------------------------------
# Appendix generators (540 entries each, 18 contexts x 30 roots)
# ---------------------------------------------------------------------------


def appendix_patterns() -> list[str]:
    out = h(1, "Appendix: 540 Checkable Design Patterns")
    out += para("Use this as a decision vocabulary. A pattern is useful only when the brief gives it a reason; each entry names the job to protect, a check, a failure mode, and a context-specific guard.")
    index = 1
    for context in CONTEXTS:
        focus, stress, evidence, intervention = CONTEXT_DETAILS[context]
        out += h(2, context.title())
        out += para(f"For {context}, protect {focus}. The stress case is {stress}; the review evidence is {evidence}.")
        for root, (why, check, failure) in zip(PATTERN_ROOTS, PATTERN_ADVICE):
            out.append(f"{index}. **{root.title()} — {context.title()}**")
            out.append(prefixed("   - Use: ", f"{why} Here, protect {focus}; {stress} should not change the decision."))
            out.append(prefixed("   - Verify: ", f"{check} Use {evidence}. Context guard: {sentence(intervention)}"))
            out.append(prefixed("   - Fails when: ", failure))
            out.append("")
            index += 1
    return out


def appendix_anti_patterns() -> list[str]:
    out = h(1, "Appendix: 540 Anti-Patterns and Fixes")
    out += para("These are defaults, not sins. A brief can legitimately request any of them; the failure is using one without a reason. Each entry gives the information loss, a concrete repair, and a context-specific guard.")
    index = 1
    for context in CONTEXTS:
        focus, stress, evidence, intervention = CONTEXT_DETAILS[context]
        out += h(2, context.title())
        out += para(f"For {context}, protect {focus}. The stress case that exposes lazy defaults is {stress}.")
        for root, (why, fix, guard) in zip(ANTI_ROOTS, ANTI_FIXES):
            out.append(f"{index}. **{root.title()} — {context.title()}**")
            out.append(prefixed("   - Why it fails: ", f"{why} For {context}, protect {focus}."))
            out.append(prefixed("   - Fix: ", f"{fix} Use {evidence}; the guard is: {sentence(guard)}"))
            out.append(prefixed("   - Context intervention: ", sentence(intervention)))
            out.append("")
            index += 1
    return out


def appendix_questions() -> list[str]:
    out = h(1, "Appendix: 540 Critique Questions")
    out += para("Use a small, relevant subset per review. A question that cannot change a decision is noise. Each entry names the evidence that would settle it and the smallest lever to pull if the answer is weak.")
    index = 1
    for context in CONTEXTS:
        focus, stress, evidence, intervention = CONTEXT_DETAILS[context]
        out += h(2, context.title())
        out += para(f"For {context}, protect {focus}. The evidence that settles a review is {evidence}.")
        for question, lever in zip(QUESTION_ROOTS, QUESTION_LEVERS):
            out.append(f"{index}. **{question} — {context.title()}**")
            out.append(prefixed("   - Evidence: ", f"{sentence(cap(evidence))} Stress case: {sentence(cap(stress))}"))
            out.append(prefixed("   - If the answer is weak: ", f"{sentence(lever)} Also {sentence(intervention)}"))
            out.append("")
            index += 1
    return out


def appendix_glossary() -> list[str]:
    out = h(1, "Appendix: Design Vocabulary")
    out += para("A shared vocabulary keeps critique specific. Each term is paired with a decision, a check, a misuse to avoid, and applied examples in real interface contexts.")
    out += table(
        ["Term", "Working definition", "Decision it changes"],
        [[term, definition, TERM_USAGE[term][0]] for term, definition in TERMS],
    )
    out += h(2, "Applied glossary")
    for index, (term, definition) in enumerate(TERMS):
        decision, check, misuse = TERM_USAGE[term]
        out += h(3, term)
        out += para(definition)
        out.append(prefixed("- Decision: ", decision))
        out.append(prefixed("- Check: ", check))
        out.append(prefixed("- Avoid: ", misuse))
        for offset in range(3):
            context = CONTEXTS[(index * 3 + offset) % len(CONTEXTS)]
            focus, stress, evidence, _ = CONTEXT_DETAILS[context]
            out.append(prefixed("- For ", f"{context}, {decision[0].lower() + decision[1:]} Protect {focus}; stress it with {stress}; use {sentence(evidence)}"))
        out.append("")
    return out


# ---------------------------------------------------------------------------
# Deep index and entry point
# ---------------------------------------------------------------------------


def deep_index() -> list[str]:
    out = h(1, "Deep-Dive Index")
    out += para(
        "The map of the progressive-disclosure library. Load at most one relevant deep dive per task; "
        "SKILL.md remains the loop. Everything here is generated by `scripts/generate_deep_dives.py`."
    )
    out += h(2, "Domain guides")
    out += table(
        ["File", "Covers"],
        [[f"references/domains/{d['slug']}.md", f"{d['title']} - {d['job']}"] for d in DOMAINS],
    )
    out += h(2, "Stack guides")
    out += table(
        ["File", "Covers"],
        [[f"references/stacks/{s['slug']}.md", f"{s['title']} - {s['job']}"] for s in STACKS],
    )
    out += h(2, "Component deep dives")
    out += table(
        ["File", "Covers"],
        [[f"references/components/{c['slug']}.md", f"{c['title']} - {c['job']}"] for c in COMPONENTS],
    )
    out += h(2, "Playbooks")
    out += table(
        ["File", "Covers"],
        [[f"playbooks/{p['slug']}.md", f"{p['title']} - {p['outcome']}"] for p in PLAYBOOKS],
    )
    out += h(2, "Checklists")
    out += table(
        ["File", "Covers"],
        [[f"checklists/{c['slug']}.md", f"{c['title']} - {c['when']}"] for c in CHECKLISTS],
    )
    out += h(2, "Prompt libraries")
    out += table(
        ["File", "Covers"],
        [[f"prompts/{p['slug']}.md", f"{p['title']} - {p['purpose']}"] for p in PROMPT_LIBS],
    )
    out += h(2, "Appendices")
    out += table(
        ["File", "Covers"],
        [
            ["references/appendix-patterns.md", "540 context-specific patterns with checks and guards"],
            ["references/appendix-anti-patterns.md", "540 context-specific anti-patterns with concrete repairs"],
            ["references/appendix-questions.md", "540 context-specific critique questions with evidence and levers"],
            ["references/appendix-glossary.md", "Applied design vocabulary with decisions, checks, and misuses"],
        ],
    )
    out += h(2, "How to choose")
    out += bullets([
        "Run the gated procedure first: `references/full-flow.md` names which artifact each stage must produce.",
        "Match the task to one row above; open that file only.",
        "For library or component selection, query the catalog instead: `python3 scripts/query_catalog.py --help`.",
        "For the review vocabulary, open the relevant appendix and take a small subset - never all 540 at once.",
    ])
    return out


def write(rel_path: str, lines: list[str]) -> int:
    path = ROOT / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(lines).rstrip("\n") + "\n"
    path.write_text(text, encoding="utf-8")
    return len(text.splitlines())


def main() -> int:
    total = 0
    counts: list[tuple[str, int]] = []
    for d in DOMAINS:
        counts.append((f"references/domains/{d['slug']}.md", write(f"references/domains/{d['slug']}.md", domain_guide(d))))
    for s in STACKS:
        counts.append((f"references/stacks/{s['slug']}.md", write(f"references/stacks/{s['slug']}.md", stack_guide(s))))
    for c in COMPONENTS:
        counts.append((f"references/components/{c['slug']}.md", write(f"references/components/{c['slug']}.md", component_guide(c))))
    for p in PLAYBOOKS:
        counts.append((f"playbooks/{p['slug']}.md", write(f"playbooks/{p['slug']}.md", playbook_doc(p))))
    for c in CHECKLISTS:
        counts.append((f"checklists/{c['slug']}.md", write(f"checklists/{c['slug']}.md", checklist_doc(c))))
    for p in PROMPT_LIBS:
        counts.append((f"prompts/{p['slug']}.md", write(f"prompts/{p['slug']}.md", prompt_lib_doc(p))))
    counts.append(("references/appendix-patterns.md", write("references/appendix-patterns.md", appendix_patterns())))
    counts.append(("references/appendix-anti-patterns.md", write("references/appendix-anti-patterns.md", appendix_anti_patterns())))
    counts.append(("references/appendix-questions.md", write("references/appendix-questions.md", appendix_questions())))
    counts.append(("references/appendix-glossary.md", write("references/appendix-glossary.md", appendix_glossary())))
    counts.append(("references/deep-index.md", write("references/deep-index.md", deep_index())))

    total = sum(count for _, count in counts)
    print("Generated deep-dive library.")
    for path, count in counts:
        print(f"  {count:5d}  {path}")
    print(f"  {total:5d}  total generated lines ({len(counts)} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())




