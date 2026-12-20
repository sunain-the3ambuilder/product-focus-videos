# Edge cases: what to do when things aren't simple

Every skill in the pack follows this file when a request doesn't fit the normal path. The rule behind all of it: **never fake the product, never guess silently, ask once, then keep going with the best honest option.**

## The product

| Situation | What to do |
|---|---|
| **Only an idea, no product yet** | Say plainly that a product video needs the real product. Offer what's honest: a founder talking-head reel about the problem and the plan ("I'm building…"), a text reel, or a waitlist reel with no app screens. Never draw app screens |
| **Only a Figma file** | Figma frames are designs, not the product. Use them only in a reel that says they are designs ("Here's what I'm designing"), never as a working app. Offer to wait for a build |
| **Product still in development** | Show only what runs today (a dev build, a TestFlight build, the local dev server). Label nothing as live that isn't. Build-in-public reels ("Day 12 of building…") fit best |
| **Web app behind a login** | Ask for a test account with realistic test data. Never use a real customer's account. Never type the user's own password for them; they sign in once in the browser and Claude records after that |
| **A live site but no repo** | Fine: read the site for the brand, capture it with Playwright. Ask for brand files (logo, colours) only if the site doesn't show them |
| **A repo but no live site** | Run it locally with the repo's own dev command. If it won't start, say what failed and ask for the fix or a recording; never mock it up |
| **Desktop app** | Record the app window (`screencapture -v` on macOS, OBS elsewhere) with a test account; crop to the window |
| **Android as well as iOS** | Ask which platform the reel is for. Use the emulator (`adb shell screenrecord`) or the user's Android recordings. Don't show iOS screens in an Android reel |
| **A feature needs a real device** (shields, notifications, camera, widgets, purchases) | Ask for a phone screen recording of that moment (`PRODUCT-TYPES.md`, Route B) |
| **Several products** | One kit per product. Ask which product; load only its brain, cast and voices |

## Reference reels

| Situation | What to do |
|---|---|
| **No reference reel** | Pick a format from `REEL-FORMATS.md` that fits the product and the assets, and say why in one line. Or run `product-focus-research` to find references |
| **Instagram link needs a login or won't download** | Try `yt-dlp` once. Then the user's signed-in browser, read-only, with their OK. Then ask the user to save it (Share → Download, or a screen recording) and drop the file in. Never ask for their password |
| **Private account or deleted reel** | Ask for a screen recording, or a description of what they liked about it |
| **TikTok or YouTube Shorts link** | Same steps; `yt-dlp` handles both. Note the platform's own text and sound conventions in the breakdown |
| **The reference uses a song** | Never copy or rip the song. Note the mood and tempo. In `POST.md`, tell the user to add a song from Instagram's audio picker when posting (Creator accounts only), or use composed music |
| **The reference is from a direct competitor** | Fine for structure. Never copy their words, their mascot, their look, or show their app |
| **The reference breaks a rule** (swearing, fake stats, health claims, a fake customer) | Keep the structure, drop what breaks the rule, and say so |
| **The reference shows a feature claim your product doesn't or mustn't make** (for example sending only happy customers to Google, which is review gating) | Check every feature beat against the product's rules and the platform's policies. Drop the claim and rebuild the beat around what the product really does, and tell the founder why |
| **The reference needs something the user doesn't have** (a face on camera, two actors, a location) | Offer the closest honest swap: their avatar, their mascot, text on screen, or one person twice |

## Voice and presenters

| Situation | What to do |
|---|---|
| **No ElevenLabs key or connector** | Offer, in order: a free local voice from the pack (`granite`, `harbor`, `marigold`… see `SOUND.md`), the founder's own recorded voice, or text and music only. Don't stall |
| **Credits running out** | Estimate the cost before generating. If the job won't fit, say what's left and the cost to finish, and offer a shorter script or the free voice. Never retry a paid generation just to retry; re-take only the line that failed |
| **ElevenLabs free plan** | It's non-commercial. Tell the founder to upgrade before a reel runs as an ad or paid post |
| **A language other than English** | Ask for the language of the voice and of the captions (they can differ, for example Hindi voice with English captions). Use a voice that speaks it natively, transcribe with that language set, and have the founder check one line before the full render |
| **No avatar or mascot yet** | Offer: no presenter (product and text), the founder's cartoon avatar from one photo (`product-focus-avatar`), an original mascot (`product-focus-cast`), or the founder on camera. Never borrow a famous or another brand's character |
| **A 3D mascot** | Use only the approved model; never redraw or recolour it. Render stills for approval first, then a clip library once (`ASSET-LIBRARY.md`); reels are assembled from it, never rendered whole |
| **A video would render or generate something again** (3D frames, a voice line, avatar poses, a screen cut) | Check the asset library first (`asset_lib.py get` or `plan`) and reuse a match. Make only what's missing, save it there, and never keep heavy assets in `/tmp` |
| **A local or cloned voice runs on or sounds wrong** (made-up words after a short line, a shifted pitch that no longer sounds like the voice) | Whisper every take, trim at the last expected word, re-take only the bad line, and don't pitch-shift without asking (`SOUND.md`, "Local and cloned engines") |
| **A voice to clone that isn't clearly the user's own** (from ElevenLabs, a reel, a creator, or a file whose notes say it's fine) | Don't clone it. Check the source: a script they never read, or a voice service's file name, means it isn't theirs. Offer a local voice, or their own 10–30 s recording (`SOUND.md`) |
| **Avatar of someone else** | Only with that person's clear consent |

## Output

| Situation | What to do |
|---|---|
| **9:16 reel, Short or TikTok** | 1080×1920, 30 fps; keep text in the safe zone (x 60–1020, y 285–1635) |
| **1:1 feed post** | 1080×1080; move captions up from the bottom; check the hook reads in the grid |
| **4:5 feed post** | 1080×1350; same checks |
| **16:9 product video** | 1920×1080; `product-focus-product-video`; make a 9:16 cut too if asked |
| **App Store preview** | Use Apple's exact sizes for each device class (check Apple's current App Preview spec before rendering; for example 886×1920 portrait for 6.5" and 6.9" iPhones), 15–30 s, only footage captured from the app itself, no hands or devices around it. Google Play uses a YouTube link instead |
| **Private data in a recording** (names, emails, notifications, other people's posts, contacts) | Crop or cut it. Never blur a product screen into something else, and never paint over UI text. If it can't be cut cleanly, ask for a new recording |
| **A render fails halfway** | Frames are numbered by absolute frame (`f%05d.png`), so re-run `render-film.mjs` for only the missing range, then mix again. Check the frame count before mixing. For long renders, split into parallel ranges in the same folder |
| **The mix fails the loudness or still check** | Fix and re-check (`check.sh`); never deliver a file that failed a check without saying which check and why |

## Slideshows

| Situation | What to do |
|---|---|
| **"Post this slideshow for me"** | Only through the user's own Appeeky or Postiz account. Show the slides, caption, account and time, and post after a clear yes to that exact slideshow (`product-focus-slideshow`) |
| **No Appeeky or Postiz key** | Save the pictures and caption to a folder; they post from their phone and add a sound there. Never ask for a key in chat |
| **Words cut off inside a picture on a slide** | The tool crops pictures to about 5:3. Fit the capture first with `tools/slide_card.sh` |
| **A slideshow as a Reel or Short** | `video` makes a silent 9:16 MP4. They add a sound in the app, or add a voice and composed music and run `check.sh` |
| **"Make it go viral" or a promised number of views** | Never promise views. Make the hook specific, post, read the numbers, change one thing at a time |

## New users

| Situation | What to do |
|---|---|
| **First install, nothing set up** | Run the installer; it checks the tools and prints the exact install commands. Then the first prompt: Claude builds the brand brain and asks the kickoff questions |
| **Missing tools** (ffmpeg, Node, Playwright, Python packages, yt-dlp, Whisper, Rhubarb, Blender) | Say exactly what's missing, what it's for, and the install command. Install only after a yes. Continue with what works (a script and plan need no tools) |
| **Not a developer** | Explain each step in one plain line. Offer to run commands for them. Never assume they know git or a terminal |
| **What Claude asks before it starts** | The kickoff questions in `WORKFLOW.md` §1, plus the product kind (`PRODUCT-TYPES.md`), in one message with a suggested answer for each. Never more than 8 at once |
