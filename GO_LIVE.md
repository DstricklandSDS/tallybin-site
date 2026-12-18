# Going live

What to do the day the LLC is approved, in order. Run the commands from the
root of this repository. This file is public, like everything here: keep
private notes out of it.

## Before that day

- [ ] The attorney has approved `privacy.html` and `terms.html`.
- [ ] Email sent from an outside account to
      `support@stricklanddigitalstudios.com` arrives, and a reply gets back.
- [ ] The founder story, quote, name and title in `press.html` are filled in.
      If they aren't ready, use step 3 to leave the section out.
- [ ] You are happy for people to write in from `beta.html`. The page
      promises a reply, and a TestFlight link when there is one.

## 1. Start from the right branch

```bash
git switch go-live-ready
```

```bash
git status --short
```

The second command should print nothing.

## 2. Fill in the legal name and the effective date

| Find | Replace with | Where |
|---|---|---|
| `[[Strickland Digital Studios LLC — confirm legal name]]` | The name exactly as it appears on the approved filing, including any comma before “LLC” | Footer of every page (`tools/partials/footer.html`), `privacy.html` and `terms.html` (top and Contact), `press.html` (fact sheet) |
| `[[EFFECTIVE DATE]]` | The day you publish, written like `March 3, 2031` | `privacy.html`, `terms.html` (top) |
| `© 2026` | The current year, if it has changed | `tools/partials/footer.html` |

Put the two real values between the quotes on the first two lines, then run
the whole block:

```bash
LEGAL_NAME='PUT THE EXACT LEGAL NAME HERE' \
EFFECTIVE_DATE='PUT THE DATE HERE' \
python3 - <<'EOF'
import datetime, html, os, pathlib, re
name, date = os.environ["LEGAL_NAME"], os.environ["EFFECTIVE_DATE"]
if "PUT THE" in name + date:
    raise SystemExit("Fill in the two values first.")
name = html.escape(name, quote=False)
blank = "[[Strickland Digital Studios LLC — confirm legal name]]"
for f in [*pathlib.Path(".").glob("*.html"), pathlib.Path("tools/partials/footer.html")]:
    old = f.read_text()
    new = old.replace(f'<span class="placeholder">{blank}</span>', name)
    new = new.replace(blank, name).replace("[[EFFECTIVE DATE]]", date)
    new = re.sub(r"© \d{4} ", f"© {datetime.date.today().year} ", new)
    if new != old:
        f.write_text(new)
        print("filled in", f)
EOF
```

Then, by hand, replace the placeholder note in `BRAND.md` (“Credit and legal
name”) with the real name.

## 3. Only if the founder story isn’t ready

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

Merging to `main` and pushing is what makes the site public.

```bash
git commit -am "Fill in the legal name and effective date"
```

```bash
git switch main
```

```bash
git pull --ff-only
```

```bash
git merge --no-ff go-live-ready -m "Publish the new TallyBin site"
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
- [ ] Open `beta.html`, tap **Email us to join**, and see a filled-in email.
- [ ] In TallyBin, open **Settings → About** and tap Privacy Policy, Terms of
      Use and Support.
- [ ] In TallyBin, open **Settings → Subscription** and tap Terms of Use and
      Privacy Policy on the plans screen.
- [ ] Send yourself the home page link in Messages and see the picture and
      title.

## If something is wrong

This puts the previous site back:

```bash
git revert -m 1 HEAD --no-edit
```

```bash
git push origin main
```

Run it only while the merge is still the latest commit on `main`.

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
