# Circle Design Library (circledesign-lib)

The publisher hosts a curated set of design reference images (webp) indexed by a manifest. There is nothing for you or the user to set up.

- **Base URL**: `https://circledesign-lib.pages.dev`
- **Manifest**: `https://circledesign-lib.pages.dev/manifest.json`
- **Images**: `https://circledesign-lib.pages.dev/<item.file>` (e.g. `https://circledesign-lib.pages.dev/ui/operate/dashboard-bolt.webp`)

If the manifest is unreachable, say so once and continue from the written playbooks - the library is an enhancer, never a blocker.

## How to read a reference

1. **Fetch the manifest** with any HTTP tool (`webfetch` works). Read `items[]`.
2. **Pick by need.** Filter on `tags` - `tags.mode` (`persuade`, `operate`, `read`, `experience`), `tags.surface` (`hero`, `pricing`, `settings`, `empty-state`, `table`...), `tags.qualities` (`type-scale`, `density`, `color-discipline`, `asymmetry`, `motion`...). Prefer items whose `teaches` matches your problem.
3. **View one item at a time.** Open `${baseUrl}/${item.file}` with an image-capable tool: a browser tab plus a screenshot, or download it and use an image-reading tool. Never bulk-dump the library into context.
4. **Inspect at full size before judging.** Describe what is actually there: count type families, estimate the scale ratio, name the accent color and its jobs, note density and spacing rhythm. A filename or a `teaches` line is a hint, not evidence - the manifest may be sparse, so derive the lesson yourself when it is.
5. **Extract structure, not identity.** What transfers: proportion, hierarchy, rhythm, density, type scale relationships, how states are shown. What never transfers: logos, copy, illustrations, distinctive brand elements, exact palettes as a costume.
6. **Write one checkable lesson** in your plan: "hero = 60% viewport, one action, artifact right-aligned, 3 font sizes only" - not "felt nice".
7. **Cite it.** In your plan or handoff: "density after ref `ui/operate/dashboard-bolt.webp`".

If a reference contradicts the brief, the brief wins.

## Worked example

```
webfetch https://circledesign-lib.pages.dev/manifest.json
  -> items[] includes { id: "dashboard-bolt", file: "ui/operate/dashboard-bolt.webp", tags: { mode: "operate" } }

open https://circledesign-lib.pages.dev/ui/operate/dashboard-bolt.webp in a tab, screenshot
  -> inspect: nav structure, content density, where the accent is spent

lesson: "operate/dashboard ref - one accent reserved for the primary metric;
         sections separated by rules, not card boxes; numbers right-aligned tabular."
```

## What to extract from any reference image

- Composition: grid, alignment axis, symmetry vs tension, what occupies the first viewport.
- Type: number of families, scale ratio between steps, measure, case usage, where personality lives.
- Color: dominant / surface / accent counts, where the accent is spent, contrast discipline.
- Density: elements per section, whitespace rhythm, how much is carried by structure vs decoration.
- Craft details: radii language, shadow language, hairline usage, optical alignment.
- States: what hover/focus/empty/error look like when visible.
- The "why it works" sentence - if you cannot write it, you did not learn anything.

## Manifest fields

| Field | Meaning |
| --- | --- |
| `baseUrl` | The publisher's image host - use it as given |
| `items[].id` | Stable kebab-case id |
| `items[].title` | Human label |
| `items[].file` | Path relative to `baseUrl` |
| `items[].tags.mode` | `persuade` / `operate` / `read` / `experience` |
| `items[].tags.surface` | `hero`, `pricing`, `settings`, `table`, `empty-state`, ... |
| `items[].tags.qualities` | `type-scale`, `density`, `color-discipline`, `asymmetry`, `motion`, ... |
| `items[].teaches` | One sentence: what to take from it (may be absent - inspect the image instead) |

## Rules

- The brief and the product's own identity outrank any reference.
- One reference at a time; extract a lesson, not a look.
- Empty or sparse manifest? Work with what is there - the mode folders alone tell you what kind of surface each item is.
