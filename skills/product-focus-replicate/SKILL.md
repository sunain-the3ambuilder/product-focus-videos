---
name: product-focus-replicate
description: Remake a viral Instagram reel (or TikTok or YouTube Short) for your own product from a link. It fetches the reel, transcribes it, breaks it down frame by frame (hook, music, visuals, cuts, middle, CTA), names its format, then rebuilds the same structure with your real product screens, your mascot or avatar and your voices, never the creator's footage, words or audio. Gives you the breakdown and a beat table to approve before it builds, then the finished 9:16 file and a POST.md. Use when someone pastes a reel link and says "make this for my product", "replicate this reel", "remake this for my app", "make our version of this", or sends several links to turn into reels.
---

# Replicate a reel for your product (from a link)

**What you get:** a new reel with the same format, hook style, pace, transitions and kind of CTA as the reel you sent, made only from **your** product, characters, voices and sounds.

**Copy the structure, never the creative.** Never reuse the creator's footage, art, characters, exact lines, original audio or look. Never put their frames in a deliverable or a public repo.

Read first: `references/shared/RULES.md`, `WORKFLOW.md`, `REEL-FORMATS.md`, `INSTAGRAM-POSTING.md`, `SOUND.md`, and the product's kit (`START-HERE.md`, `brain/`) if one exists. No kit yet? Offer `product-focus-kit` first; it takes two minutes and means you never ask the same questions twice.

## 1 · Ask first (one message, a suggested answer for each)

Skip every question the kit, the brain or the message already answers.

1. **The link(s).** One reel, or several? (For 5 or more, run this skill once per reel after `product-focus-research` has ranked them.)
2. **The product.** Which product, and where is its kit or repo? What should the viewer do after watching (download, comment, follow)?
3. **Real screens.** Which moments of the product does this reel need, and do recordings exist? If not: can you record them on your phone (Control Centre → Screen Recording, Do Not Disturb on), or may I capture them (iOS Simulator, Android emulator, or a web app with Playwright)?
4. **Who presents?** Your mascot (2D or 3D), your cartoon avatar, you on camera, text only, or two versions (for example mascot and avatar)? Suggest what the reference used.
5. **Voices.** Which voice for each presenter (see `voices.json` and the kit), or no voice? Suggest the closest match to the reference's energy.
6. **Where it posts.** Which account(s), Creator or Business (Business can't use trending songs), any Collab, and the CTA keyword. Who sends the link to commenters?
7. **Anything to avoid.** Promises you can't keep (for example "new reel every day"), words, topics, features that aren't live.
8. **Budget and gate.** Voice or render credits I may spend, and whether you want to approve the beat table before I build (recommended).

## 2 · Fetch the reel (privately)

- Keep everything in a private, git-ignored research folder (the kit's `research/refs/`, never a public repo).
- **Ask before downloading** (say the file and the source). Then try, in order:
  1. `yt-dlp -o "research/refs/%(id)s.%(ext)s" --write-info-json <link>` (public reels; needs ffmpeg).
  2. If Instagram blocks it, the user's own signed-in browser, read-only, to save the video.
  3. Ask the user to save it (Share → Download, or a screen recording) and drop the file in.
- Save the facts from the `.info.json` or the page: creator, views, likes, comments, length, music credit, posted date. Like rate far below the account's usual = probably a paid boost (`REEL-FORMATS.md`).
- **Delete the downloaded video when the remake ships.** Keep only your written breakdown.

## 3 · Transcribe

- `faster-whisper` (model `small`, English or the reel's language, `word_timestamps=True`), or `mlx_whisper` / `openai-whisper`. Save the segments and the words with their times.
- **Music-only reels:** the transcript is usually made-up words. If the speech has no clear voice in the audio check below, mark the reel "text and music only" and read the on-screen text from the frames instead.

## 4 · Break it down, frame by frame

Run these, then **look at every image yourself**:

```bash
# first frame on its own (often a cover with its own text)
ffmpeg -v error -ss 0 -i in.mp4 -frames:v 1 first.jpg
# the hook up close: frames at 0.2 s, 1.0 s and 2.2 s
for t in 0.2 1.0 2.2; do ffmpeg -v error -ss $t -i in.mp4 -frames:v 1 hook_$t.jpg; done
# contact sheet: one frame every 1.5 s (24 frames cover 36 s; raise the tile count for longer reels)
ffmpeg -v error -i in.mp4 -vf "fps=1/1.5,scale=270:-1,tile=6x4" -frames:v 1 sheet.jpg
# cuts: count them per 10 s
ffmpeg -i in.mp4 -vf "select=gt(scene\,0.30),showinfo" -f null - 2>&1 | grep -c pts_time
# loudness
ffmpeg -i in.mp4 -af ebur128 -f null - 2>&1 | tail -12
```

**Is there music under the voice?** Measure the quietest 50 ms windows of the audio (RMS). Below about −40 dB means voice only; higher means a music bed sits under it.

Write the breakdown as one table row (template: `references/templates/reel-breakdown.md`):

| Format | Hook (0–3 s, spoken and on screen) | Music and audio | Visuals and animation | Transitions and pace | Middle beats | CTA | Why it works |
|---|---|---|---|---|---|---|---|

Name the format from `REEL-FORMATS.md`.

## 5 · Write your product's version

- **Keep:** the format, the length (within 20%), the number and order of beats, where captions sit and how they look, when overlays appear, the kind of CTA.
- **Replace:** every line with a new line about your product; every visual with your cast and **real** product screens.
- Write a beat table: time range, the line, who says it, what's on screen (recording name + timestamp).
- Write 3 hook options. Score them with `ig-reel`'s hook scorer if it's installed (aim for 60+), and say the score.
- **Honesty check:** every claim must be true for the product today. No invented numbers, reviews, results or health claims. No "Day 1" or "see you tomorrow" unless the founder will really post daily.
- **Check the reference's feature claims against your product's rules** before copying a beat. A competitor's reel can show a feature your product doesn't have or mustn't have. For example, "4–5★ go to Google, 1–3★ come to you privately" is review gating, which Google's review policy forbids. Never copy a claim your product doesn't, or mustn't, make; rebuild the beat around what it really does.
- Two versions (for example mascot and avatar)? Same beats and screens, a voice and a caption each.

## 6 · Show it before building

Post the breakdown, the beat table, the cast and voices, the real screens you will use, and the credit cost. **Build only after a yes** (or straight away if the founder chose full auto in the kit).

## 7 · Build

0. **Library first:** list the assets the beats need and run `asset_lib.py plan` (`ASSET-LIBRARY.md`). Reuse what's saved; make only what's missing, and save it.
1. **Voice:** reuse saved takes, or generate the lines (ElevenLabs or the brand's voice). Transcribe the result with word timings; captions come from these times.
2. **Real screens:** cut the clips you need, crop status bars, check every frame for private details (names, notifications, other people's posts).
3. **The presenter:**
   - 2D mascot or cartoon avatar: `product-focus-avatar` (lip-sync from the voice).
   - 3D mascot: the approved model only (`CAST.md`, "3D mascots"). Use clips from the library and assemble with `tools/clip_reel.py`; render only a missing clip (about 5 min), never the whole reel.
   - Founder on camera: a shot list, then `product-focus-founder-edit`.
4. **Compose:** captions, app cards, sounds and music in the pipeline (`PIPELINE.md`, `SOUND.md`), or Remotion if the founder uses it.
5. **Export:** 1080×1920, 30 fps, H.264, AAC, −14 LUFS, true peak −1 dB.
6. **Write `POST.md`** (`INSTAGRAM-POSTING.md`): caption, cover frame, sound note, accounts, Collab, slot, first comment.

## 8 · Check, deliver, record

- Run `tools/check.sh`, watch the export start to finish, look at the frame sheet, transcribe the final mix, grep for banned words.
- Put it side by side with the reference: same shape, none of its content.
- Deliver privately. Never post.
- Add the reel to the kit's `reels/REELS-LOG.md` (done, file path, accounts, slot) and the breakdown to `research/BREAKDOWNS.md`. After posting, add the 48-hour numbers.

## Several links at once

Make a numbered list of the links, fetch and break down each one (steps 2–4), then write a playbook: each reel's format, its product version in two lines, and the order to make them (cheapest and strongest first). Use `product-focus-research` for this; it uses this skill for each reel.
