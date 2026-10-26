# Surface: site

Landing pages, marketing pages and brand pages of the agency or its clients.

## Load

- `references/topics/layout.md`
- `references/topics/typography-color.md`
- `references/topics/motion.md`
- `references/topics/copy.md`
- On demand: `references/topics/trust-pricing.md` for a pricing page or a B2C paywall only
  (D12), `references/topics/ai-pitfalls.md` when an AI builder generates the page.

## Identity

- The client identity wins on its own site: palette, type, spacing scale, radii, imagery,
  voice, hero height (D37, D40, D41). The floor still applies.
- A font pair is allowed on a brand page (D3). New project: no Inter, Geist or Space Grotesk
  by default; propose a font with its reason (D16).
- Gradients are allowed in marketing, built from one base hue (D8, D-31). No default AI
  palette (K-06).

## Structure

- No reflex structure: three cards or three tiers only when the content has that shape (D15, K-10).
- The hero says what the product does, with one clear button (K-11, C-47).
- Show the real product and real proof; no invented figures or testimonials (C-37, K-12, NM-11).
- Cap the hero title and subtitle widths; body lines of 50 to 75 characters (NM-12, D-05).

## Effects and motion

- Glows, orbs, particles and bento are off by default; allowed on a brand page only when they
  serve the identity and are requested (D14, K-08). A brand signature in glass, glow or blur
  is the legitimate exception (D42).
- At most one signature effect per brand page (D5).
- Scroll reveals only on the first screen and one or two key moments, never on every section
  (D13, K-09).
- Honor reduced motion everywhere; pause animated backgrounds off-screen (M-00, NM-14).

## Copy

- Apply the writing rules to the page copy (D18): no em dash, no filler, no reflex triplets
  (K-01, K-02, K-04).
- French formats for figures and dates; real client data.

## Delivery

- Images as real WebP under about 200 KB (NM-10).
- Run the linter on the HTML and CSS: `node <skill-dir>/scripts/lint-html.mjs <file...>`.
