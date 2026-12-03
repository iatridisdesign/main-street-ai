# Dude, It's Just AI

Static bilingual website (English + Spanish) for an AI call-answering and follow-up service for small home-service businesses.

- `index.html`, `es/index.html` — home pages (edited by hand; keep them in sync)
- `hvac/`, `plumbing/`, `roofing/`, `auto-repair/` and their `es/` versions (`es/hvac/`, `es/plomeria/`, `es/techos/`, `es/taller-mecanico/`) — industry pages, **generated**
- `tools/build_pages.py` — edit industry page text here, then run `python3 tools/build_pages.py`
- `privacy/`, `terms/`, `es/privacidad/`, `es/terminos/` — **generated** by `tools/build_legal.py` (drafts; have them reviewed)
- `app.js` — industry examples, time calculator, missed-call calculator
- `i18n-es.js` — Spanish text for `app.js` (loaded only on Spanish pages)
- `styles.css` — design

Language: a visitor's saved EN/ES choice wins. Otherwise, browsers whose first language is Spanish are sent from an English page to its Spanish version. Pages link to each other with `hreflang`.

No build step for hosting. Hosted on GitHub Pages.
