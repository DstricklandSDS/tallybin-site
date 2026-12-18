"""Copy the shared head, header and footer (tools/partials/) into every page.

Each page keeps its own <title> and meta description; everything between the
markers below is replaced. Run from the repo root after editing a partial:

    python3 tools/build.py

SITE is only used for og:url and og:image, which social sites need as
absolute URLs. Change it when the custom domain goes live. Every other link
on the site is relative.
"""
import pathlib, re, html

SITE = "https://dstricklandsds.github.io/tallybin-site/"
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
    out = src
    for key, body in (("head", head), ("header", header), ("footer", PARTS["footer"])):
        pat = re.compile(rf"<!-- {key}:start.*?-->.*?<!-- {key}:end -->", re.S)
        if not pat.search(out):
            raise SystemExit(f"{name}: missing {key} markers")
        out = pat.sub(lambda m: block(key, body), out)
    if out != src:
        page.write_text(out)
        print("updated", name)
