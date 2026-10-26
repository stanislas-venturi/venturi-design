---
name: Ardoise
description: Ardoise, a fictional network of accounting firms for craftspeople. Slate greys, warm paper and a single vermilion accent.
colors:
  ink: "#1C1F23"
  slate-700: "#3D434A"
  slate-500: "#6B737C"
  slate-300: "#C9CED3"
  slate-100: "#EEF0F2"
  paper: "#FBFAF7"
  accent: "#C2410C"
  accent-hover: "#9A3412"
typography:
  headline:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "28px"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Source Sans 3, Arial, sans-serif"
    fontSize: "18px"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "normal"
  body:
    fontFamily: "Source Sans 3, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "normal"
  label:
    fontFamily: "Source Sans 3, Arial, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "0.02em"
rounded:
  sm: "4px"
  md: "8px"
  pill: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "40px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "10px 16px"
  badge:
    backgroundColor: "{colors.slate-100}"
    textColor: "{colors.slate-700}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "2px 8px"
---

# Design System: Ardoise

## Overview

**Creative North Star: "The slate and the seal"**

Ardoise keeps the books of bakers, plumbers and carpenters. The brand promises calm and
order: nothing shouts, one seal of colour marks what matters.

**Key Characteristics:**
- Slate greys on warm paper.
- One vermilion accent, used sparingly.
- Serif headlines, sans-serif everything else.

## Colors

A grey scale and one accent. Nothing else.

### Primary
- **Vermilion** (`#C2410C`): the only hue of the brand. Primary buttons, links, the logo seal.

### Neutral
- **Ink** (`#1C1F23`): text.
- **Slate 700 / 500 / 300 / 100**: secondary text, icons, borders, tinted surfaces.
- **Paper** (`#FBFAF7`): background.

### Named Rules

**The One Accent Rule.** Vermilion is the only colour allowed, on the site, in visuals and in
the client portal alike. No green, no blue, no yellow, no second red: states and categories
are told apart with slate weights only. The brand is recognised by its restraint.

## Typography

**Display Font:** Fraunces (fallback Georgia)
**Body Font:** Source Sans 3 (fallback Arial)

### Named Rules

**The Serif Ceiling Rule.** Fraunces only for page headlines, never in tables or forms.

## Layout

**Web:** 1200px max content width, 24px gutters.
**App:** 4/8 spacing scale.

## Shapes

Small radii (4px) on dense elements, 8px on buttons and panels, pills for badges.

## Components

### Badges
- Slate 100 background, slate 700 text, pill shape. One style for every badge.

## Do's and Don'ts

- Do keep vermilion for the single most important action of a screen.
- Don't introduce any other hue, even for alerts.
- Don't use pure black or pure white.
