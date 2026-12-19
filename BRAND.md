# TallyBin brand kit

TallyBin is offline-first inventory for iPhone and iPad, from Strickland
Digital Studios. The brand should feel like a well-kept stockroom: calm,
practical, a little warm. Green is the steady tally; amber is the nudge that
something needs attention.

Everything here lives in `assets/brand/` and `assets/fonts/`. The scripts in
`tools/` regenerate it.

## The mark

A lidded stockroom bin whose label is a tally: four strokes crossed by a
slash, the oldest way of keeping stock. Both halves of the name in one
drawing. The owner chose it on December 18, 2026 (concept C2, “wide labelled
bin”), replacing the bare tally.

Drawn on a 100-unit grid: lid x 10 to 90, y 20 to 30, corners 4; bin 15 to 85
at y 32.5, tapering to 19 and 81, base at 80.5, corners 6; label cut out at
x 26 to 74, y 38 to 73, corners 5; strokes at x = 38, 46, 54, 62 from y = 43.5
to 67.5; slash from (33.5, 63.5) to (66.5, 47.5); stroke width 4.6, round
caps. The app draws the same numbers in `lib/widgets/app_logo.dart` and
`tool/make-icon.swift`. In dark mode the app icon’s tile is `#0F3A31`.

| File | Use |
|---|---|
| `tallybin-mark.svg` | Default. White bin on a TallyBin-green rounded tile. |
| `tallybin-mark-launch.svg` | Same on launch green, for green or busy backgrounds. |
| `tallybin-mark-white.svg` | Bin only, white. On green, photos or dark backgrounds. |
| `tallybin-mark-dark.svg` | Bin only, launch green. One-colour print, light backgrounds. |
| `tallybin-mark-green.svg` | Bin only, TallyBin green. |
| `tallybin-wordmark.svg` | Tile + “TallyBin” in launch green. Light backgrounds. |
| `tallybin-wordmark-reverse.svg` | Tile + white “TallyBin”. Dark backgrounds. |
| `tallybin-wordmark-white.svg` | White bin + white text. On green or photos. |
| `tallybin-wordmark-dark.svg` | Launch-green bin + text. One colour. |
| `favicon.svg`, `favicon-32.png`, `favicon-192.png`, `favicon-512.png` | Browser icons. |
| `apple-touch-icon.png` | 180 × 180, square (iOS rounds it). |
| `og-image.jpg` | 1200 × 630 social preview (`og:image`). |

The wordmark text is Inter Bold converted to outlines, so the SVGs need no
font.

**Clear space:** keep at least a quarter of the tile’s width clear on every
side. **Minimum size:** 16 px for the tile (favicon), 24 px for the bin
alone, 96 px wide for the wordmark.

**Don’t:** recolour the bin, label or strokes separately, add a fifth
vertical stroke, fill in the label, rotate or skew the mark, put the green tile on a green of similar
lightness without the launch-green version, or add effects (gradients,
bevels, outlines) to the mark itself. A soft drop shadow behind the tile is
fine on hero imagery.

## Colour

| Token | Hex | Role |
|---|---|---|
| TallyBin green | `#1F6F5C` | Brand colour. Tiles, primary buttons (light), links (light). |
| Launch green | `#14453A` | The app’s dark launch screen. Hero gradients, deep bands, text in the wordmark. |
| Green 100 | `#CDEBE0` | Text and accents on launch green. |
| Green 50 | `#E6F2ED` | Soft tint for highlighted surfaces (light). |
| Mint | `#6FD3B8` | Brand green for dark mode: links, buttons, ticks. |
| Amber | `#F5A524` | Accent. Low-stock badges, “coming soon” pill, focus rings on dark backgrounds (launch green on light ones). Always with ink text, never white. |
| Amber 700 | `#8A5200` | Amber as text on light backgrounds. |
| Amber 50 | `#FFF4DC` | Amber tint (light). |
| Red 700 | `#B3261E` | Out of stock (light). `#FF8A80` in dark mode. |
| Ink | `#14201C` | Body text (light). |
| Muted | `#52615B` | Secondary text (light). |
| Line | `#D9E3DE` | Borders (light). |
| Mist | `#F3F7F5` | Alternate section background (light). |
| Night | `#0D1714` | Page background (dark). |
| Night raised | `#16231F` | Cards (dark). |
| Night text | `#E6EFEB` | Body text (dark). |
| Night muted | `#9DB0A8` | Secondary text (dark). |
| Night line | `#26372F` | Borders (dark). |

Neutrals are tinted towards the green, so greys never look cold next to it.
The site switches with `prefers-color-scheme`; tokens are CSS custom
properties at the top of `style.css`.

### Contrast (WCAG 2.1)

Every text pair the site uses meets AA (4.5:1 for body text). Re-check after
any colour change with `python3 tools/contrast.py`. Current result:

    PASS  16.76:1  Light: body ink on paper  #14201C on #FFFFFF
    PASS  15.51:1  Light: body ink on mist  #14201C on #F3F7F5
    PASS   6.52:1  Light: muted on paper  #52615B on #FFFFFF
    PASS   6.04:1  Light: muted on mist  #52615B on #F3F7F5
    PASS   6.02:1  Light: green link on paper  #1F6F5C on #FFFFFF
    PASS   5.57:1  Light: green link on mist  #1F6F5C on #F3F7F5
    PASS   5.25:1  Light: green link on green-50  #1F6F5C on #E6F2ED
    PASS   6.02:1  White on TallyBin green  #FFFFFF on #1F6F5C
    PASS  10.81:1  White on launch green  #FFFFFF on #14453A
    PASS   8.52:1  Green-100 on launch green  #CDEBE0 on #14453A
    PASS   8.21:1  Ink on amber (badge)  #14201C on #F5A524
    PASS   6.39:1  Amber-700 text on paper  #8A5200 on #FFFFFF
    PASS   5.85:1  Amber-700 text on amber-50  #8A5200 on #FFF4DC
    PASS   6.54:1  Red-700 text on paper  #B3261E on #FFFFFF
    PASS  15.58:1  Dark: body on night  #E6EFEB on #0D1714
    PASS  13.84:1  Dark: body on night-raised  #E6EFEB on #16231F
    PASS   8.01:1  Dark: muted on night  #9DB0A8 on #0D1714
    PASS   7.12:1  Dark: muted on night-raised  #9DB0A8 on #16231F
    PASS  10.16:1  Dark: mint link on night  #6FD3B8 on #0D1714
    PASS   9.03:1  Dark: mint link on night-raised  #6FD3B8 on #16231F
    PASS  10.16:1  Dark: night on mint (button)  #0D1714 on #6FD3B8
    PASS  11.90:1  Dark: amber-300 on night  #FFC861 on #0D1714
    PASS   8.00:1  Dark: red-300 on night  #FF8A80 on #0D1714

White on amber fails (2.0:1), so amber always carries ink text.

## Type

**Inter** (SIL Open Font License 1.1, by Rasmus Andersson), self-hosted:
`assets/fonts/inter-var-latin.woff2`, 28 KB. It is the variable font from the
official Inter 4.1 release, limited to weights 400–800, optical size fixed at
text size, and subset to Latin and Latin-1 plus typographic punctuation
(curly quotes, dashes, ×, →, €, ™). The licence is
`assets/fonts/Inter-LICENSE.txt`; keep it next to the font.

Fallback stack: `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI",
Roboto, Helvetica, Arial, sans-serif`. On Apple devices that is SF Pro, which
matches the app.

- Headlines: Inter 800, tight tracking (−0.02em).
- Subheads: Inter 700.
- Body: Inter 400, 17 px, line height 1.6.
- Labels and eyebrows: Inter 700, uppercase, +0.08em tracking, small.
- Stylistic sets `cv11` (single-storey a) and `ss01` (open digits) are on
  site-wide; numbers in tables use tabular figures.

To rebuild the subset, use fontTools on `InterVariable.ttf` from the release:

```bash
fonttools varLib.instancer InterVariable.ttf wght=400:800 opsz=14 -o inst.ttf
pyftsubset inst.ttf --unicodes="U+0020-007E,U+00A0-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2032-2033,U+2039-203A,U+20AC,U+2122,U+2190-2193,U+2212,U+2713,U+00D7" --layout-features="kern,liga,calt,tnum,case,ss01,cv11" --flavor=woff2 --output-file=inter-var-latin.woff2
```

## Voice

Plain, specific and honest. Say what the app does, in the words people use at
a shelf (“scan”, “count”, “running low”), not marketing words. Never promise
what the app doesn’t do: no sync, no cloud, no Android or web app, no stock
valuation. The site uses US spelling and US dollar prices, with a note that
prices vary by country.

## Credit and legal name

Footer credit on every page: “A Strickland Digital Studios app.” Until the
LLC is approved, the site names the publisher as “Strickland Digital Studios”,
without “LLC”. `GO_LIVE.md` has the steps for putting in the legal name.

## Regenerating

```bash
python3 -m pip install fonttools brotli          # once, in a venv
python3 tools/make_brand_svgs.py path/to/InterVariable.ttf
swift tools/make_brand_pngs.swift path/to/InterVariable.ttf
sips -s format jpeg -s formatOptions 82 assets/brand/og-image.png --out assets/brand/og-image.jpg && rm assets/brand/og-image.png
cp assets/brand/tallybin-mark.svg assets/brand/favicon.svg
```
