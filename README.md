# venturi-design

Agency UX/UI doctrine plugin for Claude Code (Venturi AI). It gives every Claude session one
design doctrine, applied the same way on every machine: when building a screen, page or
visual, when reviewing and scoring an existing screen, and when setting up a client charter.

Covered surfaces: WeWeb + Supabase business apps, HTML prototypes, marketing sites and
landing pages, generated marketing visuals.

## Install

In Claude Code, on each machine:

```
/plugin marketplace add venturi-ai/venturi-design
/plugin install venturi-design@venturi-design
```

Check with `/plugin` that `venturi-design` is installed; the skill `venturi-design` and the
agent `venturi-design-reviewer` then become available.

## Update

```
/plugin marketplace update venturi-design
```

Background auto-update of a private marketplace needs a GitHub token on the machine. Without
one, run the command above to fetch a new version.

## Team access

The repository is private and owned by the `venturi-ai` GitHub user. Each team member installs
with their own GitHub account, which needs a collaborator invitation to the repository. Ask
Stanislas for the invitation, accept it, then run the install commands.

## Usage

The skill triggers on design work for agency and client projects. To make sure it is used,
name it in the request ("avec venturi-design") or invoke `/venturi-design:venturi-design`.

Three modes:

| Mode | What it does |
|---|---|
| Build (default) | Designs or builds a WeWeb screen, an HTML prototype, a site page or a visual. Reads the floor and the client `DESIGN.md`, loads only the references it needs, self-reviews before delivery and ends with a delivery report. |
| Review | Audits an existing screen and returns a scored report: findings P0 to P3 with the rule they break and a concrete fix, a score out of 10 on six axes, and a verdict (to rework, shippable with reservations, shippable). |
| Client charter | Creates or checks the client `DESIGN.md` at the repository root, in the Impeccable/Stitch format, and lists the client choices that touch the floor. |

### Calling a review

Ask for it in plain words, for example "Relis cet écran en mode relecture venturi-design",
and give the material: a screenshot, a URL, the code, or the WeWeb page. The main session
gathers the material (browsing stays in the main session, read-only), runs the HTML linter on
HTML deliverables, then hands everything to the `venturi-design-reviewer` agent. The agent
has no browser tools; it scores from what it receives with a fixed rubric, so the same
findings always give the same scores.

The HTML linter can also be run by hand:

```
node plugins/venturi-design/skills/venturi-design/scripts/lint-html.mjs <file...>
```

## Precedence

1. The doctrine floor is non-negotiable.
2. The client identity wins: palette, type, spacing, radii, imagery, voice.
3. Then the doctrine defaults.

Any conflict between these levels is reported to the human, never settled silently (D22,
D37). A default can be overridden with a written reason, recorded in the client `DESIGN.md`.

## Contributing

The doctrine in `doctrine/` is the source of truth: `decisions.md`, `levels.json` and
`principles/*.jsonl`. The files `floor.md`, `defaults.md` and `references/topics/` in the
skill are generated from it: never edit them by hand.

1. Create a branch from `main`; never commit on `main`.
2. Edit `doctrine/`, or the hand-written skill files (`SKILL.md`, `modes/`,
   `references/surfaces/`, `references/weweb-limits.md`, `references/libraries.md`,
   `templates/`, the agent).
3. Regenerate the references: `python3 tools/build_references.py`.
4. Run both test suites:
   ```
   uv run --with pytest pytest -q
   node --test tests/
   ```
5. For a change of behaviour, rerun the relevant scenarios of `evals/scenarios.md` with
   `python3 evals/run.py <scenario> <with|without>`. A `without` run is a valid baseline only
   when venturi-design is not installed globally, or is disabled in `/plugin`, on that machine.
6. Bump the version in `plugins/venturi-design/.claude-plugin/plugin.json` and
   `.claude-plugin/marketplace.json` (semantic versioning) and add a changelog entry below.
7. Commit with Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`), subject of
   50 characters or less, in English. Open a pull request; it is squash-merged.

## Changelog

- 1.0.0: first version. Build, review and client charter modes, the reviewer agent, the HTML
  linter, references generated from the doctrine (D1 to D44 and 714 principles,
  704 once the 10 duplicates are set aside), WeWeb limits
  from the recette of 26/10/2026.
