# Going live

The site went public with the name “Strickland Digital Studios”, because the
LLC was not approved yet. These are the steps for the day it is, in order.
Run the commands from the root of this repository. This file is public, like
everything here: keep private notes out of it.

## Before that day

- [ ] The attorney has approved `privacy.html` and `terms.html`.
- [ ] Email sent from an outside account to
      `support@stricklanddigitalstudios.com` arrives, and a reply gets back.
- [x] The founder has approved the story and quote in `press.html`. Step 3
      can still leave the section out.
- [ ] You are ready to vet requests from `beta.html`. The page says you read
      each one and may email or call; it promises nobody a place.

## 1. Start from the live site

```bash
git switch main
```

```bash
git pull --ff-only
```

```bash
git status --short
```

The last command should print nothing.

## 2. Put in the legal name and a new effective date

The legal name goes wherever the site says who publishes it: the footer of
every page (`tools/partials/footer.html`), the top and Contact section of
`privacy.html` and `terms.html`, and “Made by” in `press.html`. Write it
exactly as it appears on the approved filing, including any comma before
“LLC”. Other mentions keep the plain studio name.

Put the two real values between the quotes on the first two lines, writing the
date like `March 3, 2031`, then run the whole block:

```bash
LEGAL_NAME='PUT THE EXACT LEGAL NAME HERE' \
EFFECTIVE_DATE='PUT THE DATE HERE' \
python3 - <<'EOF'
import datetime, html, os, pathlib, re
name, date = os.environ["LEGAL_NAME"], os.environ["EFFECTIVE_DATE"]
if "PUT THE" in name + date:
    raise SystemExit("Fill in the two values first.")
name = html.escape(name, quote=False)
now = "Strickland Digital Studios"
year = datetime.date.today().year
for f in [*pathlib.Path(".").glob("*.html"), pathlib.Path("tools/partials/footer.html")]:
    old = f.read_text()
    new = re.sub(rf"© \d{{4}} {now}\.", lambda m: f"© {year} {name}.", old)
    new = re.sub(rf"Effective [^·<]+ · Published by {now} ", lambda m: f"Effective {date} · Published by {name} ", new)
    new = new.replace(f"<p>{now}<br>", f"<p>{name}<br>")
    new = new.replace(f"<dd>{now}</dd>", f"<dd>{now}<br>Legal name: {name}</dd>")
    if new != old:
        f.write_text(new)
        print("filled in", f)
EOF
```

It should list all eight pages and the footer. Then, by hand, update “Credit
and legal name” in `BRAND.md`.

## 3. Only to leave the founder story out

This takes the whole “Why TallyBin exists” section out of the press page. It
stays in the git history for later.

```bash
python3 - <<'EOF'
import pathlib, re
p = pathlib.Path("press.html")
new, n = re.subn(r'<section class="section section-alt" aria-labelledby="story">.*?</section>\n\n?', "", p.read_text(), flags=re.S)
p.write_text(new)
print("sections removed:", n)
EOF
```

It should print `sections removed: 1`.

## 4. Check

```bash
python3 tools/build.py
```

```bash
python3 tools/check_site.py
```

This should end “All links, anchors and assets OK”.

```bash
grep -n '\[\[' *.html tools/partials/*.html
```

This must print **nothing**. Anything it prints is a blank that visitors
would see.

Read `privacy.html` and `terms.html` once from top to bottom:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/ and press Control-C in the terminal when done.

## 5. Publish

Pushing `main` is what changes the public site.

```bash
git commit -am "Put the LLC's legal name on the site"
```

```bash
git push origin main
```

GitHub Pages usually updates within a few minutes. The repository’s Actions
tab shows the progress. If nothing changes, check that Settings → Pages
still publishes from `main`, folder `/ (root)`.

## 6. Check the live pages

```bash
for p in "" features.html pricing.html beta.html press.html privacy.html terms.html support.html assets/brand/og-image.jpg; do curl -s -o /dev/null -w "%{http_code}  $p\n" "https://dstricklandsds.github.io/tallybin-site/$p"; done
```

Every line should start with `200`.

```bash
for p in "" features.html pricing.html beta.html press.html privacy.html terms.html support.html; do curl -s "https://dstricklandsds.github.io/tallybin-site/$p" | grep -o '\[\[[^]]*\]\]'; done
```

This should print nothing. Then, on a real iPhone:

- [ ] Open the home page and see the app preview play.
- [ ] Open `beta.html`, tap **Request to test**, and see a filled-in email.
- [ ] In TallyBin, open **Settings → About** and tap Privacy Policy, Terms of
      Use and Support.
- [ ] In TallyBin, open **Settings → Subscription** and tap Terms of Use and
      Privacy Policy on the plans screen.
- [ ] Send yourself the home page link in Messages and see the picture and
      title.

## If something is wrong

This undoes the latest commit on `main`:

```bash
git revert HEAD --no-edit
```

```bash
git push origin main
```

If the latest commit is the merge that published the new site, use
`git revert -m 1 HEAD --no-edit` instead.

## Addresses the app and App Store Connect use

Don’t rename these pages. The first three are built into the app.

| Where | Address |
|---|---|
| App: plans screen and Settings → Privacy Policy | `https://dstricklandsds.github.io/tallybin-site/privacy.html` |
| App: plans screen and Settings → Terms of Use | `https://dstricklandsds.github.io/tallybin-site/terms.html` |
| App: Settings → Support | `https://dstricklandsds.github.io/tallybin-site/support.html` |
| App: Help → Getting in touch | `support@stricklanddigitalstudios.com` |
| App Store Connect: Privacy Policy URL (required) | the `privacy.html` address above |
| App Store Connect: Support URL (required) | the `support.html` address above |
| App Store Connect: Marketing URL (optional) | `https://dstricklandsds.github.io/tallybin-site/` |
| App Store Connect: end of the app description | the `terms.html` and `privacy.html` addresses above |
| App Store Connect: License Agreement | Leave on Apple’s Standard EULA, which `terms.html` names |
| App Store Connect: App Privacy | Data Not Collected, to match `privacy.html` |

The seller name in App Store Connect should match the legal name on these
pages.

## Later, when TallyBin is on the App Store

The site says “Coming soon” in these places; change them to a download link:
the top and bottom of `index.html`, `tools/partials/footer.html` (then run
`python3 tools/build.py`), the sharing picture `assets/brand/og-image.jpg`
and its description in `tools/partials/head.html`. `pricing.html` also says
“when TallyBin launches” under the plans, and `beta.html` will need its
invitation closed.
