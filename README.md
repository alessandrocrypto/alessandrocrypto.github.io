# AlessandroCryptoLAB landing page

Static GitHub Pages site for `alessandrocryptolab.com`. The Russian, English,
and Italian pages are `index.html`, `en.html`, and `it.html`. Styling and the
small pointer glow script live in `assets/`; no build step or external runtime
library is required.

## Preview

From this directory, run `python -m http.server 8765` and open
`http://localhost:8765/`. The terminal call to action is currently an inactive
label because the Contabo terminal and its HTTPS address are not ready. Before
turning it into a link, verify the live HTTPS endpoint in a browser and replace
the label on all three pages.

`tools/make_pages.py` regenerates the language pages. `tools/make_globe.py`
regenerates the local SVG illustration from the public-domain Natural Earth
land geometry in `tools/land.geojson` (Natural Earth 1:110m land data).
