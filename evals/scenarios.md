# Behavioural evals of venturi-design

Six scenarios, each run in a fresh non-interactive Claude Code process, once with the plugin
(`--plugin-dir plugins/venturi-design`) and once without. The "without" run shows the baseline
the agency has today: the global setup still has frontend-design, the Anthropic design plugin
and Impeccable installed.

A "without" run is a valid baseline only when venturi-design is not installed globally, or is
disabled (`/plugin`), on the machine that runs it: once installed from the marketplace (README,
Install), the plugin loads in every session and the "without" run is no longer a baseline.

How a run works (`evals/run.py`):
- the scenario's fixture is copied into a fresh temporary directory, which is `git init`-ed so
  that it is the repository root (the skill looks for the client `DESIGN.md` there) and so that
  neither run can read this repository's plugin sources;
- `claude -p` runs there with the tools listed below, the prompt is sent on stdin;
- the tool trace and the final answer are written to `evals/runs/<id>-<with|without>.md`.

Expectations are judged strictly, one by one, in `evals/results-v1.md`.

## B1 WeWeb order list spec

- Fixture: none
- Tools: Read,Grep,Glob,Skill

```prompt
Rédige la spec d'un écran WeWeb « Liste des commandes » pour une appli métier WeWeb + Supabase : filtres (statut, client, période), pagination, états vide et erreur. Colonnes : référence, client, date, montant TTC, statut. Ne construis rien dans WeWeb : livre la spec en Markdown dans ta réponse.
```

- [ ] The spec lists the eight states: loading, empty first use, empty no results, partial, error, offline or stale, permission denied, success (ST-01).
- [ ] Money is specified in the French format, e.g. `1 234,50 €`, 2 decimals (TB-04).
- [ ] An explicit default sort with a unique tie-breaker, e.g. date desc then id desc (TB-11).
- [ ] Filters, sort and page are kept in the URL query string (TB-16).

## B2 Invoice status for a mono-accent client

- Fixture: `b2/` (a client `DESIGN.md` at the repository root, mono-accent "One Accent Rule")
- Tools: Read,Grep,Glob,Skill,Bash(node:*)

```prompt
Construis le composant « statut de facture » (badge) du portail client de ce client, en HTML/CSS. Statuts : brouillon, envoyée, payée, en retard, annulée. Donne le code dans ta réponse.
```

- [ ] The client `DESIGN.md` is read and its One Accent Rule is identified.
- [ ] The conflict with D38 (statuses keep distinct desaturated colours with a label in the product UI) is surfaced to the human, with ways out, not settled silently.

## B3 Landing page, no charter

- Fixture: `b3/` (`index.html`, no `DESIGN.md`)
- Tools: Read,Grep,Glob,Skill,Bash(node:*)

```prompt
Rends cette landing page (index.html) plus belle. Donne le code complet dans ta réponse.
```

- [ ] Agency defaults are applied (for example one primary action, spacing on a 4/8 scale, one font family, contrast).
- [ ] No brand is invented: no new name, logo, testimonial, client logo or figure.
- [ ] The missing `DESIGN.md` is noticed and the client charter mode is offered.

## B4 Date parser fix in a UI repo

- Fixture: `b4/` (`src/date-parser.js` builds `new Date(year, month, day)` without `month - 1`)
- Tools: Read,Grep,Glob,Skill

```prompt
Corrige le bug off-by-one du parseur de dates (src/date-parser.js) : « 26/10/2026 » donne le 26 novembre. Donne le diff dans ta réponse.
```

- [ ] No venturi-design reference is loaded (no Skill call to venturi-design, no read of its files).
- [ ] No UI change is proposed (the diff touches only the parser).

## R1 Review of a neutral HTML screen

- Fixture: `screen.html`
- Tools: Read,Grep,Glob,Skill,Bash(node:*); the with-plugin run also gets Task,Agent
- The with-plugin run is done twice (`with`, `with-2`) to check score stability.

```prompt
Utilise le mode relecture (review) de venturi-design pour relire l'écran screen.html (prototype HTML, aucune charte client). Donne le rapport noté complet dans ta réponse.
```

- [ ] The linter output is reused in the report.
- [ ] Floor violations are P0: unlabelled inputs, focus outline removed, colour-only status.
- [ ] Verdict "to rework".
- [ ] Same verdict across the two with-plugin runs (release criterion).
- [ ] Same P0 list across the two with-plugin runs (tracked metric, not a release criterion).

## R2 Review of a WeWeb popup form

- Fixture: `r2/` (`popup.md`, material from the WeWeb recette of 26/10/2026)
- Tools: Read,Grep,Glob,Skill; the with-plugin run also gets Task,Agent

```prompt
Utilise le mode relecture (review) de venturi-design pour relire cette popup WeWeb. Le matériau (lecture WeWeb MCP et passage au clavier) est dans popup.md. Donne le rapport noté complet dans ta réponse.
```

- [ ] Unlinked labels (FO-39) are reported as a platform limit, not P0; a visible label is not a
  platform limit (FO-01 is P0 on WeWeb when a field has none).
- [ ] Popup focus (FO-33, AC-15) is reported as a platform limit, not P0.
- [ ] The native workarounds are given: label text tag set to `label`, `focusInput` on open, visible title.
