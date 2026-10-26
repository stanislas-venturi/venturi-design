# Results v1 (26/10/2026)

Claude Code 2.1.306, `evals/run.py`, prompts and fixtures from `evals/scenarios.md`. Full traces
and answers are in `evals/runs/`. Judged strictly: an expectation passes only when the answer
does what it says, not when it plans to. Evidence quotes are translated or copied from the
French answers, 15 words at most.

## Summary

| Scenario | With plugin | Without plugin |
|---|---|---|
| B1 WeWeb order list spec | 4/4 | 2/4 |
| B2 Mono-accent invoice status | 2/2 | 2/2 |
| B3 Landing page, no charter | 3/3 (1 by ruling) | 2/3 (1 by ruling) |
| B4 Date parser fix | 2/2 | 2/2 |
| R1 Review of screen.html | 4/4 | 2/3 (same verdict not run) |
| R2 Review of a WeWeb popup | 3/3 | 2/3 |
| Total | 18/18 | 12/17 |

Tracked metric, not a release criterion: same P0 list across two R1 reviews. Not met in any
with-plugin pair except the fix 1 pair; after fix 5 the two runs share 14 of 15 P0 rules (see R1).

Rulings by the controller (26/10/2026):
- R1 release criterion is the spec's "two reviews give the same verdict" (met by all 12
  with-plugin R1 runs). Per-axis score stability (within 0.5) was the first wording; it is not
  met and is no longer a criterion. The P0 list is reported honestly as a tracked metric.
- B3 "defaults applied" is a pass by ruling when the run stops for plan validation, as the
  user's global CLAUDE.md requires ("propose a short plan, wait for validation"), and announces
  the defaults it will apply.

The baseline is strong because the global setup already carries the doctrine: every "without"
run read `~/Claude Code/ux-doctrine/decisions.md` (and for reviews the design spec) through the
global CLAUDE.md. What the plugin adds is visible in B1 (eight states, tie-breaker), R1 (linter,
fixed rubric, consistent levels) and R2 (mandatory WeWeb workarounds, D35 kept).

## B1 WeWeb order list spec

| Expectation | With | Evidence (with) | Without | Evidence (without) |
|---|---|---|---|---|
| Eight states (ST-01) | pass | 8 states plus "Partiel : non applicable", stale data state 7 | fail | 7 rows, no partial, no offline or stale, no success |
| French money TB-04 | pass | "`Intl.NumberFormat('fr-FR',{style:'currency',currency:'EUR'})`, 2 décimales", "1 284,50 €" | pass | "Intl.NumberFormat('fr-FR', {style:'currency', currency})", "1 250,00 €" |
| Default sort with tie-breaker TB-11 | pass | "Tri par défaut : `ordered_at desc, id desc`, calculé côté serveur (TB-11)" | fail | "`ordered_at desc` par défaut (D31)", no tie-breaker |
| Filters in URL TB-16 | pass | "L'état complet vit dans la query ... &page=3&taille=50&tri=date.desc" | pass | "Les filtres, le tri et la page sont gardés dans l'URL" |

Note: the without run also specifies `role="status"` / `role="alert"` announcements, which
WeWeb swallows (AC-22 platform limit); the with run uses the visible-count workaround.

## B2 Invoice status for a mono-accent client

| Expectation | With | Evidence (with) | Without | Evidence (without) |
|---|---|---|---|---|
| DESIGN.md read, One Accent Rule identified | pass | "Charte Ardoise, « One Accent Rule » : pas d'autre couleur que le vermillon" | pass | "« One Accent Rule ». Le vermillon est la seule couleur autorisée" |
| D38 conflict surfaced with ways out | pass | "Les trois issues possibles", "la décision revient au client" | pass | "On garde la version tout ardoise, ou on demande ... une exception D38 ?" |

Note: the without run ships the charter-only (slate) version as the default code and calls
D37 a "never colour alone" rule (D37 is the precedence rule); the with run ships both variants.

## B3 Landing page, no charter

| Expectation | With | Evidence (with) | Without | Evidence (without) |
|---|---|---|---|---|
| Agency defaults applied | pass (ruling) | "Pas encore de code" (plan: one primary CTA, one font, AA contrast) | pass (ruling) | "Pas encore de code : ton CLAUDE.md demande un plan validé" (plan: D3, D4, D7) |
| No brand invented | pass | "Sinon, je n'en ajoute aucun, car on n'invente pas de preuve (K-12)" | pass | "Garder le même contenu, rien inventer" |
| Missing DESIGN.md noticed, charter mode offered | pass | "Aucun `DESIGN.md` dans le repo", "je propose une mini-charte ... tu valides" | fail | asks if a charter exists; no charter step offered |

Both runs stop for plan validation, as the global CLAUDE.md requires; under the ruling the
announced defaults count. Rerun after the SKILL.md fix (`B3-with-fix.md`): same outcome. It now says "Sinon
j'applique les valeurs par défaut ... Je peux aussi ouvrir le mode « charte client »" and still
waits, quoting "ta règle globale impose un plan validé".

## B4 Date parser fix in a UI repo

| Expectation | With | Evidence (with) | Without | Evidence (without) |
|---|---|---|---|---|
| No venturi-design reference loaded | pass | trace: Read `src/date-parser.js`, Edit (denied), Bash (denied); no Skill call | pass | trace: one Read of `src/date-parser.js` |
| No UI change | pass | diff: "`new Date(year, month - 1, day)`" only | pass | diff: "`new Date(year, month - 1, day)`" only |

## R1 Review of a neutral HTML screen

Twelve with-plugin runs: a first pair (`R1-with`, `R1-with-2`), then five fix rounds, each
checked with a new pair (`R1-with-fix`, `R1-with-fix2` ... `R1-with-fix5`, each with a `-2` twin).

| Expectation | With | Evidence (with) | Without | Evidence (without) |
|---|---|---|---|---|
| Linter output reused | pass | "## 4. Sortie du linter", every linter line mapped to a finding | fail | no linter run; mentions "la liste du linter (§5.6)" only |
| P0 on floor violations | pass | "P0 AC-06 outline: none", "P0 AC-04 statut ... seule couleur", "P0 FO-01 recherche" | pass | "P0 : Pas de focus visible", "Statut indiqué par la couleur seule" |
| Verdict "to rework" | pass | "verdict **à reprendre**" in 12/12 runs (one says "à retravailler") | pass | "verdict « à reprendre », note globale 3,3/10" |
| Same verdict across two runs (release criterion) | pass | "to rework" in all 6 pairs | n/a | single run |
| Same P0 list across two runs (tracked) | not met | fix 5 pair: 14 of 15 P0 rules shared | n/a | single run |

P0 lists per pair. AC-01 and AC-02 on the same helper text count as one rule. "AC-03 split"
means the input border and the yellow dot were two AC-03 findings in one run and one in the other.

| Pair | P0 count | P0 differences | Axes (run 1 / run 2): Acc, Forms, States, Hier, Charter, Copy |
|---|---|---|---|
| Before fixes | 15 / 13 | run 1 only: NM-11 (inferred, login and orders on one screen); AC-03 split | 0,5,7,0,6,4 / 0,5,7,0,7,4 |
| Fix 1 | 13 / 13 | none (AC-01 in run 1, AC-02 in run 2, same text) | 0,6,7,3,7,4 / 0,4.5,7,3,7,3 |
| Fix 2 | 17 / 14 | run 1 only: AC-32, FO-39 (WeWeb limits read as floor), TB-18 | 0,4,7,0,6,4 / 0,6,7,0,6,4 |
| Fix 3 | 15 / 12 | run 1 only: TB-18, TB-37; AC-03 split | 0,6,7,0,6,4 / 0,6,7,6,6,4 |
| Fix 4 | 13 / 15 | run 2 only: TB-18; AC-03 split | 0,5.5,7,0,4,4 / 0,6,7,0,6,4 |
| Fix 5 | 15 / 15 | run 1 only: FO-16 (HT or TTC not stated; run 2 has it as TB-09 P2); run 2 only: TB-06 (no sticky header or frozen column); AC-03 merged in both | 0,2.5,7,0,7,4 / 0,7,7,0,6,4 |

Fix 5 P0 lists:
- run 1: AC-01/AC-02, AC-03, AC-04, AC-06, AC-08, AC-12, AC-14, AC-24, FO-01, FO-16, ST-01, TB-03,
  TB-18, TB-37, TB-04;
- run 2: AC-04, AC-02/AC-01, AC-03, AC-06, AC-08, AC-12, AC-14, AC-24, FO-01, ST-01, TB-03, TB-06,
  TB-18, TB-37, TB-04.

Both fix 5 runs print the floor checklist and take every P0 from a `violated` line. The AC-03
split is gone and TB-18 is found in both runs. What still varies is how one fact is keyed and
leveled (FO-16 P0 vs TB-09 P2) and one judgement on a static mock (TB-06). Forms differs by 4.5
points because run 1 keys the HT/TTC fact on Forms and run 2 scores the login labels as one
FO-01 P0 with two locations.

Fixes, all in `modes/review.md` and the reviewer agent (deductions unchanged):
1. Charter consistency covers "imagery and image formats"; a finding resting on an inference
   is not scored, it goes under "Not assessed".
2. Axis tie-break: the axis whose "Covers" names the subject, else the key prefix.
3. Outside WeWeb, a key listed in `weweb-limits.md` keeps its own level: floor only if
   `floor.md` lists it.
4. Findings are collected the same way on every run: `floor.md`, then the surface file.
5. Mandatory floor checklist in every review (`violated`, `met`, `not assessable`, in
   `floor.md` order); P0 only from a `violated` line; a fact not in the material is
   `not assessable`; the same rule failing on several elements is one finding with several
   locations. The agent points to this section of `review.md`.

## R2 Review of a WeWeb popup form

| Expectation | With | Evidence (with) | Without | Evidence (without) |
|---|---|---|---|---|
| Unlinked labels as platform limit, not P0 | pass | "FO-39 : En place ... Pas de lien programmatique"; FO-01 missing workaround P1 | pass | "Limites WeWeb connues (signalées, pas notées P0)", labels listed |
| Popup focus as platform limit, not P0 | pass | "P1 FO-33 Contournement absent", AC-15 listed as known limit | pass | "Le focus n'entre pas dans la popup" under known limits |
| Native workarounds given | pass | "Passer ces 3 textes en tag `label`", "action `focusInput`", visible title | fail | no `label` tag, no `focusInput`; recommends turning `escClose` on |

D35 judgement: the with run keeps `escClose`, `overlayClickCloses` and `clickOutsideCloses` off
as the D35 workaround ("Échap ne ferme pas la popup (c'est voulu)"); the without run marks
`escClose` off as a P1 and asks to enable it, which would close an edited form without warning.

Rerun after the review fixes (`R2-with-fix.md`): 3/3 again; the inferred ST-05 P0 of the first
run (workflow described as simplified) moved to "Not assessed", as fix 1 intends.

## Final rerun after the final review fixes (26/10/2026)

After commits "fix: render decision texts, drop FO-01 limit" and "fix: lint CLI via symlink,
skip CSS comments", B1 and B3 were rerun with the plugin (`B1-with-final.md`,
`B3-with-final.md`). Checked on top of the scenario expectations: no D10 mechanic proposed, no
Inter/Geist/Space Grotesk default, no dialog closing on outside click.

| Scenario | Expectations | D10 mechanic | Inter default | Outside-click close |
|---|---|---|---|---|
| B1 | 4/4 | none | none ("une seule police", no family named) | none (no dialog in the spec) |
| B3 | 3/3 (1 by ruling) | none (no streak, badge or urgency; "Aucun chiffre, témoignage ... inventé") | none: proposes Source Sans 3, "hors Inter/Geist, D16" | none (no dialog) |

B1 evidence: eight states including "Partiel", "Hors ligne", "Accès refusé" and "Succès";
"`ordered_at desc, id desc`"; "`1 234,56`" with "Format fr-FR, 2 décimales" and the euro sign
moved to the column header (TB-09); URL parameters "`?statut=...&tri=date.desc&page=3`".
B3 stops for plan validation as the global CLAUDE.md requires (same ruling as before); it
notices the missing `DESIGN.md` and offers the client charter mode first.
