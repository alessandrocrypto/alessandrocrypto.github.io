# AlessandroCryptoLAB landing page

Static GitHub Pages site for `alessandrocryptolab.com`. The Russian, English,
and Italian pages are `index.html`, `en.html`, and `it.html`. Styling and the
small pointer glow and globe scripts live in `assets/`; no build step or external runtime
library is required.

## Preview

From this directory, run `python -m http.server 8765` and open
`http://localhost:8765/`. The terminal call to action links to the HTTPS
terminal at `https://lab.alessandrocryptolab.com/`. Public pages and data are
available without a login. The reverse proxy blocks external management
requests and diagnostic endpoints.

The four cards link to existing read-only HTTPS interfaces on Contabo:

- RADAR: `https://lab.alessandrocryptolab.com/radar/` (Signal Tracker)
- MARKET FIELD: `https://lab.alessandrocryptolab.com/market-field/` (MPE)
- Trading Lab: `https://lab.alessandrocryptolab.com/trading/` (four PAPER portfolios)
- Market Analytics: `https://lab.alessandrocryptolab.com/` (analytics terminal)

These are live services, not copies in the GitHub Pages repository. The
landing page remains a draft until HQ approves its visual design.
`ops/radar_status.py` publishes a small, sanitized V5/Legacy status file once
per minute on the VPS; the existing Tracker report displays it beside its live
signal history. Scanner processes and trading logic are unchanged.

`tools/make_pages.py` regenerates the language pages. `tools/make_globe.py`
regenerates the local SVG fallback and the compact globe point data from the
public-domain Natural Earth land geometry in `tools/land.geojson` (Natural
Earth 1:110m land data). Canvas projects those points and the coordinate grid
onto a rotating sphere at about one turn per minute. Rendering pauses when
the tab is hidden or the globe is offscreen. Reduced motion uses the SVG.
