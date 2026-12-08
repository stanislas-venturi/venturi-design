# Mode: review

Audit an existing screen and produce a scored report. The grid and the rubric are fixed, so
the same findings always give the same scores and the same verdict.

## Who does what

- The main session gathers the material: screenshots, page text and structure, code, or the
  WeWeb page read through the WeWeb MCP. Include the surface, the client `DESIGN.md` if any,
  the spec if any, the primary device (see below) and the linter output for HTML deliverables.
- The main session then calls the `venturi-design-reviewer` agent with that material and with
  the absolute path of the venturi-design skill directory (shown as "Base directory for this
  skill" when the skill loads). The reviewer resolves every skill file from that path. It has
  no browser tools; it works only from what it receives.
- The main session relays the report to the user, in French.

## Recette rules for the main session

These rules hold on every machine, whoever runs the review.
1. Before navigating, check which browser is connected and which account is logged in. Say
   which one you use.
2. Read only. Look, read the page, take screenshots.
3. No click or input that changes data without the user's explicit consent, action by action.
   A click that only reads (open a panel, change a tab) is fine; check what a button does first.
4. Prefer a test or staging environment to production whenever both exist.
5. If something is changed by mistake, stop, check what the action did, and tell the user.

## Axes

Six axes, each scored out of 10:

| Axis | Covers |
|---|---|
| Accessibility | contrast, focus, keyboard, names, headings, live regions |
| Forms and input | labels, errors, validation timing, input kept, submit behavior |
| States | loading, empty, no results, error, partial, offline, permission, success |
| Hierarchy and layout | primary action, spacing scale, grouping, density, responsive |
| Charter consistency | client tokens, type, radii, imagery and image formats, voice, written overrides |
| Copy | action lexicon, error wording, French formats, no filler |

## Severity

| Level | Meaning |
|---|---|
| P0 | a floor rule is violated |
| P1 | a default is broken with no written reason in the client `DESIGN.md` |
| P2 | a finish or quality rule is missed |
| P3 | polish |

How to level a principle that is not on the floor:
- a principle that carries a decision of level `default` (its line has a "Decision: D..." part,
  possibly followed by a "When in conflict" tiebreak or the WeWeb mark, and that decision is in
  `defaults.md`) counts as a default: P1 when broken with no written reason in the client
  `DESIGN.md`;
- a principle that also carries a `floor` decision is P0 only when the miss breaks that
  decision itself (for example an edited form closed on outside click, D35);
- any other non-floor principle is P2 when the miss affects use or quality, P3 when it is
  polish only.

A `platform-limit` rule is never P0. If the native workaround from `references/weweb-limits.md`
is in place, list it as a known limit with no deduction. If the workaround is missing, the
finding is P1. Once the agency coded components exist (D34) on the screen, the rule is floor
again and a violation is P0.

On a surface other than WeWeb, a key listed in `references/weweb-limits.md` keeps its own
level: it is floor, and P0, only if `floor.md` lists it; otherwise level it as above.

### Primary device

The client `DESIGN.md` or the spec names the primary device: phone, desktop or both. When it
is the phone:
- the main session gathers the material at 390 px first, then checks at 360 px;
- mark [mobile] every finding seen only at mobile width, or tied to touch, the on-screen
  keyboard or a mobile browser;
- raise each [mobile] finding by one level, capped at P1: P3 becomes P2, P2 becomes P1. A P1
  stays P1 and a P0 stays P0: only a floor violation is a P0.

When neither file names the primary device, no level is raised and the report says so.

## Floor checklist

Every review output carries a floor checklist, built before any finding is written:
- every rule of `floor.md` (decisions and principles) gets its key and one verdict: `violated`,
  `met` or `not assessable`. Two forms are valid: one line per rule in `floor.md` order, or
  one line per verdict listing its keys in `floor.md` order;
- each `violated` key names the finding that reports it, by its row number in the findings
  table (F1 is the first row), for example "violated: AC-06 (F1), D35 (F3)";
- a fact that is not visible in the material is `not assessable`, never `violated`;
- a rule marked `[spec rule: ...]` in `floor.md` (D33, ST-01) is judged on the spec, not on
  each screen. It gets no line in a screen's checklist; its verdict goes in the "Spec rules"
  part of the report (see below);
- rules that cannot apply to this deliverable (no dialog, no table, no toast) are not given a
  line; list their keys on one closing line "Not applicable: ...".

A P0 finding may only come from a `violated` line of the checklist. Then go through the surface
file the same way, and only then add the other findings.

## Spec rules

A spec rule is fixed once, in the spec, so it is judged once:
- `violated` when the spec in the material misses it (no WCAG 2.2 AA target, no state table
  for a data screen), `met` when the spec has it, `not assessable` when no spec was sent;
- a violated spec rule is one P0 on the spec, listed in the "Spec rules" part with the text to
  add to the spec. It is not deducted from any axis and does not change a screen's verdict;
- a review of several screens of one spec reports each spec rule once, not once per screen.

A state missing on the screen itself is still judged on the screen, through the state rules
(for example ST-02, ST-13, TB-26).

## Blur test

Before scoring, blur the screenshot (or squint at it) and write two facts in the report: where
the eye lands first, and how many reading levels the screen has. When the eye lands on a label,
a link or decoration instead of the key value or the primary action, or when levels blur into
one, that is a finding on the Hierarchy and layout axis (D54), even when every heuristic is met.
Then walk the user paths the material allows (first time, nominal case, errors, permission
refused, interruption) and list the paths the material does not show under "Not assessed".

## Findings

Each finding gives, on one entry:
- the severity and the axis;
- what is wrong and where (element, screen region, file and line);
- the principle key or decision number it breaks (for example AC-06, D35);
- a concrete fix for the target: the WeWeb setting, workflow or element to change, or the CSS.

One cause, one finding. Do not split a single cause into several findings to weigh it more,
and do not merge different causes into one. The same rule failing on several elements is one
finding with several locations (for example two borders below 3:1, AC-03).

Score only what the material shows. A finding that rests on an inference about intent or about
behaviour that is not in the material (a workflow described as simplified, a guessed user path)
is not scored: list it under "Not assessed" with what would confirm it.

## Scoring rubric

Each axis starts at 10. For each finding on that axis:

| Severity | Deduction |
|---|---|
| P0 | -3 |
| P1 | -2 |
| P2 | -1 |
| P3 | -0.5 |

An axis never goes below 0. A finding counts on one axis only: the one whose "Covers" column names
its subject. When no axis or several axes name it, use the key prefix: AC Accessibility,
FO Forms and input, ST States, any other key Hierarchy and layout.

An axis with no usable material (for example Forms and input on a screen with no field) is
scored "n/a", not 10. It is left out of the verdict's check that every axis is at 7 or more.

## Verdict

- Any P0 on any axis: "to rework".
- No P0 and every scored axis at 7 or more: "shippable".
- Otherwise: "shippable with reservations".

When 3 or more axes are "n/a", write "provisional" after the label: the material was too
thin for a firm verdict, and the report says what to send to complete it.

## Report layout

1. Verdict and the six axis scores, as a table: axis, score, number of findings. When there
   is no client `DESIGN.md`, say so; the Charter consistency axis is then judged against the
   floor and defaults only. Name the primary device, or say that it is not stated.
2. Findings ordered by severity, then by axis, as a table:
   `| Severity | Axis | Key | Location | Issue | Fix |`
3. Floor checklist (see above).
4. Spec rules: D33 and ST-01, each with its verdict and, when violated, the text to add to the
   spec. Once per review, outside the axis scores.
5. Known platform limits, with the workaround in place or missing.
6. Linter output reused, for HTML deliverables.
7. Conflicts between the client charter and the floor, for the human to settle (D37).
8. Not assessed: rules that could not be judged from the material, and what to send to judge them.
