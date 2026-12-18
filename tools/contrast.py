"""Check WCAG contrast for the TallyBin palette's text pairs. Run: python3 tools/contrast.py"""
def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)

# (label, foreground, background, minimum): 4.5 body text, 3.0 large text / UI
PAIRS = [
  ("Light: body ink on paper",        "#14201C", "#FFFFFF", 4.5),
  ("Light: body ink on mist",         "#14201C", "#F3F7F5", 4.5),
  ("Light: muted on paper",           "#52615B", "#FFFFFF", 4.5),
  ("Light: muted on mist",            "#52615B", "#F3F7F5", 4.5),
  ("Light: green link on paper",      "#1F6F5C", "#FFFFFF", 4.5),
  ("Light: green link on mist",       "#1F6F5C", "#F3F7F5", 4.5),
  ("Light: green link on green-50",   "#1F6F5C", "#E6F2ED", 4.5),
  ("White on TallyBin green",         "#FFFFFF", "#1F6F5C", 4.5),
  ("White on launch green",           "#FFFFFF", "#14453A", 4.5),
  ("Green-100 on launch green",       "#CDEBE0", "#14453A", 4.5),
  ("Ink on amber (badge)",            "#14201C", "#F5A524", 4.5),
  ("Amber-700 text on paper",         "#8A5200", "#FFFFFF", 4.5),
  ("Amber-700 text on amber-50",      "#8A5200", "#FFF4DC", 4.5),
  ("Red-700 text on paper",           "#B3261E", "#FFFFFF", 4.5),
  ("Dark: body on night",             "#E6EFEB", "#0D1714", 4.5),
  ("Dark: body on night-raised",      "#E6EFEB", "#16231F", 4.5),
  ("Dark: muted on night",            "#9DB0A8", "#0D1714", 4.5),
  ("Dark: muted on night-raised",     "#9DB0A8", "#16231F", 4.5),
  ("Dark: mint link on night",        "#6FD3B8", "#0D1714", 4.5),
  ("Dark: mint link on night-raised", "#6FD3B8", "#16231F", 4.5),
  ("Dark: night on mint (button)",    "#0D1714", "#6FD3B8", 4.5),
  ("Dark: amber-300 on night",        "#FFC861", "#0D1714", 4.5),
  ("Dark: red-300 on night",          "#FF8A80", "#0D1714", 4.5),
]
if __name__ == "__main__":
    bad = 0
    for label, fg, bg, need in PAIRS:
        r = ratio(fg, bg); ok = r >= need; bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {r:5.2f}:1  (needs {need})  {label}  {fg} on {bg}")
    raise SystemExit(bad)
