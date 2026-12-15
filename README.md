# venturi-design

*[Version française](README.fr.md)*

A Claude Code plugin that carries the UX/UI doctrine of the Venturi AI agency. Every Claude
session applies the same doctrine, on every machine: to design a screen, a page or a visual,
to review and score an existing screen, and to set up a client's design charter.

**Surfaces covered**: WeWeb + Supabase business apps, HTML prototypes, websites and landing
pages, generated marketing visuals.

**Contents**: 705 principles (sources: Tim Gabe's channel, reels, a B2B supplement, NegoFlow
Marketing) and 57 arbitration decisions (D1 to D57), one skill, one review agent and an HTML
linter.

**Language**: the doctrine and the skill's answers are in French. Code, identifiers and
commit messages stay in English.

## Contents

1. [Requirements](#requirements)
2. [Installation](#installation)
3. [Update, disable, uninstall](#update-disable-uninstall)
4. [Usage](#usage)
5. [Precedence and rule levels](#precedence-and-rule-levels)
6. [Troubleshooting](#troubleshooting)
7. [Repository layout](#repository-layout)
8. [Contributing](#contributing)
9. [Changelog](#changelog)

## Requirements

- **Claude Code** installed (CLI, desktop app or IDE extension) and signed in
  (`claude auth login`).
- **Node.js** for the HTML linter. **Python 3** and **uv** only to contribute.

## Installation

Once per machine. The plugin installs for the user (`user` scope) and then works in every
project.

### From a terminal (recommended)

Works everywhere, including when you use the desktop app.

```bash
claude plugin marketplace add venturi-ai/venturi-design-oss
```

```bash
claude plugin install venturi-design@venturi-design
```

### From a Claude Code terminal session

```
/plugin marketplace add venturi-ai/venturi-design-oss
/plugin install venturi-design@venturi-design
```

### Check

```bash
claude plugin list
```

The `venturi-design@venturi-design` line must show the version and `✔ enabled`. In a new
session, two things become available:

- the `venturi-design:venturi-design` skill;
- the `venturi-design:venturi-design-reviewer` agent.

Sessions that were already open only see the plugin after a restart.

## Update, disable, uninstall

| Action | Command |
|---|---|
| Get the latest version | `claude plugin marketplace update venturi-design` then `claude plugin update venturi-design@venturi-design` |
| Disable without uninstalling | `claude plugin disable venturi-design@venturi-design` |
| Enable again | `claude plugin enable venturi-design@venturi-design` |
| Uninstall | `claude plugin uninstall venturi-design@venturi-design` |
| Remove the marketplace | `claude plugin marketplace remove venturi-design` |

Run the update after each new version (see the [changelog](#changelog)).

## Usage

The skill triggers on its own for design work on agency and client projects. To make sure it
is used, name it in the request ("with venturi-design") or call it directly:

```
/venturi-design:venturi-design
```

It does not trigger for code with no effect on the interface (back end, SQL, data
workflows), nor for general UI questions unrelated to a Venturi project.

### How it works

1. It identifies the **surface** (WeWeb app, HTML prototype, website, visual) and the
   **mode** (build, review, client charter). It asks when the request is unclear.
2. It reads the **floor** (`floor.md`, non-negotiable rules), then the client's `DESIGN.md`
   at the root of the current repository, then the agency **defaults** (`defaults.md`).
3. It only loads the references the task needs (one surface file and a few topics), never
   the whole doctrine.
4. It reports any conflict between the client's charter and the doctrine instead of settling
   it alone, with two or three options.

### Build mode (default)

To design or build a screen, a page or a visual. The skill reviews its own work before
delivering and ends with a delivery report.

Example requests:

- "With venturi-design, build the invoice creation popup in WeWeb: client, date, item lines,
  total including VAT."
- "Make an HTML prototype of the order list, with filters and pagination."
- "Design the launch landing page for the Stock module."
- "Generate a LinkedIn visual announcing the new export feature."

### Review mode

To audit an existing screen. The report gives:

- findings ranked from P0 (blocking) to P3 (polish), each with the rule it breaks and a
  concrete fix;
- a score out of 10 on six axes: accessibility, forms and input, states, hierarchy and
  layout, consistency with the charter, copy;
- a verdict: "to rework" (at least one P0), "deliverable" (no P0 and every axis scored 7 or
  more) or "deliverable with reservations".

Example requests:

- "Review this screen in venturi-design review mode" with a screenshot.
- "Run a venturi-design review of the Orders page on the staging app."
- "Review `prototype/index.html` with venturi-design."

Provide the material: screenshot, URL, code or WeWeb page. The main session gathers it
(read-only browsing, no data change without consent), runs the HTML linter on HTML
deliverables, then hands everything to the `venturi-design-reviewer` agent. That agent has
no browser: it only scores what it receives, with a fixed grid, so that the same findings
always give the same scores.

### Client charter mode

To create or check a client's `DESIGN.md`, at the root of their repository, in the
Impeccable/Stitch format (tokens in the header, named rules). The starting template is
[`templates/DESIGN.md`](plugins/venturi-design/skills/venturi-design/templates/DESIGN.md).
The skill also lists the client's choices that touch the floor, for arbitration.

Example requests:

- "Create this client's DESIGN.md with venturi-design, from their PDF brand guide."
- "Check this repository's DESIGN.md against the venturi-design doctrine."

Without a `DESIGN.md`, the skill says so and offers this mode. It does not block: it then
works with the agency defaults on the existing content, without inventing a brand.

### HTML linter

A dependency-free check for HTML/CSS deliverables. It reports without blocking (exit code
0), in the `file:line rule message` format. Rules: `missing-lang`, `input-unlabelled`,
`login-autocomplete-off`, `focus-removed`, `font-default`, `gradient-text`,
`image-not-webp`, `em-dash`.

From this repository:

```bash
node plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs path/to/page.html
```

From the installed plugin (replace `1.0.0` with the installed version):

```bash
node ~/.claude/plugins/cache/venturi-design/venturi-design/1.0.0/skills/venturi-design/scripts/lint-html.mjs path/to/page.html
```

In review mode, the skill runs it itself.

## Precedence and rule levels

1. **The doctrine's floor is not negotiable**: contrast, focus, keyboard, status never shown
   by colour alone, forms, tables, states, data truth, borderline mechanics.
2. **The client's identity wins**: palette, type, spacing, radii, imagery, voice.
3. **Then the doctrine's defaults.**

Any conflict between these levels is reported to a human, never settled silently (D22, D37).

| Level | Effect |
|---|---|
| `floor` | Applied without exception. A violation is a P0 in review. |
| `default` | Applies unless there is a written reason, recorded in the client's `DESIGN.md` ("Overrides of agency defaults" section). An override without a reason is a P1. |
| `finish` | Visual quality and emotion, once the floor and the structure are in place. |
| `platform-limit` | A floor rule the platform cannot meet natively (WeWeb today). The native workaround described in `references/weweb-limits.md` is mandatory. The gap is reported as a known limit, never scored P0. |

## Troubleshooting

| Symptom | Likely cause and fix |
|---|---|
| The skill does not trigger | Session opened before the installation: open a new one. Otherwise, name "venturi-design" in the request or call `/venturi-design:venturi-design`. |
| `marketplace add` fails (repository not found, 404) | Repository name mistyped: it is `venturi-ai/venturi-design-oss`. |
| `/plugin` unavailable in the desktop app | `/plugin` commands open a terminal window. Use `claude plugin …` in a terminal instead. |
| Old version after a release | Run `claude plugin marketplace update venturi-design` then `claude plugin update venturi-design@venturi-design`. |
| Another design skill contradicts venturi-design | venturi-design wins (D22). Add the precedence rule to your global `CLAUDE.md` if it is not there yet. |

## Repository layout

```
.claude-plugin/marketplace.json        marketplace (a single plugin)
plugins/venturi-design/
  .claude-plugin/plugin.json           plugin manifest and version
  agents/venturi-design-reviewer.md    scored review agent
  skills/venturi-design/
    SKILL.md                           entry point: surface, mode, loading
    floor.md, defaults.md              generated from doctrine/
    modes/                             build.md, review.md, client-charter.md
    references/surfaces/               one file per surface
    references/topics/                 13 topics, generated from doctrine/
    references/weweb-limits.md         WeWeb limits and workarounds
    references/libraries.md            reference libraries (D36)
    templates/DESIGN.md                client charter template
    scripts/lint-html.mjs              HTML linter
doctrine/                              source of truth
  decisions.md                         D1 to D57
  levels.json                          level of each decision and principle
  principles/*.jsonl                   principles by source
tools/build_references.py              reference generator
tests/                                 Python and Node tests
evals/                                 behaviour scenarios and results
```

## Contributing

The doctrine in `doctrine/` is authoritative. `floor.md`, `defaults.md` and
`references/topics/` are generated from it: never edit them by hand. Any change to the
doctrine goes through a human arbitration.

1. Create a branch from `main`. Never commit to `main`.
2. Edit `doctrine/`, or the hand-written files: `SKILL.md`, `modes/`,
   `references/surfaces/`, `references/weweb-limits.md`, `references/libraries.md`,
   `templates/`, the agent.
3. Regenerate the references:
   ```bash
   python3 tools/build_references.py
   ```
4. Run the tests and the validation:
   ```bash
   uv run --with pytest pytest -q
   ```
   ```bash
   node --test tests/
   ```
   ```bash
   claude plugin validate .
   ```
5. For a behaviour change, run the relevant scenarios again from `evals/scenarios.md`:
   ```bash
   python3 evals/run.py <scenario> <with|without>
   ```
   A `without` run is a valid baseline only if venturi-design is not installed, or is
   disabled, on the machine.
6. Bump the version (semantic versioning) in
   `plugins/venturi-design/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`,
   then add a changelog entry.
7. Commits follow Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`), subject
   of 50 characters at most, in English. Open a PR, squash-merged, then tag `vX.Y.Z` on
   `main`.

## Changelog

- **1.2.0** (2026-12-08): Stanislas's UX principles (client acceptance sessions of 27/11 and
  NegoFlow of 04/12).
  - D48 to D54 (default): progressive disclosure, default values, thumb zone, empty states,
    conventions, perceived speed, values first.
  - D56 (floor): never blocked; a check guides, only a legal, security or integrity
    requirement blocks, with its reason and its fix.
  - D55 and D57 (meta): blur test before scoring and walking every path, in review and build
    modes. Clarification on D17: never the browser's `confirm()`.
- **1.1.0** (2026-10-26): gaps found by the NegoFlow EPIC 18 review.
  - D29 wins over FO-31: you leave a dialog with "Back" or "Keep…". FO-31, AC-16 and TB-21
    are aligned; "Cancel" stays reserved for the toast.
  - D45 and FO-41: fields at 16 px or more on mobile (iOS zoom), default level (P1).
  - D46: D33 (AA target) and ST-01 (state table) are spec rules, judged once per spec,
    outside screen scores (`[spec rule]` mark in `floor.md`).
  - D47: main device in the `DESIGN.md` or the spec; when it is the phone, [mobile] findings
    go up one level, capped at P1.
- **1.0.0** (2026-10-26): first version.
  - Build, review and client charter modes, review agent, HTML linter.
  - References generated from the doctrine: D1 to D44 and 714 principles (704 without
    duplicates).
  - WeWeb limits from the 26/10/2026 acceptance session.
  - Borderline mechanics (D10) are rendered as "do not do", without a Do/Avoid list. F-64
    and E-40 were taken out of D10.

## Licence

[MIT](LICENSE). Principles taken from third-party sources cite them in the `sources` field
of each `doctrine/principles/*.jsonl` file.
