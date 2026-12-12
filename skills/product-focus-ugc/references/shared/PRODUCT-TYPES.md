# What to ask for, by kind of product (website, mobile app, and the rest)

Every video needs the **real product** on screen. How Claude gets it depends on the kind of product. Find the kind first (from the repo, the link, or one question), then follow its row. Ask only for what's missing.

## The short version

| Kind of product | The user gives | Claude does | Real screens come from |
|---|---|---|---|
| **Website or web app** | The live link, the GitHub repo link (or the folder), reference reels if any, a test login if pages are behind sign-in | Reads the repo and the site for the brand, picks the voices and format, writes, captures, builds | Playwright recordings of the live site or local dev server |
| **Mobile app (iOS, Android, Flutter, React Native)** | The repo or folder, the store link, and **one of two routes** (below) | Same, plus building or driving the app | Route A: the Simulator or emulator. Route B: the user's phone screen recordings. Often both |
| **Desktop app** | The repo or the installed app, a clean test account | Drives the app and records the window | macOS `screencapture -v` or OBS, cropped to the window |
| **Command-line tool or developer product** | The repo, the install command | Records a real terminal session | asciinema or a terminal recording, rendered to frames |
| **Physical product or service** | Photos and videos the user owns, the website | Builds from their footage and site | Their own footage; Claude never generates the product |

## Website or web app

**The user gives:** the site link, the GitHub repo link (or the local folder), and any reference reels they like. That's enough to start.

**Claude does, in order:**

1. **Reads the repo and the live site** for the name, what's live today, colours, fonts, logo and tone, and fills the brand brain. Only real blanks become questions.
2. **Picks the voices and the format itself** from the audience and the reference reels (`voices.json`, `REEL-FORMATS.md`), and says why in one line. The user can change them.
3. **Captures the real product with Playwright:** the live site, or the local dev server (`npm run dev` or the repo's own command). Sign-in pages need a test account, never a real customer's. Record each step as its own short clip at the video's size (390×844 phone viewport for 9:16, 1920×1080 for 16:9).
4. **Reference reels** go through `product-focus-replicate` (one) or `product-focus-research` (several).
5. Builds, self-reviews and delivers, then asks for notes.

**Ask only if missing:** a test login, which pages must not appear, the CTA (link, keyword).

## Mobile app

Offer both routes and recommend one. Many reels use both: the Simulator for the app's own screens, phone recordings for what the Simulator can't show.

### Route A · Claude drives the Simulator or emulator (no work for the user)

**Needs:** a Mac with Xcode (iOS) or Android Studio (Android), the app's repo, and a build that runs on the Simulator.

- **iOS:** build for the Simulator (`xcodebuild … -sdk iphonesimulator`; Flutter: `flutter build ios --simulator`), boot a device, install, launch, set a clean status bar (`xcrun simctl status_bar booted override --time 9:41 --batteryLevel 100`), drive each flow, and record each step: `xcrun simctl io booted recordVideo --codec=h264 step.mp4`. The `ios-simulator-skill` (see `SKILL-MAP.md`) helps with taps and builds.
- **Android:** run the emulator, `adb shell screenrecord /sdcard/step.mp4`, then `adb pull`.
- Use a test account and test data, never real customer data.

**The Simulator can't show** things that need a real device: Screen Time and Family Controls shields, other apps' notifications, the camera, widgets on a real home screen, Live Activities, purchases. For those, use Route B.

### Route B · The user records their phone (most real, works for everything)

**Needs:** the user's phone and 2 minutes per flow.

Tell the user exactly what to record, as a numbered list, for example: "1. Open the app → start a task (10 s). 2. Open Instagram while it's blocked (10 s)." And how:

- **iPhone:** Control Centre → Screen Recording. **Android:** Quick Settings → Screen record.
- Turn on Do Not Disturb, clear notifications, hide personal names and photos.
- Record each flow as its own clip, 10–30 s, slower than normal.
- Send the files (AirDrop, a shared folder) and say which is which.

Claude cuts the clips, crops the status bar, and checks every frame for private details.

**Which to recommend:** Route A when the flows are the app's own screens and the app builds on this computer. Route B when the reel needs something only a real phone shows, when the app won't build here, or when the user wants it most real. Say which shots need Route B.

## When the user gives only reference reels

Ask for the product first (link, repo or store page). Without the real product there's nothing to show; never draw the UI instead.
