# Design Plan - <project>

> Fill this in before writing code. Keep it to one page. If a line feels like filler, cut it.

## Subject

- **Product**: <what it is>
- **Audience**: <who uses it, in what mood/context>
- **Primary job**: <the one thing the page must accomplish>
- **Surface mode**: <Persuade / Operate / Read / Experience, and why>
- **World to mine for visual language**: <industry, materials, artifacts, vernacular>

## Color

| Name | Hex / OKLCH | Role |
| --- | --- | --- |
| <name> | # | background |
| <name> | # | surface |
| <name> | # | text |
| <name> | # | muted text |
| <name> | # | accent (its 1-2 jobs: ...) |

Contrast check: body text vs bg = :1, text on accent = :1, meaningful UI boundary vs adjacent color = :1. Convert OKLCH to linear sRGB before calculating; OKLCH `L` is not WCAG luminance.

## Type

- **Display**: <family>, <weights>, role
- **Body**: <family>, <weights>, role
- **Mono/utility** (only if needed): <family>, role
- **Scale**: <ratio> - steps: <sizes>
- Why these faces for this subject: <one sentence>

## Layout

<One-sentence concept. Then alignment, max-width, section rhythm.>

```
+------------------------------------------+
|  <ASCII wireframe of first viewport>      |
|                                          |
+------------------------------------------+
```

Responsive floor: 320px CSS width and 200% zoom, no horizontal scroll. Content-driven breakpoints.

## Signature

The ONE memorable thing: <a type treatment / interaction / graphic device / layout move>.

Everything else stays quiet around it.

## Components & libraries

- **Need**: <the specific component or system the task requires>
- **Catalog query**: <command used against `scripts/query_catalog.py`>
- **Shortlist**: <3-5 entries from `assets/catalog/libraries.jsonl`, with ids>
- **Chosen**: <id, version, license, and one-sentence reason>
- **Upstream checks**: accessibility / keyboard behavior, maintenance, bundle cost, theming, SSR, TypeScript support
- **If none**: <what will be built from semantic HTML instead>
- **Rule**: one component system, one icon set, one motion language. See `references/implementation-catalog.md`.

## Principles

1. <rule specific to this page>
2. <rule>
3. <rule>

## Uniqueness review (step 3)

- Swap test: <where it could be any competitor's page -> what you changed>
- Similar-prompt test: <where it matched the generic answer -> what you changed>
- Default-dependency test: <why the chosen library is not merely the first popular result>
- Anti-slop sweep: <tells found -> resolved or justified>
