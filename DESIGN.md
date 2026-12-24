# Mazo Moon website design rules

Read this before changing any page on mazomoon.com. These are Becky's rules (24 Dec 2026).
The website palette here replaces the older ivory Brand Board for the website. Social posts and
book covers keep their own styles. The logo and its existing colour treatments stay as they are.

Mazo Moon should feel like an independent British editorial stationery brand with an unexpectedly
playful side: a beautifully designed bookshop meets a creative studio, not a generic wellness site.

## Palette

| Name | Hex | Use |
|---|---|---|
| Porcelain | `#FAF9F7` | Primary background (a near-white, never beige) |
| Ink | `#302D30` | Headings and text, primary buttons |
| Blackberry | `#563747` | Signature dark sections (reading, stories, the atmospheric side) |
| Muted Rose | `#80615F` | Brand accents: links on hover, small rules, prices |
| Faded Blush | `#F3EAED` | Alternate light sections, the panel behind book covers |
| Moss Green | `#657365` | Small secondary accents only |

Rough proportions, leaving out photography: Porcelain about 60%, Ink 15%, Blackberry 12%,
Faded Blush 10%, Muted Rose and Moss Green the last few percent.

Body text is Ink on Porcelain or Blush, or Porcelain on Blackberry. Secondary text is Ink at
about 75% (`#5E585D`), never paler. On Blackberry, secondary text is `#E6D9DF`.

## Typography

- Headlines: Cormorant Garamond 500, sentence case. Confident sizes, tight leading.
- Body and interface: Jost 400/500, 17px body on desktop, never below 15px.
- Caveat (handwriting) only for the small "welcome" signature and Rebecca's notes.
- Small uppercase labels only for genuine section headings, in the `01 / NAME` style.

## Layout

- Editorial layouts: asymmetric splits, image grids, full-width photography, strong typographic
  sections. Neighbouring sections must not use the same arrangement.
- Thin 1px dividing lines (`rgba(48,45,48,.16)`) instead of boxes. Cards only for things that
  genuinely need grouping. Square corners on images and panels (radius 0 to 2px).
- Content within 1240px, 24px side margins on phones, 48px on desktop.
- Purposeful spacing: every screen shows content and a clear next action.

## Buttons and links

- Primary shopping actions: rectangular buttons, Ink fill, Porcelain text, 2px radius, at least
  48px tall. Secondary: 1px Ink outline.
- Pills only for playful tools and toggles (the desk, filters).
- Arrows only where they help navigation (for example "next", or links that leave the site).

## Motion

- Nothing delays shopping. No intro screen that blocks the page or asks visitors to wait.
- The handwritten "welcome" may draw itself in the hero while the page is fully usable.
- No fade-in or slide-in on scroll. Respect `prefers-reduced-motion`.

## Imagery

- Only real Mazo Moon products: genuine book covers and inside pages, real sticker artwork, real
  pen photography. Never invented notebooks, pens, packaging or products.
- Each product world keeps its own photographic identity: books as covers on Faded Blush,
  stickers as full-bleed artwork, pens as photography in use.

## Copy

- Say plainly what it is, then add personality where it earns it.
- Avoid: "a little [x], a touch of [y]", "curated with care", "thoughtfully crafted",
  "a little magic", "discover your next favourite", "a cosy corner of the internet".
- Good: "Pens, stickers and things worth making", "Browse the collection",
  "Stickers for journals, laptops and anything that needs more personality".

## Never

- No beige section backgrounds, including `#EDE5DA`, `#F7F4EF` and `#E7E2DC`.
- No default AI-style cards, glass effects, gradients, blobs or decorative glows.
- No invented products, packaging or product images.
- No unnecessary animations or interactions that delay shopping.
- No repeating the same three-column card layout across every section.
- No vague, excessively whimsical marketing copy.
- No decorative icons unless they communicate something useful.
- No extremely pale text, tiny body copy or inaccessible buttons.
- No fake reviews, placeholder statistics, unsupported promises or dead links.
- No redesigning established components every time a new page is built: reuse the header,
  footer, buttons and product tiles from the home page (`src/home.html`).

## Where things are

- Home page: `src/home.html`, built into `index.html` by `tools/build_pages.py`
  (product tiles are filled in from `content/sales/<slug>.json`).
- The interactive desk now lives at `/desk/` (`src/desk-body.html`, built into `desk/index.html`).
