# TallyBin website

The public site for TallyBin, served with GitHub Pages at
https://dstricklandsds.github.io/tallybin-site/. Plain HTML, one stylesheet,
one small optional script, no build step needed to serve it and nothing
loaded from any other host.

| Page | What it is |
|---|---|
| `index.html` | Home: hero, who it’s for, three headline features, the privacy promise, pricing teaser. |
| `features.html` | One section per capability, each with a screenshot or loop slot. |
| `pricing.html` | Free, Plus and Pro, monthly/yearly toggle, comparison table, FAQ. |
| `privacy.html` | Privacy policy. |
| `terms.html` | Terms of use, including the Plus and Pro subscription terms. |
| `support.html` | Contact and FAQ. |
| `beta.html` | “Help test TallyBin”: who it suits, what testers do, requesting a place by email (the owner vets every request). |
| `press.html` | Press kit: facts, logos, screenshots, founder story. |
| `404.html` | Shown for any address that doesn’t exist. Its links start with `/tallybin-site/`. |

`sitemap.xml` lists the pages for search engines; `tools/build.py` writes it.
`beta.html` is left out on purpose, because the owner picks testers personally.

The app links to `privacy.html`, `terms.html` and `support.html`, and App Store
Connect uses the same addresses. **Keep those file names**: changing them breaks links
that are already in shipped builds. `GO_LIVE.md` has the steps for putting in
the LLC's legal name once it is approved.

## Working on it

- Shared `<head>`, header and footer live in `tools/partials/`. After editing
  one, run `python3 tools/build.py` to copy it into every page. Each page
  keeps its own `<title>` and meta description.
- `python3 tools/check_site.py` checks every link, anchor and asset, that
  nothing loads from another host, and lists media still to capture.
- Preview: `python3 -m http.server 8000`, then open http://localhost:8000/.
- Links between pages are relative, except in `404.html`. The canonical,
  `og:url`, `og:image` and sitemap addresses are absolute; if the site moves,
  change `SITE` in `tools/build.py` and `OG_PREFIX` in `tools/check_site.py`,
  rebuild, then fix the two links in the text of `404.html` by hand.
- `.nojekyll` stops GitHub Pages running Jekyll. Keep it.

## Brand and media

- `BRAND.md`: the mark, palette (with contrast checks), type and voice.
  Files in `assets/brand/` and `assets/fonts/`.
- `MEDIA_SHOTLIST.md`: every screenshot and loop slot, what to capture and
  the file name to save it under in `assets/media/`. Until a file exists, its
  slot shows a CSS mock-up of the app.
