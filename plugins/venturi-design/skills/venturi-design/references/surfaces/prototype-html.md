# Surface: HTML prototype

A clickable HTML and CSS mock-up of a screen or a flow, usually before a WeWeb build or for a
client presentation. Plain HTML and CSS, no framework dependency.

## Load

- `references/topics/layout.md`
- `references/topics/components-states.md`
- `references/topics/forms.md`
- If the prototype stands for a WeWeb app: `references/surfaces/app-weweb.md` too, because
  its app rules (spacing, one font, statuses, tables) apply to the prototype.
- On demand: `references/topics/copy.md`, `references/topics/tables-dense.md`.

## Rules specific to the prototype

- Use the client tokens from `DESIGN.md` as CSS custom properties, named by role (D-32).
- New project with no font yet: no Inter, Geist or Space Grotesk; propose a font with its
  reason (D16, K-13).
- `lang="fr"` on the `html` element (AC-14).
- Every field has a visible `<label for>` linked to it (FO-01, FO-39); the HTML can meet the
  programmatic link even where WeWeb cannot (FO-39).
- Real `button` and `a` elements for actions, with a `:focus-visible` style at 3:1 (AC-08, AC-06).
- Login forms use precise `autocomplete` tokens such as `username`, `current-password` and
  `one-time-code` (AC-32, M-15).
- Real, plausible French data at worst-case lengths: 9-digit amounts, long names, empty
  lists (TB-37, K-12).
- Show the states, not only the happy path: at least loading, empty, error and success on
  each data screen (ST-01).
- Images as real WebP under about 200 KB (NM-10).
- No em dash in interface copy (K-01). No gradient text.
- If the prototype stands for a WeWeb app, stay within what WeWeb can build: check
  `references/weweb-limits.md` before designing a custom dialog or toast.

## Linter

Run before delivery and fix or explain each line:

```
node <skill-dir>/scripts/lint-html.mjs <file...>
```

| Rule id | Rule |
|---|---|
| font-default | default font on a new project (D16) |
| em-dash | em dash in visible text (K-01) |
| focus-removed | outline removed with no `:focus-visible` rule (AC-06) |
| gradient-text | gradient clipped to text |
| input-unlabelled | field with no linked label (FO-01, FO-39) |
| image-not-webp | image that is not WebP (NM-10) |
| missing-lang | no `lang` on `html` (AC-14) |
| login-autocomplete-off | `autocomplete="off"` on a login form (AC-32) |
