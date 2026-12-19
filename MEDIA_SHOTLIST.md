# Media shot list

Every screenshot and loop slot on the site, what to capture for it, and the
file name it must have. Drop finished files into `assets/media/` with exactly
these names and the site picks them up: no HTML changes needed. Until a file
exists, its slot shows a CSS mock-up of the app in TallyBin colours.

Run `python3 tools/check_site.py` to see which files are still missing.

## Before you shoot

- **Data:** a debug or profile build, Settings → load the demo inventory
  (`lib/data/demo_inventory.dart`): Harbor Lane Trades, 40 items, 3
  suppliers, Sam Rivera (admin, PIN 1111), Priya Shah (2222), Tom Becker
  (3333), two weeks of movements and one applied monthly count. Then, as
  Tom, finish the open blind count of Van 1 as a spot check with three
  variances (Shutoff valve 1/2 in counted 4, Junction box 4 in square 8,
  Cable ties 8 in (100) 18) and apply it. That gives the state the captured
  shots use:
  **eight** items at or below their threshold, six low (Copper elbow 3/4 in,
  Shutoff valve 1/2 in, PVC cement 8 oz, 14/2 NM-B cable 250 ft,
  Lever connector 3-port (50), AA batteries (24)) and two out of stock
  (Push-to-connect elbow 3/4 in, Circuit breaker 20A 1-pole). Back up that
  state once so every reshoot starts the same.
- **Plan:** Pro features show in several shots. Run with
  `--dart-define=TALLYBIN_FORCE_PRO=true` (debug/profile only), or a Pro
  StoreKit test purchase from Xcode. Never show a paywall or price in these.
- **Devices:**
  - iPhone 6.9″: iPhone 17 Pro Max simulator (or 16 Pro Max), portrait,
    1320 × 2868 px.
  - iPad 13″: iPad Pro 13-inch simulator, **landscape**, 2752 × 2064 px.
- **Status bar:** clean it first:
  `xcrun simctl status_bar booted override --time 9:41 --batteryState charged --batteryLevel 100 --cellularBars 4 --wifiBars 3`
- **Stills:** `xcrun simctl io booted screenshot shot.png`.
- **Loops:** `xcrun simctl io booted recordVideo --codec=h264 loop.mov`,
  Ctrl-C to stop. Record a second or two either side and trim. Make the last
  frame match the first where you can, so the loop doesn’t jump. The
  simulator recorder drops Flutter screen changes, so the three finished loops
  are built from full-resolution screenshots with crossfades instead.

## File formats and sizes

The device frame on the site is drawn in CSS, so capture the **bare screen**
(no device bezel). Images are cropped to the screen with `object-fit: cover`.

| Kind | Files | Size on disk | Pixel size |
|---|---|---|---|
| iPhone still | `<name>.webp` | under 200 KB | 660 × 1434 (half the capture) |
| iPad still | `<name>.webp` | under 200 KB | 1376 × 1032 (half the capture) |
| Loop | `<name>.mp4` (H.264), plus poster `<name>.webp` | each video under 2 MB | iPhone 660 wide, iPad 1376 wide, 30 fps, no audio |

The poster is the loop’s first frame. It is also what people with “reduce
motion” turned on see instead of the video, so it should make sense alone.

Suggested commands (needs `cwebp` and `ffmpeg`, e.g. from Homebrew; neither is
on this Mac yet):

```bash
cwebp -q 78 -resize 660 0 shot.png -o assets/media/NAME.webp
ffmpeg -i loop.mov -an -vf "scale=660:-2,fps=30" -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 28 -movflags +faststart assets/media/NAME.mp4
ffmpeg -i loop.mov -vf "scale=660:-2" -frames:v 1 frame.png && cwebp -q 78 frame.png -o assets/media/NAME.webp
```

Use `scale=1376:-2` and `-resize 1376 0` for iPad. If a video is over 2 MB,
raise `-crf` by 2 and try again, or shorten it.

## The iPhone and iPad switch

Every demo has an iPhone and an iPad picture, and the switch above it shows one
or the other. So each slot below needs both, showing the same thing. The second
picture keeps the name and adds the device: `low-stock-list-ipad.jpg`,
`count-loop-iphone.mp4`. Pictures added or retaken for the new logo (December
2026) are `.jpg`, because this Mac can read WebP but not make it. The two
scanning loops are drawn mock-ups in both frames until they are filmed on real
devices.

Retake both pictures whenever the app’s logo or layout changes. The logo shows
in the item list header, the sign-in screen and the lock-screen alert.

## Slots

13 slots: 9 stills and 4 loops (each loop is an `.mp4` and a `.webp` poster).

### 1. `hero-loop` — loop, iPhone 6.9″, light
**Page:** home, hero. **Files:** `hero-loop.mp4`, `.jpg` (done).
**Screen:** Items list, All filter, signed in as Sam.
**Action (8–10 s):** start on the item list → tap − on Copper elbow 1/2 in →
remove 3 with reason **Used** (22 → 19) → back on the list, where it now shows
19 and the low warning (its threshold is 20).
**Poster:** the item list before the change.

### 2. `scan-loop` — loop, iPhone 6.9″, dark
**Page:** home, “Scan to find. Scan to adjust.” **Files:** `scan-loop.mp4`, `.webp`.
**Action (5–7 s):** scanner open over the Thread seal tape 1/2 in barcode
(2000000000084) → item sheet appears (Van 1, 40 in stock) → tap −5 → reason
**Used** → confirm; the sheet shows 35.
**Poster:** the scanner with the item sheet up.
Tip: in the simulator, show the barcode by dragging a PNG of it onto the
camera feed, or record this one on a real iPhone with the same data.

### 3. `alert-lockscreen` — still, iPhone 6.9″, dark (lock screen)
**Page:** home, low-stock alerts. **File:** `alert-lockscreen.jpg`.
**Screen:** the lock screen with TallyBin’s daily low-stock digest: “8 items
are running low”, naming Push-to-connect elbow 3/4 in, Circuit breaker 20A
1-pole, 14/2 NM-B cable 250 ft and 5 more. Set the alert time a minute ahead
in Settings, lock the simulator and wait. Time 9:41 or the alert time.

### 4. `count-variances` — still, iPhone 6.9″, light
**Page:** home, counts. **File:** `count-variances.webp`.
**Screen:** the Van 1 spot check by Tom (blind count, 7 counted, 3 off,
−2 net units) with the Variances (3) tab open: Shutoff valve 1/2 in −2,
Junction box 4 in square −1, Cable ties 8 in (100) +1. Captured after applying
(“This count wrote 3 adjustments to item history”).

### 5. `scan-new-item-loop` — loop, iPhone 6.9″, light
**Page:** features, Barcode scanning. **Files:** `scan-new-item-loop.mp4`, `.webp`.
**Action (6–8 s):** scan a barcode that isn’t in the inventory (any `29…`
code) → “not found, create item?” → tap create → the new-item form opens with
the barcode filled in → type a name (“Pipe strap 1/2 in”) → stop before saving.
**Poster:** the “create item with this barcode” prompt.

### 6. `adjust-history` — still, iPhone 6.9″, light
**Page:** features, Stock adjustments. **File:** `adjust-history.webp`.
**Screen:** item detail for Silicone sealant clear 10.1 oz: on-hand quantity
and the history list, each movement with its reason and time. (Item history
doesn’t show names; those are in Activity.)

### 7. `low-stock-list` — still, iPhone 6.9″, dark
**Page:** features, Low-stock alerts. **File:** `low-stock-list.jpg`.
**Screen:** the item list as opened from the notification: filtered to low
stock, with low and out-of-stock items marked. (The iPhone list doesn’t show
thresholds.)

### 8. `count-loop` — loop, iPad 13″ landscape, light
**Page:** features, Stock counts. **Files:** `count-loop.mp4`, `.webp` (done).
**Action (8–11 s):** a new blind count of Van 1 (the open one was applied for
the shots above) → enter 18 for Compression coupling 1/2 in → enter 3 for
Shutoff valve 1/2 in → saving it shows −1, “Expected 4, counted 3” → Finish →
stop at “Apply this count?” with 2 of 7 counted. Hide the number pad.
(The app has no separate review screen; variances show as each item is saved.)
**Poster:** item 1 of 7 with 18 entered, expected hidden.

### 9. `supplier-detail` — still, iPhone 6.9″, light
**Page:** features, Suppliers (Pro). **File:** `supplier-detail.webp`.
**Screen:** Northgate Plumbing Supply: contact Dana Okafor, phone
(555) 010-0142, email, notes, and the items bought from them with the low
ones flagged (Push-to-connect elbow 3/4 in, Copper elbow 3/4 in, PVC cement).

### 10. `team-pin-loop` — loop, iPad 13″ landscape, dark
**Page:** features, Team users (Pro). **Files:** `team-pin-loop.mp4`, `.jpg` (done).
(Built from full-resolution screenshots with crossfades: the simulator
recorder dropped the Flutter screen changes on this one.)
**Action (8–10 s):** sign-in screen with Sam, Priya and Tom → tap Priya →
enter PIN 2222 → adjust any item (+10, reason **Received**) → open Activity:
the new line shows “Priya”, above earlier lines by Sam and Tom.
**Poster:** the sign-in screen with the three people.

### 11. `reports-ipad` — still, iPad 13″ landscape, light
**Page:** features, Reports and CSV. **File:** `reports-ipad.webp`.
**Screen:** the Reports screen: the six report cards (Stock on hand, Low
stock and reordering, Expiring stock, Dead stock, Movement history, Count
variances), each with its summary line and Export control. With the
captured demo state, Low stock and reordering reads “8 items short · 3
suppliers”. (The app has no separate grouped-by-supplier view on screen;
the grouping is in the exported CSV.)

### 12. `backup-share` — still, iPhone 6.9″, dark
**Page:** features, Backups. **File:** `backup-share.jpg`.
**Screen:** the iOS share sheet with the backup file, open over the item list.
No real contacts or AirDrop names in the share sheet: use a fresh simulator.

### 13. `privacy-help` — still, iPhone 6.9″, light
**Page:** features, Privacy. **File:** `privacy-help.webp`.
**Screen:** in-app Help → “Where your data lives” (or the nearest help page
saying data stays on the device and nothing is sent to a server).

## Other images

- `assets/brand/og-image.jpg` (1200 × 630) is the social preview. It uses
  brand artwork only; regenerate it with `swift tools/make_brand_pngs.swift`
  if the tagline changes.
- No App Store badge artwork is used yet. When the app is live, add Apple’s
  official “Download on the App Store” badge (from Apple’s marketing
  resources, unmodified) and the store link in place of the “Coming soon”
  pills on the home page.
