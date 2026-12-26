# Mazo Moon website design rules

Read this before changing any page on mazomoon.com. These are Becky's rules (24 Dec 2026).
The website palette here replaces the older ivory Brand Board for the website. Social posts and
book covers keep their own styles. The logo and its existing colour treatments stay as they are.

Mazo Moon should feel like an independent British editorial stationery brand with an unexpectedly
playful side: a beautifully designed bookshop meets a creative studio, not a generic wellness site.

## Palette (second round, 24 Dec 2026)

The site itself is mostly white and ink. Colour comes from the products and photography.

| Name | Hex | Use |
|---|---|---|
| White | `#FFFFFF` | Background everywhere. Plain white, not a warm off-white |
| Ink | `#262323` | Headings, text, primary buttons, the footer and one dark sticker section |
| Brand rose | `#80615F` | Restrained accents: hover, italic emphasis, handwritten notes |
| Blackberry | `#563747` | The Reading Corner and other dark reading sections |

Secondary text is `#585252`, never paler. On Blackberry, secondary text is `#EADFE4`.
A neutral light grey (`#F4F3F3`) may sit behind book covers or mockups so they don't float.
Blush, sage and other pastels appear only inside product images, never as page or section
backgrounds. Porcelain `#FAF9F7` and Faded Blush `#F3EAED` from the first round are retired.

## Typography

- Headlines: Cormorant Garamond 500, sentence case. Jost 500 for some headings, so the page
  doesn't repeat one hierarchy everywhere.
- Body and interface: Jost 400/500, 17px body on desktop, never below 15px.
- Caveat (handwriting) only for the "welcome" signature.
- No eyebrows of any kind (Becky, 26 Dec): no `01 / NAME` labels, no small uppercase or italic
  lead-ins above headings. A section's own heading says what it is.
- No italics: headings, emphasis, subtitles and captions stay upright.

## Layout: design moments, not sections

- Each section is art-directed around what it shows, and no two use the same arrangement:
  - Campaign hero: a real product photo bleeding off the edge, a book cover laid over it.
  - Categories: an asymmetric, product-led grid where each category looks like itself.
  - New books: a bookshop shelf, covers standing on a line with handwritten shelf notes.
  - Reading Corner: Blackberry, one featured review given a magazine page.
  - Create your own: the book open on real interior spreads.
  - Pens: a contact sheet of real photographs. Stickers: real sticker artwork laid loose.
  - Rebecca: her real photo at a real size, her own words and photos.
- Thin 1px dividing lines (`rgba(38,35,35,.14)`) instead of boxes. No uniform card grids.
  Square corners on images and panels (radius 0 to 2px).
- Content within 1280px, 20px side margins on phones, 48px on desktop.
- Spacing between sections is purposeful, not huge: about 40 to 76px.

## Buttons and links

- Primary shopping actions: rectangular buttons, Ink fill, white text, 2px radius, at least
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
- Each product world keeps its own identity: books as covers and open spreads (the
  independent bookshop), pens and stickers as close-up colour and real artwork (the creative
  studio), and Rebecca's own photos for her story, the desk and the letter (the real person).

## Copy

- Say plainly what it is, then add personality where it earns it.
- Avoid: "a little [x], a touch of [y]", "curated with care", "thoughtfully crafted",
  "a little magic", "discover your next favourite", "a cosy corner of the internet".
- Good: "Pens, stickers and things worth making", "Browse the collection",
  "Stickers for journals, laptops and anything that needs more personality".

## Never

- No beige, cream, blush or other pastel section backgrounds, including `#F3EAED`, `#EDE5DA`, `#F7F4EF` and `#E7E2DC`.
- Never ask for, or build, a "premium minimalist ecommerce website". Art-direct instead.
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
  (products, prices and reviews are filled in from `content/sales/<slug>.json` and the
  published reviews by `tools/home.py`).
- The interactive desk now lives at `/desk/` (`src/desk-body.html`, built into `desk/index.html`).
