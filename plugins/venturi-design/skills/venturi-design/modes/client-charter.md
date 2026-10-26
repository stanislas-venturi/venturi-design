# Mode: client charter

Create or check the `DESIGN.md` of a client, at the root of the client repository, in the
Impeccable/Stitch format (D43): tokens in the frontmatter, then prose sections with named rules.

## Sources, in this order

1. The existing charter: brand guide, BRAND.md, style guide, live site, Figma exports.
2. Screenshots of the client's product or site.
3. Questions to the client or the project lead when a value is missing. Ask; never invent a
   token. Mark any inferred value as inferred until someone confirms it.

## Creating a DESIGN.md

1. Copy `templates/DESIGN.md` to the repo root and fill every placeholder.
2. Frontmatter tokens: colors, typography, rounded, spacing, components. Use real values with
   units, and reference tokens inside components (`{colors.primary}`).
3. Write the prose sections: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes,
   Components, Do's and Don'ts. Each section ends with its named rules: one bold name, one
   rule, and the reason behind it.
4. Fill "Overrides of agency defaults": every agency default the client identity replaces,
   with its decision number or principle key and the written reason. A default overridden
   without a reason is a P1 in review.
5. Fill "Floor conflicts" (see below), then show them to the human.
6. If the project uses Impeccable, also write the sidecar `.impeccable/design.json` with the
   same tokens. Keep both files identical in substance (NM-15).

## Checking an existing DESIGN.md

- Every token used by the deliverables exists in the frontmatter, with a unit.
- Every named rule has a reason.
- The Overview names the primary device (phone, desktop or both).
- Every override of a default names the default and its reason.
- No client rule silently overrides the floor; each one is listed under "Floor conflicts".
- Contrast of each text and surface pair reaches 4.5:1, and 3:1 for controls (AC-01, AC-03).
- If the charter is copied in several repos, the copies are identical (NM-15).

## Floor conflicts

The client identity wins on palette, type, spacing, radii, imagery and voice, but never on
the floor (D37). When a charter choice touches the floor, do not settle it: list it, explain
the floor rule, propose two or three ways out, and let the human decide.

Typical conflicts:
- A mono-accent palette that forbids any second color, against product statuses that need
  distinct desaturated colors with a label (D38). Common way out: the mono-accent rules
  marketing and visuals; the product UI keeps a status palette.
- A pale brand color used for text or borders below 4.5:1 or 3:1 (AC-01, AC-03).
- A brand style that removes focus rings (AC-06).
- Placeholder-only fields in the brand forms (FO-01).

Other differences are usually overrides of defaults, not floor conflicts. Record each one
with its reason, for example:
- the client spacing scale (say 6/12/18) used in the WeWeb app instead of the 4/8 scale (D40);
- two font families in the product UI instead of one (D3);
- a second primary button on a screen where two roles are equally central (D4).

## Reference example

NegoFlow's `DESIGN.md` is the agency model for the format and the tone: a creative north
star, short palettes with named rules, and Do's and Don'ts tied to real failures. Cite it
as the example; do not copy its content into another client's charter. Its mono-accent
rule is also the reference case of a D38 floor conflict for the product UI.
