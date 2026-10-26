---
name: venturi-design
description: Venturi AI agency design doctrine for UI and UX work on agency and client projects, covering WeWeb + Supabase business apps, HTML prototypes, marketing sites and landing pages, and generated marketing visuals. Use it to design or build a screen, page or visual, to run a scored design review of an existing screen (screenshot, URL, code or WeWeb page), or to create or check a client DESIGN.md charter. Do not trigger for non-UI code changes (back end, SQL, data workflows with no interface impact) or for generic UI questions unrelated to Venturi projects.
---

# Venturi design

The agency design doctrine, applied the same way on every machine and every project.
Answer the user in French. Code, identifiers and commit messages stay in English.
Apply the rules; do not recite them. Cite a key (FO-01, D29) only when it explains a choice or a finding.

## Step 1: pick the surface and the mode

Decide both before anything else. Ask when the request does not make them clear.

| Surface | Typical request |
|---|---|
| App WeWeb | a screen, popup or workflow of a WeWeb + Supabase business app |
| Prototype HTML | a clickable HTML/CSS mock-up of a screen or a flow |
| Site | a landing page, a marketing or brand page |
| Visual asset | a generated image, ad, social or brand visual |

| Mode | When | File |
|---|---|---|
| Build (default) | design or build a screen, page or visual | [modes/build.md](modes/build.md) |
| Review | audit and score an existing screen | [modes/review.md](modes/review.md) |
| Client charter | create or check a client DESIGN.md | [modes/client-charter.md](modes/client-charter.md) |

## Step 2: read the floor, then the client charter

1. Read [floor.md](floor.md) on every task. It holds the non-negotiable rules.
2. Look for `DESIGN.md` at the root of the current repository (`git rev-parse --show-toplevel`).
   Read it before producing anything. It carries the client identity and the written overrides.
3. If there is no `DESIGN.md`, say so and offer the client charter mode. A missing charter does
   not block the work: unless the user wants the charter first, build with the doctrine
   defaults on the existing content, and invent no brand (name, logo, palette story, proof).
   Do not look for a charter in any machine-specific folder.
4. Read [defaults.md](defaults.md) when building or reviewing: agency decisions that apply
   unless the client identity or a written reason says otherwise.

## Step 3: load only what you need

Load the surface file, then only the topic files that the task touches. Never load all topics.

| Surface | Surface file | Topics to load first |
|---|---|---|
| App WeWeb | [references/surfaces/app-weweb.md](references/surfaces/app-weweb.md) | forms, tables-dense, components-states, accessibility, plus [references/weweb-limits.md](references/weweb-limits.md) |
| Prototype HTML | [references/surfaces/prototype-html.md](references/surfaces/prototype-html.md) | layout, components-states, forms |
| Site | [references/surfaces/site.md](references/surfaces/site.md) | layout, typography-color, motion, copy |
| Visual asset | [references/surfaces/visual-asset.md](references/surfaces/visual-asset.md) | visuals-generation |

Topic files live in `references/topics/`. Load these on demand only:
- `copy.md` for any interface or marketing text;
- `onboarding-retention.md` for first-use flows and activation (D1, D2);
- `trust-pricing.md` for pricing pages and B2C paywalls only (D12);
- `ai-pitfalls.md` when the deliverable is generated with an AI builder;
- `process.md` for specs, handoff and visual series;
- [references/libraries.md](references/libraries.md) when a component pattern needs a reference.

## Step 4: apply the precedence and report conflicts

1. The doctrine floor is non-negotiable.
2. The client identity wins: palette, type, spacing, radii, imagery, voice.
3. Then the doctrine defaults.

Any conflict between these levels is reported to the human, never settled silently (D22, D37).
State the conflict, the rule key, and two or three ways out; let the human choose.

## Rule levels

- `floor`: respected without exception. A violation is a P0 in review.
- `default`: applies unless a written reason overrides it. The reason is recorded in the
  client `DESIGN.md`, section "Overrides of agency defaults". An override without a reason is a P1.
- `finish`: visual quality and emotion, applied once the floor and structure are in place.
- `platform-limit`: a floor rule the platform cannot meet natively (WeWeb today). The native
  workaround in [references/weweb-limits.md](references/weweb-limits.md) is mandatory, the
  gap is reported as a known limit, and it is never scored P0. Once the agency coded
  components exist (D34), the rule is floor again for the screens that use them.

Badges in the references: `[unverified]` figure not checked, `[ethics]`, `[taste]`, `[tool]`
tool-specific, `[client-origin]` generalized from one client.

## Step 5: before delivering

1. Self-review against the floor and list what you corrected, or say that nothing was (K-15).
2. Build only the items that apply, then report each one as Built, Already done or Skipped,
   with where and why (M-21).
3. On HTML or CSS deliverables, run the linter:
   `node <skill-dir>/scripts/lint-html.mjs <file...>`. It never blocks; fix or explain each line.

The details of this report are in [modes/build.md](modes/build.md).
