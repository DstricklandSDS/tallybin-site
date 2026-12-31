"""Copy the shared head, header and footer (tools/partials/) into every page.

Each page keeps its own <title> and meta description; everything between the
markers below is replaced. Run from the repo root after editing a partial:

    python3 tools/build.py

SITE is used for the canonical, og:url and og:image addresses, for sitemap.xml
and for 404.html. Change it if the site moves. Every other link on the site is
relative; 404.html needs full paths, because GitHub Pages shows it at whatever
address was mistyped. sitemap.xml is rewritten with every page except
those in NOT_IN_SITEMAP: beta.html is left out because the owner picks testers.
"""
import pathlib, re, html
from urllib.parse import urlsplit

SITE = "https://dstricklandsds.github.io/tallybin-site/"
BASE = urlsplit(SITE).path
NOT_IN_SITEMAP = {"404.html", "beta.html"}
ROOT = pathlib.Path(__file__).resolve().parent.parent
PARTS = {n: (ROOT / "tools/partials" / f"{n}.html").read_text().rstrip("\n") for n in ("head", "header", "footer")}

def block(name, body):
    return f"<!-- {name}:start (tools/build.py) -->\n{body}\n<!-- {name}:end -->"

for page in sorted(ROOT.glob("*.html")):
    src = page.read_text()
    title = html.unescape(re.search(r"<title>(.*?)</title>", src).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="(.*?)">', src).group(1))
    name = page.name
    esc = lambda t: html.escape(t).replace("&#x27;", "'")
    head = PARTS["head"].format(title=esc(title), description=esc(desc), site=SITE,
                                page="" if name == "index.html" else name)
    header = PARTS["header"].replace(f'<a href="{name}">', f'<a href="{name}" aria-current="page">')
    footer = PARTS["footer"]
    if name == "404.html":
        head = re.sub(r'<link rel="canonical".*?>\n|<meta property="og:url".*?>\n', "", head)
        head += '\n<meta name="robots" content="noindex">'
        full = lambda t: re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', rf'\1="{BASE}', t)
        head, header, footer = full(head), full(header), full(footer)
    out = src
    for key, body in (("head", head), ("header", header), ("footer", footer)):
        pat = re.compile(rf"<!-- {key}:start.*?-->.*?<!-- {key}:end -->", re.S)
        if not pat.search(out):
            raise SystemExit(f"{name}: missing {key} markers")
        out = pat.sub(lambda m: block(key, body), out)
    if out != src:
        page.write_text(out)
        print("updated", name)

names = sorted((p.name for p in ROOT.glob("*.html") if p.name not in NOT_IN_SITEMAP), key=lambda n: (n != "index.html", n))
urls = "".join(f"  <url><loc>{SITE}{'' if n == 'index.html' else n}</loc></url>\n" for n in names)
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
target = ROOT / "sitemap.xml"
if not target.exists() or target.read_text() != sitemap:
    target.write_text(sitemap)
    print("updated sitemap.xml")
