---
name: <Client name>
description: <One sentence that sums up the visual world of the brand.>
colors:
  ink: "#RRGGBB"
  surface: "#RRGGBB"
  paper: "#RRGGBB"
  primary: "#RRGGBB"
  primary-hover: "#RRGGBB"
  secondary: "#RRGGBB"
  border: "#RRGGBB"
  # Product UI statuses: distinct desaturated colors, always shown with a label.
  status-success: "#RRGGBB"
  status-warning: "#RRGGBB"
  status-danger: "#RRGGBB"
  status-info: "#RRGGBB"
  status-neutral: "#RRGGBB"
typography:
  display:
    fontFamily: "<Family>, <fallback>"
    fontSize: "<size>"
    fontWeight: <weight>
    lineHeight: <ratio>
    letterSpacing: "<value>"
  headline:
    fontFamily: "<Family>, <fallback>"
    fontSize: "<size>"
    fontWeight: <weight>
    lineHeight: <ratio>
    letterSpacing: "<value>"
  title:
    fontFamily: "<Family>, <fallback>"
    fontSize: "<size>"
    fontWeight: <weight>
    lineHeight: <ratio>
    letterSpacing: "<value>"
  body:
    fontFamily: "<Family>, <fallback>"
    fontSize: "<size>"
    fontWeight: <weight>
    lineHeight: <ratio>
    letterSpacing: "normal"
  label:
    fontFamily: "<Family>, <fallback>"
    fontSize: "<size>"
    fontWeight: <weight>
    lineHeight: <ratio>
    letterSpacing: "<value>"
rounded:
  sm: "<px>"
  md: "<px>"
  pill: "999px"
spacing:
  xs: "<px>"
  sm: "<px>"
  md: "<px>"
  lg: "<px>"
  xl: "<px>"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "<vertical> <horizontal>"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.paper}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "<vertical> <horizontal>"
  input:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "<vertical> <horizontal>"
  status-badge:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "<vertical> <horizontal>"
---

# Design System: <Client name>

<!--
Template from the venturi-design skill, Impeccable/Stitch format. Replace every <...>
placeholder, delete the sections that do not apply, and keep the sidecar
.impeccable/design.json in sync if the project uses one. NegoFlow's DESIGN.md is the
agency example of a finished charter.
Each section ends with named rules: a bold name, the rule, and the reason behind it.
-->

## Overview

**Creative North Star: "<short name of the visual world>"**

<What the brand sells and to whom, in two or three sentences. What the visual world answers
to that promise. The register: calm or energetic, rare or abundant, technical or warm.>

<What gives the system its coherence (material, light, palette, type) and what must change
from one deliverable to the next (composition, layout).>

**Key Characteristics:**
- <characteristic>
- <characteristic>
- <characteristic>

**Primary device:** <phone, desktop or both, with the share of use if known (for example
"phone, 90 %")>. When it is the phone, screens are designed and reviewed at 390 px first,
and review findings marked [mobile] weigh one level more.

## Colors

<One sentence on the palette as a whole: how many hues, what each family is for.>

### Primary
- **<Name>** (`#RRGGBB`): <what it carries: main actions, links, key accents>.

### Secondary
- **<Name>** (`#RRGGBB`): <where it is allowed, where it is not>.

### Tertiary
- **<Name>** (`#RRGGBB`): <narrow use, if any>.

### Neutral
- **<Name>** (`#RRGGBB`): <text>.
- **<Name>** (`#RRGGBB`): <background>.
- **<Name>** (`#RRGGBB`): <borders, at least 3:1 on the background for controls>.

### Status colors (product UI)
- **Success, warning, danger, info, neutral**: <values>. Desaturated, distinct from each
  other, always paired with a status word. Contrast of the text on each tint: 4.5:1.

### Named Rules

**The rule of <name>.** <Rule.> <Reason.>

## Typography

**Display Font:** <Family> (fallback `<fallback>`)
**Body Font:** <Family> (fallback `<fallback>`)
**Label Font:** <Family>

**Character:** <What the type says about the brand, and where contrast comes from: weight,
size or a pairing.>

### Hierarchy
- **Display** (<weight>, <size>, <line height>, <tracking>): <use, max width>.
- **Headline** (<weight>, <size>, <line height>): <use>.
- **Title** (<weight>, <size>, <line height>): <use>.
- **Body** (<weight>, <size>, <line height>): <use, line length 50 to 75 characters>.
- **Label** (<weight>, <size>, <tracking>): <use>.

### Named Rules

**The rule of <name>.** <Rule.> <Reason.>

## Layout

**Web:** <grid, max content width, gutters, hero height, breakpoints>.

**App:** <spacing scale used in the product UI; the agency keeps a 4/8 scale in apps unless
this charter says otherwise in "Overrides of agency defaults">.

**Visuals:** <ratios per use, framing, empty space>.

**Rhythm:** <spacing scale and how it is applied between headings, paragraphs, sections>.

### Named Rules

**The rule of <name>.** <Rule.> <Reason.>

## Elevation & Depth

<How depth is built: shadows, blur, borders, layering. Flat or volumetric.>

### Shadow Vocabulary
- **<Name>** (`<CSS value>`): <where it is used>.

### Named Rules

**The rule of <name>.** <Rule.> <Reason.>

## Shapes

<Radii and their use: dense elements, panels and buttons, pills. Recurring geometric motifs.>

### Named Rules

**The rule of <name>.** <Rule.> <Reason.>

## Components

### Buttons
- **Shape:** <radius>.
- **Primary:** <background, text, padding, label style>. One per screen.
- **Hover / Focus:** <hover tint; a visible focus ring is required for keyboard users>.
- **Secondary:** <style and when to use it>.

### Inputs
- <Visible label above, hint below, error at the field, border contrast 3:1.>

### Status badges
- <Color plus status word, same label and color for a status everywhere.>

### <Signature component>
- <What defines it and how it may vary.>

### Named Rules

**The rule of <name>.** <Rule.> <Reason.>

## Do's and Don'ts

### Do:
- **Do** <practice>, <because>.
- **Do** <practice>, <because>.

### Don't:
- **Don't** <practice>, <because>.
- **Don't** <practice>, <because>.

## Overrides of agency defaults

Agency defaults this charter replaces. Each one names the default and gives the written
reason. A default overridden here applies to this client only; the floor cannot be listed
here (see "Floor conflicts").

| Agency default | Client choice | Reason | Surfaces |
|---|---|---|---|
| <D-number or principle key, and its short name> | <what the client does instead> | <why> | <app, site, visuals> |

## Floor conflicts

Charter choices that touch a floor rule of the doctrine. The floor is not negotiable: each
conflict is reported to the project lead and its resolution written here. Example: a
mono-accent palette that forbids a second color, against product statuses that need
distinct colors with a label (D38).

| Charter choice | Floor rule | Resolution | Decided by, date |
|---|---|---|---|
| <the client rule> | <D-number or principle key> | <how the two coexist, per surface> | <name, dd/mm/yyyy> |
