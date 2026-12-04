# Dude, It's Just AI

One-page bilingual (English + Spanish) site for an AI and automation service for independent auto repair shops.

- `tools/build_site.py` — **edit the home page here** (text in both languages and your founder details), then run `python3 tools/build_site.py`. It writes `index.html` and `es/index.html`.
- `tools/build_guides.py` — the free guides (`guides/` and `es/guias/`), written for searches shop owners type. Run it, then re-run `build_site.py` (the home page lists them) and add new URLs to `sitemap.xml`.
- `tools/build_legal.py` — privacy policy and terms (drafts; have them reviewed). Writes `privacy/`, `terms/`, `es/privacidad/`, `es/terminos/`.
- `styles.css`, `site.js` — design and small page script.
- `founder.jpg` — the founder photo used on the home page and guides.
- Old industry pages (`hvac/`, `plumbing/`, `roofing/`, `auto-repair/` and their Spanish versions) now redirect to the home page. The previous contractors site is saved in the git tag `v1-contractors`.

Language: a saved EN/ES choice wins; otherwise Spanish-first browsers are sent to `/es/`. Hosted on GitHub Pages at dudeitsjustai.com.
