# Product Focus Videos: everything in one file

Generated from `skills/`. Upload this to a chat that cannot load skills, then paste the prompt in START-PROMPT.md.


---

# Get started with Product Focus Videos

You've installed the skills (`./install.sh` or the one-line install). Open **Claude Code** or **Codex** **inside your product's folder** (the repo of the app the videos are about), then paste one of the prompts below.

**Claude does the work itself:**

- reads your repo and live site;
- captures your real product;
- writes the script;
- generates the voices;
- composes the music;
- renders, checks and fixes.

**You answer a few questions once and approve at the points you choose.** Once you approve a video, its pattern is saved in `video-brain/STYLE-LOCK.md`, and every later video in that format follows it.

---

## 0 · Not installed yet? Let Claude install it

Open Claude Code (or Codex) in your product's folder and paste:

```
Install the Product Focus Videos skills from https://github.com/sunainuxdesigner-web/product-focus-videos
Run its one-line installer: gh api repos/sunainuxdesigner-web/product-focus-videos/contents/install.sh -H "Accept: application/vnd.github.raw" | bash -s -- --yes --start none
Then tell me what it installed and which video tools are missing (and how to get them).
After that, use the product-focus-videos skill: read it, look at the product in this folder, and ask me your first questions before making anything.
```

If the `/product-focus-…` commands don't appear, restart Claude Code (`/exit`, then `claude`).

---

## 1 · The first prompt (use this once per product)

```
/product-focus-videos

Get ready to make videos for the product in this folder.
1. Read the product-focus-videos skill and everything in its references (rules, workflow, cast, craft, pipeline, sound, voices, skill map, templates).
2. Build the brand brain (video-brain/BRAND-BRAIN.md) from this repo and the live site [YOUR URL]: name and pronunciation, colours, fonts, logo, who it's for, what's LIVE today and what isn't. Never guess.
3. Check for video-brain/CAST.md (characters/mascots) and video-brain/STYLE-LOCK.md (approved patterns) and load them if they exist.
4. Work out what kind of product this is (website, mobile app or other; see PRODUCT-TYPES.md), find where the real product can be captured, and test one capture.
5. Check the video tools and the voice options you can use (connector, API key or a free local voice).
6. Ask me the kickoff questions you can't answer yourself — in one message, with a suggested answer for each — including characters (do I have any, or should you create one?), voice, how much you should do on your own, and my credit budget.
Then reply "done" and ask which video to make first.
```

In Codex or another tool without slash commands, drop the first line. It starts with "Use the product-focus-videos skill." instead.

**A website or web app?** Add: "My product is a website: [live link], repo: [GitHub link]. Reels I like: [links or none]. Pick the voices and the format yourself and tell me why."

**A mobile app?** Add: "My product is a mobile app: repo [link or this folder], store link [link]. Tell me which screens you can record in the Simulator and which ones I should record on my phone."

---

## 2 · Prompts for each kind of video

These work any time after the first prompt. Fill in the brackets, or leave them out and Claude will ask.

### 📱 Instagram reel / Short / TikTok

```
/product-focus-reel
Make an Instagram reel for [product] aimed at [who]. Family: [character skit with our cast / real customer moment / founder talking head / faceless explainer / numbered list — or suggest one]. Idea: [one line, or "suggest three"]. Language: [ ]. CTA: [Comment WORD / follow / link].
Ask me anything the brain, cast and style lock don't answer, then build it, self-review it, and send me v1.
```

### 🎬 Product video

```
/product-focus-product-video
Make a [30 / 60 / 90] s product video for [product] showing [feature or flow], with [customer type] as the hero. Cuts: [16:9 + 9:16]. Voice: [narrator / founder / cast character / none]. End card: [URL or QR].
Only the real product on screen. Ask what's missing, then build, self-review and send me v1.
```

### 📈 Investor video

```
/product-focus-pitch
Make an investor video for [product]: [a 75–90 s cold-email cut / a full 2–4 min film]. Founders: [names and roles], raw takes in [folder] (or write us a shot list). Numbers we can show, with sources: [ ]. Ask: [show it or not].
Founders open it, hook in 30 s, close on "Let's talk". Ask what's missing, then build it.
```

### 💼 Founder video for LinkedIn / X

```
/product-focus-linkedin-x
Make a founder video for LinkedIn and X about [story or lesson] — [Day N of our series / a one-off]. Footage: [folder], or write us a shot list and we'll record it. Write the post text too.
```

### ✂️ Edit our raw founder footage

```
/product-focus-founder-edit
Edit the raw footage in [folder] into [a 60 s founders reel / a LinkedIn episode / an insert for the investor video]. Keep: [lines]. Cut: [anything]. Transcribe everything first and show me the chosen lines before cutting.
```

### 🧠 Plan first (ideas, hooks, scripts, a series)

```
/product-focus-strategy
Plan a [reel series / content month / launch] for [product] aimed at [who]. Give me 3 series ideas, 3 hooks each, and a full script sheet for the best episode. Nothing rendered yet.
```

### 🧑‍🎨 Your own cartoon avatar (from one photo)

```
/product-focus-avatar
Turn me into a talking cartoon presenter for [product]. Ask me your questions first. Give me the prompts one at a time: the 8-pose sheet (outfit: [a plain t-shirt in our colour]), then the mouth reference, then one talking strip per pose; I'll make them in [ChatGPT / Gemini / Canva] and save them. Then make every pose talk, lip-sync my lines in the [voice] voice, add blinks, and make a 40–50 s animated explainer reel: the payoff on frame 1, open loops, "Comment [WORD]" at the end. Show me 6 stills before the full render.
```

Every prompt for the image AI, step by step with examples: [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).

### 🤳 UGC video (creator style)

```
/product-focus-ugc
Make a UGC-style video for [product] for [audience]. Ask me your questions first: which way (my cartoon avatar, an AI creator through my [provider] key, or me on camera), the hook, the voice and the budget. Write 40 hooks and pick the best 5. Keep it a demo, never a testimonial.
```

### 🖼️ TikTok slideshow or Instagram carousel

```
/product-focus-slideshow
Make a slideshow about [topic] for [who], for [TikTok / Instagram / both]. It's posted by [me / the product's account]. Use these real screens: [folder, or "capture them"]. Last slide: [search our name / follow / comment WORD]. Ask me your questions first, show me the looks to pick from, then the slides. Save them to a folder I can post from my phone.
```

### 🔁 A reel like one you saw (from a link)

```
/product-focus-replicate
Make this reel for [product]: [link]. Presenter: [my mascot / my cartoon avatar / me / text only / two versions]. Voice: [name, or "pick one"]. Ask me your questions, then show me the breakdown and the beat table before you build.
```

### 🔎 Study a niche and plan reels

```
/product-focus-research
Find what's working for [kind of product] on Instagram. Start from these accounts or reels: [handles or links]. Break down the top [10 / 50], and give me a playbook of reels for [product], cheapest and strongest first.
```

### 🗂️ A private kit for a product (so every new chat remembers it)

```
/product-focus-kit
Set up a private reel kit for [product] in [folder]. My reels are in [folder], recordings in [folder], mascot in [folder]. Make it a private GitHub repo: [yes / no].
```

### ⚡ One prompt for a fast animated reel

```
/product-focus-reel
Make a 9:16, 40 s animated explainer reel about [product] for [audience], presented by [my avatar / a character / no presenter]. Hook: [the payoff in one line], on screen from frame 1. Then 2–3 doubts crossed out and answered with proof, how it works, and "Comment [WORD]" (+ [link] on the last frame). Effects from MOTION-EFFECTS.md, something changes every second, a ducked 120 bpm bed with one sound per event, −14 LUFS. Ask me your questions first, and show me 6 stills before the full render.
```

---

## 3 · Characters and mascots

Characters are saved per product in `video-brain/CAST.md`. Every video uses the cast of the product it's for, and casts never mix between products.

**No characters yet?** Claude asks: *do you already have characters or a mascot? If not, do you want one?* Answer with one of these:

- "No characters": nothing is added.
- "We have them, files are in [folder]": your art is used as it is, never redrawn.
- "Create one for us: a [kind], [personality]": Claude designs three original options in code, you pick one, then it makes poses, a voice audition and a screen test.
- "Not sure": you get three ideas to pick from.

### Add a character (the first one, or another one later)

```
/product-focus-cast
Add a character for [product]: [name], a [kind: cartoon person / animal / 3D mascot / object] who is the [sceptic / believer / guide / narrator]. Art is in [folder] — or create an original one for us (show me three designs first). Audition 2–3 voices for them within [credit budget], then make a 10–15 s screen test with the rest of the cast and the real product.
```

### Use the cast in a video

```
/product-focus-reel
Episode [N] of [series] with [character A] and [character B] from the [product] cast: [situation]. Follow the style lock.
```

**Several products, each with its own mascots:** start every request with the product name, for example "For [product B], …". Claude loads only that product's brain, cast and style lock.

---

## 4 · Improving and locking

```
v[N] notes: [what's wrong, in your words]. Fix these, self-review again, and send v[N+1] with a one-line changelog.
```

```
Approved. Lock this as the pattern for [format/series] in video-brain/STYLE-LOCK.md and use it for every future [format] video.
```

```
Change the lock: [value] → [new value], because [reason]. Apply it from the next video on.
```

---

## 5 · A video you like ("make one like this")

To **remake** it for your product, use `/product-focus-replicate` (above). To only **learn** from it:

```
Analyse this video for structure, pacing and sound only — not its footage, music or look: the hook (frame 0, first words, time of the first word), the beat sheet with timestamps, cuts a minute and the longest still stretch, the music and its level, every sound effect and what it marks, the voice, and the CTA. Then tell me the one or two techniques worth using for [product], write the brief, and wait for my OK. Keep the analysis private and delete any download afterwards.
```

---

## 6 · In a chat without skills (claude.ai, ChatGPT, Gemini …)

Upload `PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`, your brand files, product screenshots or recordings, and any founder footage. Then paste:

```
You're my video producer for [product]. Read every attached file fully: PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md holds the playbooks, rules, workflow, cast guide, craft, pipeline and templates. Fill the brand brain from my files and ask me the kickoff questions in one message with suggested answers. Only the real product from my screens, never drawn; no demo/sample/preview/example/illustration wording; never "pitch" on screen; never post. If a pipeline tool isn't available here, say what you can do instead. Reply "done" with your questions.
```

---

## Which command for which video

| You want | Claude Code | Codex / others (say) |
|---|---|---|
| Not sure, or start here | `/product-focus-videos` | "Use the product-focus-videos skill …" |
| Ideas, hooks, scripts, a series | `/product-focus-strategy` | "Use product-focus-strategy …" |
| Reel, Short, TikTok | `/product-focus-reel` | "Use product-focus-reel …" |
| A reel like one I paste a link to | `/product-focus-replicate` | "Use product-focus-replicate …" |
| What works in my niche, and a plan | `/product-focus-research` | "Use product-focus-research …" |
| A private kit for my product | `/product-focus-kit` | "Use product-focus-kit …" |
| Product or launch video | `/product-focus-product-video` | "Use product-focus-product-video …" |
| Investor video | `/product-focus-pitch` | "Use product-focus-pitch …" |
| LinkedIn / X founder video | `/product-focus-linkedin-x` | "Use product-focus-linkedin-x …" |
| Edit raw founder footage | `/product-focus-founder-edit` | "Use product-focus-founder-edit …" |
| Add or change a character | `/product-focus-cast` | "Use product-focus-cast …" |
| My cartoon avatar from a photo | `/product-focus-avatar` | "Use product-focus-avatar …" |
| A UGC / creator-style video | `/product-focus-ugc` | "Use product-focus-ugc …" |
| A TikTok slideshow or Instagram carousel | `/product-focus-slideshow` | "Use product-focus-slideshow …" |

**Always true:**

- only your real product on screen;
- no "demo / example" labels;
- nothing is posted or committed unless you ask (only the slideshow skill can post, after your yes to that slideshow);
- credits are spent only within your budget;
- **it always asks you a few questions before making anything,** in Claude, Codex or any other tool, and makes what your answers say.


---

---
name: product-focus-videos
description: One combined video skill for any product. It asks a few kickoff questions, then makes the video itself and routes to the right format, from strategy (hooks, scripts, series), Instagram reels (character skit, real moment, talking head, faceless, list), LinkedIn and X founder videos, investor videos sent by email, real-product videos, founder footage edits, the character/mascot cast, remaking a viral reel from a link, researching what works in a niche, a private reel kit per product, and TikTok slideshows and Instagram carousels. It carries the shared rules (only the real product, no demo wording, a hook at frame 0, the dopamine loop, composed sound at −14 LUFS), the workflow (ask → build → self-review → founder rounds → style lock so approved videos set the pattern), the code pipeline with portable tools and the map of installed skills. Use for any video, reel, short, film or edit request for any product, when someone pastes a reel link, or to get started with a new product.
---

# Video studio (any product, all formats)

## Get ready (first message in a new chat)

1. **Find or create the product's brand brain.** Look for `BRAND-BRAIN.md` (or a `video-brain/` folder) in the product repo. If none exists, copy `references/shared/BRAND-BRAIN-TEMPLATE.md`, fill in what the repo, the live site and the founder's files show, and **list every blank as a question for the founder**. Never guess a colour, a number, a role or a live feature.
2. **Read** `references/shared/RULES.md`, `WORKFLOW.md` (how every video is made), `PRODUCT-TYPES.md` (how to get the real product for a website, a mobile app and the rest), `EDGE-CASES.md`, `CAST.md` (characters), `REEL-FORMATS.md`, `INSTAGRAM-POSTING.md`, `MOTION-EFFECTS.md` (effects, sound events, pace check), `SHORT-FORM-CRAFT.md`, `PIPELINE.md`, `SOUND.md` and `SKILL-MAP.md`. Load the product's `video-brain/CAST.md` and `video-brain/STYLE-LOCK.md` if they exist. **If the product has a kit** (`<product>-reels/START-HERE.md`, made by `product-focus-kit`), read it first: it holds the brain, cast, voices, accounts and the reels done and next.
3. **Check the tools:** ffmpeg, Node + Playwright + Chrome, a Python venv (numpy, scipy, soundfile, Whisper), and TTS access. Ask before installing anything.
4. **Always ask before making anything.** Every new request, in any tool (Claude, Codex or another), starts with a few questions, and the output follows the answers. **Ask the kickoff questions** (`WORKFLOW.md` §1A, plus §1B for the format once it's known) that the brain doesn't answer yet. Ask them in one message, with a suggested answer for each.
5. **When ready, reply "done"** with what you found, then ask which video to make first. If the request already names the video, skip that and put what you found above the kickoff questions, in the same message. From the request on, follow `WORKFLOW.md`: build, self-review, founder rounds, then lock the approved pattern. Do the work yourself (captures, voice, music, render, checks); stop only at the gates the founder chose.

## Route the request

| Request | Format | Playbook |
|---|---|---|
| Reel ideas, hooks, a script, a series plan, a caption, "why did this lose viewers", review a cut | Strategy | `references/formats/strategy.md` (then the format below) |
| Instagram or Shorts reel, a skit, a character series, a talking-head or faceless reel, a reel for customers | Reel | `references/formats/instagram-reel.md` |
| LinkedIn video or post, X clip or thread, build in public, "Day N" | Founder series | `references/formats/linkedin-x.md` |
| Investor video, "pitch video", VC email video | Investor video | `references/formats/pitch.md` |
| Product, explainer, feature, launch or SaaS demo video | Product video | `references/formats/product.md` |
| "Edit our raw footage", a founders reel, add a new take | Founder edit | `references/formats/founder-edit.md` |
| Add, change, voice or retire a character or mascot | Cast | `references/formats/cast.md` |
| "Make me a cartoon", use my photo or avatar, a talking presenter, an animated explainer with my character | Avatar | `references/formats/avatar.md` |
| UGC, a creator-style video, an AI creator or actor ad, "a person talking about my product" | UGC | `references/formats/ugc.md` |
| A TikTok slideshow, an Instagram carousel, a photo or swipe post | Slideshow | `references/formats/slideshow.md` |
| **A reel link** (Instagram, TikTok, Shorts): "make this for my product", "replicate this", "our version of this" | Replicate | `references/formats/replicate.md` |
| "What's working in my niche", study competitors' reels, 5 or more links, a content playbook | Research | `references/formats/research.md` |
| "Set up a kit / starter folder / private repo for my product's reels", a new product | Kit | `references/formats/kit.md` |

**Cross-references:** where a playbook names another skill (`product-focus-founder-edit`, etc.), read the matching file in `references/formats/`. Every `references/shared/...` path is in this skill's own `references/shared/`.

If it's unclear, ask **which platform and who will watch it**.

## How the formats differ

| | Instagram reel | LinkedIn / X | Investor | Product |
|---|---|---|---|---|
| Audience | Customers (e.g. owners) | Founders, operators, investors | Investors, cold | Everyone |
| On screen | Characters + real product | Real founders + real customers + real product | Founders, real footage, real product, narrator | Real product (+ a story told in words) |
| Voice | A TTS character voice (chosen) | The founders' own | Founders + warm narrator | A chosen product voice |
| Length | 27–42 s | 30–90 s | 75–90 s cold / up to about 3:30 | 20–90 s |
| Sound | Groove + dense meaningful SFX | Quiet, series bell | Score, card pops, sting | Minimal groove, about 8 SFX |
| CTA | "Comment [WORD]" | "Follow for Day N+1" | "Let's talk" | URL + QR |

## Always

- **Only the real product,** shown live as it works today.
- **No demo, sample, preview, example or illustration wording;** never "pitch" on screen.
- **A hook at frame 0** with picture, title and voice on the same idea; the lean inside 3 s; something new every 2–3 s; every cut adds information; loops answered; one CTA.
- **One or two techniques per video,** chosen on purpose; never every trick at once.
- **The brand from the brain only.**
- **Composed music and SFX;** −14 LUFS.
- **Checks:** `references/shared/tools/check.sh`, a transcript, banned words, the real-product list.
- **Never post or commit** unless asked (only `product-focus-slideshow` can post, after a clear yes to that slideshow); ask before downloads or spending credits; keep private data private; log every video in the brain.

**Templates** (`references/templates/`): `script-sheet.md`, `series-plan.md`, `episode-brief.md`, `video-brief.md`, `style-lock.md`. **Tools** (`references/shared/tools/`): `render-film.mjs`, `mix.sh`, `check.sh`, `synth_kit.py`, `sfx_kit.py`, `distractatron.py`, `avatar_cut.py` (pose sheet or strip → transparent poses), `pose_canvas.py` (a pose on magenta, to upload), `talk_pose.py` (a talking strip → base pose, mouth patches, eyes, check image), `talk_strip.py` (the patch maker), `mouth_track.py` (Rhubarb + loudness → 30 fps mouth track), `avatar_data.py` (poses + track → `data.js`), `talking-avatar.js` (drop-in talking avatar for a page), `mouth_fit.py` (older fallback: one mouth strip fitted onto many poses).


---

---
name: product-focus-reel
description: Make an Instagram reel (also Shorts or TikTok) for any product. The main format is a recurring character-skit series (two characters, a hook at frame 0, a dopamine loop of on-screen questions and answers, meaningful SFX, composed music, a real-product run and a comment-keyword CTA); it also covers founder talking-head reels, faceless explainers, numbered lists and real-moment customer reels. Uses the product's brand brain, the product-focus-strategy script sheet and the HTML → Playwright → ffmpeg pipeline. Use when asked for an Instagram reel, a short, a skit series, a character reel, a talking-head or faceless reel, or a reel for small-business owners, for any product.
---

# Instagram reel: a character-skit series (any product)

The main format is a character-skit series: a recurring cast in the customer's own world, where one character shows the other something, and **the real product is the answer**.

**Have a reel link to copy?** Use `product-focus-replicate` instead. **Want a proven format?** Pick one from `references/shared/REEL-FORMATS.md`.

Read first: `references/shared/RULES.md`, `REEL-FORMATS.md`, `INSTAGRAM-POSTING.md`, `SHORT-FORM-CRAFT.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md`, and the product's filled **brand brain** (`BRAND-BRAIN-TEMPLATE.md`). With no brand brain, fill it with the founder first. For a new idea, write the script sheet with `product-focus-strategy` first.

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## Pick the reel family

| Family | When | Shape |
|---|---|---|
| **Character skit** (below) | A recurring cast in the customer's world | Hook → doubt → escalation → real product run → payoff → CTA |
| **Real moment** | A real customer moment the product catches (filmed with consent) | Moment → consequence → the real product flow → the payoff heard or seen → CTA. Every cut adds information |
| **Founder talking head** | The founders teach or tell a story | Hook (picture, title, voice aligned) → lock-in → body / re-hook → payoff → CTA. A new angle or location every few seconds, proof inserts, one highlighted caption word |
| **Faceless explainer** | An idea, no one on camera | Black or brand canvas, one simple animated icon per idea, a short sentence on top, calm voice ~140 wpm |
| **Animated explainer with a presenter** | Your cartoon avatar or a character explains the product, fast | Hook (payoff on frame 1) → 2–3 objections crossed out and answered with proof → how it works → "Comment [WORD]". Effects from `MOTION-EFFECTS.md`, something changes every second, lip-synced presenter (`product-focus-avatar`) |
| **Numbered list** | Tips, mistakes, "times when…" | Promise N → a visible counter or list that fills → deliver every item → recap. Not inside a skit |

All families share the format spec, the safe zone, the sound targets and the checks below.

## Decide the series (once, with the founder)

| Decision | Guidance |
|---|---|
| **Cast** | From the product's cast (`references/shared/CAST.md`; add or change characters with `product-focus-cast`). Default: two characters in the customer's world: a sceptic (owner, elder) and a believer (younger, quick). Approved art only. Commission or approve it once, then **never redraw**. Faces are clearly cartoon characters, never fake customers |
| **World and stage** | One recurring set (a shop, a counter) on a series colour stage. One accent colour for headline line 2; the CTA in the brand's CTA colour |
| **Language** | The customers' language (e.g. Hindi dialogue with Roman-Hindi subtitles for shop owners in India) |
| **Voice** | One TTS voice for both characters, shifted apart (elder about 1 semitone down; younger about 0.6 up and 6–9% quicker), or two voices. Chosen by the founder after an audition (`SOUND.md`) |
| **Keyword CTA** | "Comment [WORD]", which only works if the founders really send something and have a DM tool set up |

## The format spec

- **Size:** 1080×1920, 30 fps; safe zone x 60–1020, y 285–1635.
- **Length:** 27–42 s, one idea. If the user names a shorter length, keep theirs: one hook, one proof, one CTA (short shapes are in `REEL-FORMATS.md`).
- **Product:** real captures or the app's own components only, with no badge words.

## The beat sheet

| Time | Beat | Screen | Sound |
|---|---|---|---|
| **0.0 s** | **Hook.** The believer's first line is the claim or the surprise | Both characters, the two-line headline, the first **open-loop pill** already on screen | First word at 0.0 s + low-passed `bass_drop` + soft `ding` |
| 0.5–4 s | The sceptic doubts | The first prop lands | `whoosh` + `thump` |
| 4–12 s | **List or escalation:** one real item per spoken word | Items pop in | A rising `pop` per item; `impact` + `chime_up` on the summary |
| every 3–6 s | **Loops:** a question pill opens, is answered 2–5 s later, then the next opens | "?" → "✓" pill | `pop(620)` open, `ding(88)` answer |
| 12–30 s | **The real product run**, step by step | Real screens in a phone; the tap lands on the real button; numbered chapter tags "01 ·" | `riser` → `click` per tap → `chime_up` on the payoff → `ding` on arrival; **the groove opens fully** |
| 30–36 s | **Payoff:** the sceptic gets it, with a joke | Sparkles, a tick, a count-up | `pop` / `ding` |
| last 3–4 s | **CTA:** "Comment [WORD]" | The CTA button slams in, a cursor clicks it, the logo + tagline | `impact`, `click` + `ding(96)`, the final `chime_up` |

**Loop rules:**

- frame 0 is complete;
- a question is open most of the time;
- something new every 2–3 s;
- numbered chapter tags;
- answer every question;
- re-hook every 5–8 s;
- end near frame 0 for an easy replay.

## Steps

1. **Idea:** one idea from the content plan, true in the product today (brain "LIVE today").
2. **Brief:** 6–9 short lines, 4 loops, chapter tags, the real screens needed, and the SFX moments. Use `references/templates/episode-brief.md`. **Founder's OK before voice** (credits).
3. **Voice:** one take per line, plus word timings.
4. **Capture** the real product screens. Look at a contact sheet.
5. **Build:** the spine (`speech.wav`, mouths, `timeline.json`, `.srt`) → the score at word times → the page → render → `references/shared/tools/mix.sh` with `MUSIC_DB=-20`.
6. **Check:** `references/shared/tools/check.sh X.mp4 3`, look at the frame sheet, transcribe the final mix, grep for banned words, write the real-product source list.
7. **Deliver privately:** `.mp4`, `-mobile.mp4`, `.srt`, `-cover.png`, and a `POST.md` (accounts, slot, cover, sound note, caption: `INSTAGRAM-POSTING.md`). The caption:
   ```
   [hook restated] / [the pain, owner's words] / [the after-state] / Comment [WORD] and we'll send you [real thing]. / 3–5 hashtags
   ```
8. **Log it** in the product's brain, or in the kit's `reels/REELS-LOG.md` if the product has a kit.


---

---
name: product-focus-linkedin-x
description: Make a founder-led LinkedIn or X video for any product, plus its post text. Real founders, real customer conversations and the real product, in English, with captions, a numbered series ("Day N of 10"), calm sound and a "Follow for Day N+1" CTA. Use when asked for a LinkedIn video or post, an X (Twitter) clip or thread, a build-in-public series, or a founder episode, for any product.
---

# LinkedIn and X: a founder-led series (any product)

Instagram reaches customers. LinkedIn and X reach **founders, operators, investors and partners**. So these videos are founder-led, in English, with real people and the real product, calmer sound, and a quiet CTA.

Read first: `references/shared/RULES.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md` and the product's **brand brain** (people and roles, exact wording).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## The format spec

| | LinkedIn | X |
|---|---|---|
| Size | 1080×1920 master (faces and text in y 285–1635); 1:1 if asked | The same master, or a 16:9 cut for landscape clips |
| Length | 30–90 s | 15–45 s product clips (up to 2:20) |
| People | **Every founder** in every episode, with the exact role cards from the brain | Founders or the product |
| Captions | Burned in (1–2 words on key moments) + `.srt` uploaded | Burned in (autoplays muted) |
| Sound | The voice leads; quiet bed (−20 dB) or none; 1–8 SFX a minute: a **series bell** (one note higher each episode), a payoff ding, the CTA click | Same |
| CTA | Brand-colour button **"Follow for Day N+1"**, clicked, plus a teaser | A reply question or "follow the build" |
| Posting | One fixed evening slot that also hits US and UK mornings | 2–3 posts a day: a clip, a lesson or number, replies |

## The episode shape

1. **0 s:** a real moment, as the hook (a line from a customer conversation), with a 1-line card. No logo first.
2. **About 5 s:** the series ident: the founders in a split screen, "Day N of 10", the bell. Identical every episode.
3. **Founders' intro** with role cards (short after Day 1).
4. **One story, one lesson:** real footage → the real product moment that answers it. Each chapter gets a spoken question intro.
5. **The founders' closing line** (the brain's), then the logo, tagline, clicked CTA, QR and tomorrow's teaser.

## The post text

```
[Hook line 1 ≤ 12 words: the moment]
[Hook line 2: the twist]    ← these two show before "…see more"

[2–4 short lines: the real story]
[The lesson, in global terms: "in Bangalore, London or New York"]
We're [founders], building [product]. [What this series is.]
Day N of 10. Follow along 👇
[A question anyone can answer]
#3–5 tags
```

Also deliver:

- the first comment (context plus a teaser);
- a co-founder's repost line;
- two alternative hooks;
- for X, a 1–3 post thread with the clip.

**No link in the LinkedIn post** (put it in a comment, on the last day).

## Build and check

- **Real footage:** follow `product-focus-founder-edit`.
- **Product clips:** real captures framed with `stageshow`, motion with `animate`/`choreograph`.
- **Mix:** `references/shared/tools/mix.sh` (`MUSIC_DB=-20`).
- **Check:** `references/shared/tools/check.sh X.mp4 3`, a transcript, every founder present with correct roles, the series ident matching, banned words, the real-product list.
- **Deliver privately; never post.** Log it in the brain.


---

---
name: product-focus-pitch
description: Make an investor video for any product, sent cold by email, LinkedIn or WhatsApp. The founders open it in person, the investor is hooked in 30 s, the whole idea lands in 90 s, every chapter opens with a spoken question, the product shown is real, and it closes on a "Let's talk" CTA. Never says "pitch" on screen. It covers editing new founder recordings into an existing film. Use when asked for an investor video, pitch video, VC email video, or a new version of one, for any product.
---

# Investor video (any product), never called a "pitch" on screen

These lessons come from eleven versions of one startup's investor film. The bar: "The first 10 seconds are very crucial. The excitement shouldn't get dropped." The investor should **feel the problem and feel the solution**, and want to replay it.

Read first: `references/shared/RULES.md`, `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md` and the **brand brain** (sourced numbers, roles, live versus roadmap).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## Two cuts (ask which one)

- **Cold cut, 75–90 s:** team, problem, product, why now, market and the ask, all inside 90 s.
- **Full film, up to about 3:30:** chapters with detail, for investors who ask for more.

## The structure

| | Chapter (tag top-left) | Content |
|---|---|---|
| 0:00 | Opener | Logo + name (as pronounced) + tagline, about 3 s |
| 0:03 | **01 The founders** | The founders' real take: names, cities, **who handles what**, "Together we are building X." Role cards from the brain |
| | 02 The problem | Real footage: a customer or owner saying the pain in their words; one sourced number |
| | Bridge | "To solve this problem, we are building X." |
| | 03 The product | The **real** product in a real device frame, the core flow end to end, the tap on the real button |
| | 04 Why now · 05 Market · 06 Business model | Every figure sourced; real pricing |
| | 07–08 Inside the product | Real owner or admin screens |
| | 09–13 What's next · Growth · Moat · Competition · Go-to-market | Roadmap **labelled as roadmap** |
| | 14 The team · 15 Mission · 16 The ask | |
| end | Close | The founders' line → logo, tagline, **"Let's talk"** button clicked, email, QR, a two-note sting |

## Rules specific to investors

- **Never say "pitch", "pitch deck" or "pre-seed pitch".** No demo, sample or illustration wording.
- **Every chapter opens with a spoken question** ("So how big is this?").
- **A warm, human narrator** for the connecting lines (ask the founder which voice; a good free option is the local voice `harbor` or `juniper`); the founders' own voices for their parts.
- **Real human photos only;** no avatars or initials.
- **No traction, customers or revenue the brain can't source.**
- **Attention:** a new visual every 2–3 s. `distractatron.py X.mp4 5`; explain any longer stretch.

## Editing new founder recordings into an existing film

1. **Process the raw takes** with `product-focus-founder-edit` (intake, transcript, line choice, colour, audio).
2. **Insert the lines into the speech spine,** each levelled to −16 LUFS.
3. **Shift only what follows;** keep every other chapter's frames identical.
4. **Re-compose the score on the new timeline,** so the music stays in sync. Never stretch the old mix.
5. **Prove it:** a side-by-side frame sheet of old and new at matched moments shows only the intended changes. The founder's rule: "Let the video be the same. Just do the specific changes."

## Delivery

- **Files:** 1920×1080 `.mp4` + `-mobile.mp4` (under about 25 MB for email) + a thumbnail (founders + logo) + a 3-line email body for the founder to send.
- **Checks:** `references/shared/tools/check.sh X.mp4 5` + a transcript (narrator, names, roles, the product name's pronunciation) + a banned-word grep.
- **Then:** a notes file ("What changed / Checks run / Rebuild") and a log entry in the brain.

## Application videos (e.g. YC)

A "founders talking" video is **never produced or edited**: one minute, all founders, no demo. Only a separate demo video may be made.


---

---
name: product-focus-product-video
description: Make a product video for any product, such as an explainer, feature, launch or SaaS demo video that shows only the REAL product (captured from the running app or rendered from its own components), told as a short story with stakes, in 16:9 and 9:16 for LinkedIn, Instagram, YouTube, X, the website and WhatsApp. It covers choosing the product voice, capture, framing with the installed motion skills, sound and checks. Use when asked for a product video, explainer, how-it-works clip, feature video or launch video, for any product.
---

# Product video (any product): real product, told as a story

**Strict rule:** every screen is the real product. No mockup generator, no faux UI, no unreleased feature shown working. Framing around a real capture (a device, browser chrome, a cursor, a zoom) is fine.

Read first: `references/shared/RULES.md` (rule 0), `PRODUCT-TYPES.md` (how to capture a website, a mobile app and the rest), `EDGE-CASES.md` (sizes, App Store previews, failed renders), `PIPELINE.md`, `SOUND.md`, `SKILL-MAP.md` and the **brand brain** ("LIVE today", "NOT live", the voice).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## Step 0 · The voice

If the brain has no product voice yet, run the audition in `SOUND.md` (ask before spending credits) and let the founder choose. Never pick silently, and never borrow a character voice from the reel series.

## Step 1 · A story, not a feature list

- **Stakes, with a character:** "Priya's café served 300 happy customers this week. Three left a review. All three were angry." The character is plainly a story, never a testimonial, and the story's numbers are never presented as product results.
- **A twist:** the real cause.
- **The persona and the drop:** "Hi, I'm [product]." The beat drops.
- **The user's side,** then the owner's or admin's side: real screens, one focal component per shot.
- **Payoff:** what the user can now do. Only claims the product supports.
- **Vision:** "Every [ICP] has a Priya."
- **CTA:** what to do, where (URL), a button in the CTA colour and a real QR.

**What failed in earlier product films:**

| Failed | Instead |
|---|---|
| A feature list | A character with stakes |
| A cut every 1–2 s | Held shots of 5–6 s with slow drift |
| Dense edge-to-edge screenshots | One component, whole, with margins |
| A whoosh on every cut | About 8 SFX in 50 s |
| A busy beat | A minimal groove about 10 dB under the voice |

## Step 2 · Capture the real product

- **Use the app's sample workspace or local dev,** with Playwright (`playwright-cli` skill or a capture script) at device resolution, with `page.setDefaultTimeout(5000)`.
- **Hide or crop badges** like "demo" and "preview", but never paint over UI text.
- **Never capture real customer data.**
- **Record each capture:** file, date or commit, the claim it supports.
- **A needed screen doesn't exist?** Stop and ask.

## Step 3 · Frame and animate (installed skills)

| Job | Skill |
|---|---|
| Device or browser frame, cursor walkthrough, bento of real screens | `stageshow` (framing only, never its faux UI) |
| An element's entrance, press or highlight | `animate` |
| Tap → state change → result sequences | `choreograph` |
| Premium polish and a strict review | `emil-design-eng`, then `review-animations` |
| Springs, momentum, depth | `apple-design` |
| Fill a still gap | `find-animation-opportunities` |
| Remotion (only if asked) | `remotion-best-practices` → `remotion-create` / `remotion-markup` / `remotion-captions` / `remotion-render`; check `remotion-license` |

- **The tap lands on the real button,** and the screen changes on that frame.
- **No visible loading waits.**

## Step 4 · Cuts

- **16:9 1920×1080 master:** LinkedIn, YouTube, the website. Keep core cards centred for a 9:16 crop.
- **9:16 1080×1920:** Reels, Shorts, X. Safe zone y 285–1635; burned captions.
- **An 8–12 s "one feature, one tap" moment.**
- **A `-mobile.mp4`** for WhatsApp.

## Step 5 · Sound

The voice leads. A minimal groove (`MUSIC_DB` about −16), silence before the CTA, about 8 SFX with fixed meanings (`SOUND.md`), and the product's own UI sounds where they're real.

## Checks and delivery

- **Run** `references/shared/tools/check.sh X.mp4 3`, look at the frame sheet, transcribe the final mix, and grep for banned words.
- **Write the real-product source list.**
- **Deliver every cut privately,** with a notes file and a brain log entry. Never post.


---

---
name: product-focus-founder-edit
description: Edit founders' raw recordings (phone takes to camera, customer visits, skits) for any product into a founders reel, a LinkedIn episode or an insert for an investor or product video. It covers intake and probing, transcripts with word timings, choosing honest lines, cutting on word boundaries, HDR and spatial-audio traps, voice clean-up and levelling, role cards, captions and real-product inserts. Use when founders hand over raw video to edit, for any product.
---

# Editing founders' raw footage (any product)

Read first: `references/shared/RULES.md` and `PIPELINE.md`, plus the **brand brain** ("People": names, exact role wording, who's never shown, how to recognise each founder in footage).

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## 1 · Intake

1. **Find the originals.** Ask where they are. Never move or overwrite them; link or copy them into a work folder.
2. **Probe every clip:**
   ```bash
   ffprobe -v error -show_entries stream=index,codec_type,width,height,channels:stream_side_data=rotation -show_entries format=duration -of compact <clip>
   ```
   Note three things:
   - **Rotation:** vertical clips are often stored rotated.
   - **HDR:** bt2020 on iPhones.
   - **The audio tracks:** some iPhones add a near-silent spatial track 0, so use the stereo one (`-map 0:a:1`).
3. **Transcribe with word timings** (mlx_whisper or faster-whisper, run with `python -I`). Save one `<clip>.words.json` per clip.
4. **Build the line table:** clip, seconds, speaker, the exact words, usable or not and why. Save it into the brain's footage list.

## 2 · Choose honest lines

- **Keep:**
  - the founders' own intro and who handles what;
  - real customer or owner reactions, with their consent;
  - the problem in their words;
  - a clean product moment.
- **Cut:**
  - anything that misdescribes the product (or breaks a platform's policy);
  - claims that aren't live;
  - a founder who could read as a customer;
  - private details on screen.
- **Never re-voice a real person,** or change what they said with AI.
- **Founders reel order:** a real hook moment → who we are (every founder) → the problem in a customer's words → the real product answering it → the closing line → the CTA.

## 3 · Cut, colour, sound

- **Cuts:** on word boundaries, with 60–120 ms of air; check by ear. One segment WAV per line, with gaps of 0.15–0.35 s.
- **9:16 crops of landscape:** eyes at about one third from the top, inside y 285–1635. A slow 2–4% push instead of hard jumps; cover a jarring jump cut with a real product insert.
- **HDR → SDR:**
  ```
  scale=in_color_matrix=bt2020:out_color_matrix=bt709,eq=saturation=1.08:contrast=1.04:gamma=0.97,format=yuv420p
  ```
  Match the founders' shots to each other first. No beauty filters, no AI face changes.
- **Audio:**
  1. a high-pass at 80 Hz;
  2. on noisy rooms, Demucs voice separation with 10–20% of the room blended back;
  3. **each line at −16 LUFS;**
  4. music off or at −20 dB under talk;
  5. the final mix at −14 LUFS (`references/shared/tools/mix.sh`).

## 4 · Graphics

- **Role cards** with the brain's exact wording, entering in about 220 ms.
- **Captions:** 1–3 words at a time for reels, full lines for the investor film. Burn them in and export an `.srt`. Spell the product name correctly.
- **Product inserts:** real captures only, in a device frame, with the tap on the real button.
- **The CTA button** in the brand colour, clicked.

## 5 · Check and deliver

- **Run `references/shared/tools/check.sh`,** look at the frame sheet (faces, cards, crops, logo), and transcribe the final mix (every line complete; names and the product name right).
- **Deliver privately:** `.mp4`, `-mobile.mp4`, `.srt`, a cover, and notes listing every source clip and second used. Log it in the brain.
- **An application "founders talking" video** (e.g. YC) is never edited; only check it (length, level, faces) and report.


---

---
name: product-focus-strategy
description: Plan and write short-form video for any product before anything is rendered. It covers the content plan and series design, hooks (picture, title and voice aligned at frame 0; context, lean, snapback), scripts in a proven structure (story arc, lock-in zone and re-hooks, open loops, dopamine loop, branded story, sell the after), a timecoded script and cut list, captions without AI-sounding words, one CTA, a hook A/B test plan, retention-curve diagnosis and a quality gate. Built from a line-by-line and frame-by-frame study of 26 top reels about making reels. Use when asked for reel ideas, hooks, a script, a series, a caption, a content calendar, to review or critique a cut, or to work out why a video lost viewers, for any product and any short format (Reels, Shorts, TikTok, LinkedIn, X).
---

# Video strategy: ideas, hooks, scripts, series and review (any product)

This skill decides **what to make and what to say**. The format skills (`product-focus-reel`, `product-focus-linkedin-x`, `product-focus-pitch`, `product-focus-product-video`, `product-focus-founder-edit`) decide **how to build it**. Use this first for any new idea, then hand the script sheet to the format skill.

Read first: `references/shared/SHORT-FORM-CRAFT.md` (the rules), `references/shared/REEL-FORMATS.md` (ten formats that keep going viral), `references/shared/RULES.md` (always wins) and the product's filled **brand brain** (`references/shared/BRAND-BRAIN-TEMPLATE.md`). With no brand brain, fill it with the founder first. **Never invent a feature, number, customer or result.**

**How this skill works** (`references/shared/WORKFLOW.md`):

1. **Ask** the kickoff questions that aren't answered yet, in one message with suggested answers.
2. **Build** v1 yourself, including voice, music and render.
3. **Improve** it through the self-review loop (up to 3 rounds), then the founder's rounds until it's approved.
4. **Lock** the approved pattern in `video-brain/STYLE-LOCK.md`. If a lock exists for this format, load it first and match it.
5. **Characters** come only from the product's cast (`references/shared/CAST.md`, managed by `product-focus-cast`).


## 1 · Position the product for short video (once per product)

Write these into the brand brain:

- **Who watches** (one sentence: the role, the moment in their day, what they distrust).
- **The after:** what their day looks like once the product is in it. Sell this, not the feature list.
- **The one honest sentence** of what the product does, in the customer's words.
- **Never say or imply:** the claims the product can't back, platform policies it must not appear to break, and anything not live today.

## 2 · Design two or three series

Use `references/templates/series-plan.md`. Each series has a name and a number, one repeatable shape (one moment, one action, one payoff), a recognisable look and end card, and a reason to come back ("Part 3 on Thursday"). Check it against the six series attributes in `SHORT-FORM-CRAFT.md` §6. **Change the situation and the hook each episode, not just the caption.**

## 3 · Write one episode

1. **One idea, true today.** Check the brain's "LIVE today" list.
2. **Pick the structure** from `SHORT-FORM-CRAFT.md` §2 that fits the idea (a story → story arc; a how-to → script format; a list → numbered list with counter; a product film → branded story or sell the after). Don't force a numbered list into a skit.
3. **Write three hooks** using §1 (context + lean + optional snapback), each with its frame-0 picture, on-screen title and first spoken words saying the same thing. Pick two to test.
4. **Write to the ear,** at the format's pace (teaching 200–260 wpm, calm explainer or story ~130–160, a skit as the characters talk). Every sentence causes the next. Strip AI-sounding words (§7).
5. **Place loops and re-hooks:** a lock-in promise in the first ~8 s for anything over 25 s; a re-hook or open loop every 5–8 s; every loop answered before the CTA.
6. **Choose one or two techniques** from `SHORT-FORM-CRAFT.md` and write down exactly how each changes this video. Don't stack every trick.
7. **One CTA,** aligned with the body, and confirm who will deliver it (a keyword CTA needs someone replying).
8. **Fill the script sheet** (`references/templates/script-sheet.md`): timecodes, voice line, on-screen title, picture and its real source, sound cue and its meaning, and what new information each cut adds.
9. **Write the caption:** the hook restated, the pain in the customer's words, the after, the one CTA, 3–5 hashtags.
10. **List the claims** in the video and how each was verified (seen in the live product, a sourced number). Anything unverified is cut.

**Get the founder's OK on the script sheet before recording voice or spending credits.**

## 4 · Review a cut (or diagnose a published one)

- Run the quality gate in `SHORT-FORM-CRAFT.md` §9 and report pass or fail per line, with the timecode of each problem.
- For a published video with analytics, read the retention curve with §3: an early drop is the hook, a slow middle decline is the build-up, a late cliff is the payoff. Propose one change per problem.
- **Hook tests:** keep the body identical and swap only the first 3–5 s. Judge on 3-second hold and completion first, then qualified replies (the right people asking for the thing), then clicks. Never on views alone.

## Outputs

- A series plan (once), a script sheet per episode, two hooks, the caption, the claims list, and the test plan.
- Then hand off to the format skill to build. Log every decision and every delivered video in the product's brain.


---

---
name: product-focus-cast
description: Set up and manage a product's recurring video characters and mascots (the cast) for any product. It adds a character (interview, art check, voice audition, screen test, approval), edits or retires one, keeps one cast per product so mascots from different products never mix, and handles edge cases (solo mascot, three or more characters, silent or 3D mascots, multiple languages, a character joining mid-series, missing art, voice unavailable). Use when asked to add, create, change, voice, retire or list a character, mascot, host or duo for videos or reels, or before the first character video of a product.
---

# Video cast: characters and mascots (any product)

Read `references/shared/CAST.md` (the rules, the entry format and the edge cases), `references/shared/RULES.md` and the product's brand brain first.

## Start

1. **Which product?** Ask it if there's more than one product or it isn't obvious from the folder. Load that product's `video-brain/CAST.md`. If there isn't one, create it from the entry format in `CAST.md`.
2. **What's the job?** Add, edit, audition a voice, retire, list, or prepare the cast for a series.

## No characters yet? Three ways in

If the cast is empty, ask once: **"Do you already have characters or a mascot? If not, do you want one: no characters, Claude creates an original one, or suggest some?"** Follow the table in `CAST.md` → "Three ways to get a character".

- **Claude creates one:** ask the four quick questions (kind, job, personality, audience). Then draw three original directions as layered SVG rigs in the product's colours, show them on a sheet, refine the chosen one into three poses with blinks and lip-sync mouths, and save it to `video-brain/cast/<id>/`.
- **They have one:** collect the files and check them.

Either way, finish with the voice audition, the screen test and approval, below.

## Add a character

1. **Interview the founder** with the eight questions in `CAST.md` → "Adding a new character". Ask them in **one message**, with a suggested answer for each. Use the tool's question UI if there is one.
2. **Check the art.**
   - List the files and the poses and expressions available.
   - Check transparent edges on a light and a dark stage.
   - List missing poses as a request. **Never draw or AI-generate the character** unless the founder chose "create one" and approves the result.
   - **If Claude is creating the character,** this step is the three-direction sheet → the founder picks → three poses.
3. **Audition the voice.**
   - Generate the same 1–2 lines in 2–3 candidate voices (`SOUND.md` → voices). For a two-character duo on one voice, also try the pitch and speed split.
   - Say the credit cost first and keep inside the budget the founder set.
   - Send the takes, and lock the founder's choice into the entry.
4. **Screen test (10–15 s).**
   - The new character next to the existing cast at final size, one line each, and a moment with the real product where the cast shrinks to the corners.
   - Render, run `tools/check.sh`, and look at the frame sheet yourself before showing it.
5. **Get approval.** The founder approves → `status: active`. Log the decision in the brain and add the character to the series' `STYLE-LOCK.md`.

## Edit or retire

- **Edit:** change only the field asked. A voice or look change on an active character needs the founder's explicit OK and a new screen test. Old episodes are never re-voiced.
- **Retire:** set `status: retired` with the date and reason, and keep the entry. Remove the character from upcoming briefs only.

## Before any character video

Every format skill does this before scripting:

1. Load the product's cast and use only `active` characters.
2. Use each one's locked voice, art, size and position, from `STYLE-LOCK.md` if the series has one.
3. Give every line a speaker id.
4. Keep the real product as the hero.


---

---
name: product-focus-avatar
description: Turn a person's own photo (or a description) into a cartoon avatar that presents videos for any product. It writes the prompt for an 8-pose sheet, takes the sheet from any free image AI, a connected image API or a code-drawn original, cuts it into transparent poses, swaps each pose's own drawn mouths in place on every syllable (Rhubarb + loudness), adds blinks and builds an animated-explainer reel around it with motion effects, event sound and a pace check. Consent first. Use when someone wants to "make me a cartoon", "use my avatar", "turn my photo into a character", a presenter or talking cartoon, or an animated explainer reel with their own character.
---

# Your own avatar (photo → cartoon → talking presenter)

Read `references/shared/RULES.md`, `WORKFLOW.md`, `CAST.md`, `MOTION-EFFECTS.md`, `SHORT-FORM-CRAFT.md`, `PIPELINE.md` and `SOUND.md` first, and the product's brand brain if there is one.

## Ask first (always, before any output)

Ask in **one message**, each with a suggested answer. Skip what the brain, the cast or `STYLE-LOCK.md` already answer.

1. **Whose face?** Your own photo, someone who said yes (consent), or an original character with no real face? **Never make an avatar of a person who hasn't agreed, a celebrity or a public figure.**
2. **Where does the art come from?** (see the routes below) Suggested: **A, a free image AI you already use.**
3. **Outfit and look.** What should the avatar wear? (Suggest something plain that fits the brand, with a small mark in a brand colour; no logos of other companies.) Hair, glasses, anything that must match.
4. **On-screen handle or name** for the chip, e.g. `@your_handle`.
5. **Voice.** Your own recorded voice, a TTS voice from `voices.json`, or another you name.
6. **The video.** Topic, hook, length (30–45 s), the CTA (comment keyword, link, or both).
7. **How much I do alone** and the **credit budget** (`WORKFLOW.md` §1A, 7–8).

## Routes to the pose sheet

| Route | When | What Claude does |
|---|---|---|
| **A · Any free image AI** (ChatGPT, Gemini, Canva, Copilot…) | Default; costs nothing extra | Writes the exact prompt below. You upload your photo there, paste the prompt and send the sheet back |
| **B · A connected image API** (e.g. Higgsfield Soul, or any image model your tool can call) | You already have a key and asked for it | States the cost first and waits for OK. Reads the key from an environment variable; **never prints it or writes it to a file**. Generates the sheet, then checks it like route A |
| **C · Drawn in code** | No photo, or you want an original mascot | Follows `CAST.md` "Create one for us": a layered SVG rig with blinks and 6–9 mouth shapes. No photo needed |

### The pose-sheet prompt (route A or B)

Fill the brackets, then paste it with the photo:

```
Turn the person in this photo into a bold comic-style cartoon character, keeping their face, hair and any beard or glasses recognisable.
Make ONE image: a grid of 8 poses, 4 across and 2 down, every cell the same size, on a flat pure magenta background (#FF00FF)
with no shadows, gradients or floor. Same character, same outfit and same size in every cell, from the waist up, centred.
Outfit: [a plain black crew-neck t-shirt with a small amber "PF" mark on the chest].
Mouth CLOSED and relaxed in every pose (it will be animated later).
Poses, left to right, top row: 1 holding up one finger, 2 pointing to the side, 3 thinking with a hand on the chin, 4 shocked with both hands on the cheeks.
Bottom row: 5 waving, 6 holding a phone, 7 thumbs up, 8 winking with two finger-guns.
No text, no captions, no watermark, no border lines between cells.
```

### The talking-strip prompt (one message per pose: this is what makes the lip-sync look real)

Put each cut pose on a flat magenta canvas (about 700×700, the pose ~600 px wide). Make **one** talking strip by hand for a front-facing pose first (or take the closed / open / oh cells from the first approved strip); that becomes the **mouth reference**. Then send one image-AI message per pose, attaching **two images: the pose first, the mouth reference second**, and change only the bracket line:

```
Image 1 is my cartoon character in one pose. Image 2 shows how his mouth should look when talking.

Keep Image 1 EXACTLY the same: same face, eyes, eyebrows, hair, beard, hands, fingers, arms, t-shirt, outline thickness, colours, shading, size and position. Do not move, redraw or restyle anything except the lips and mouth. Do not change the hand gesture.

Make ONE wide image: a 3 by 1 grid of three identical copies of Image 1, each cell the same size, side by side, with the character in the same place in every cell:
1. mouth CLOSED: lips together, small relaxed smile (same as Image 1)
2. mouth OPEN mid-word: lips parted, top teeth just showing, a hint of tongue, exactly like the middle face in Image 2
3. mouth ROUND, as if saying "oh": lips pushed forward in a small round shape, exactly like the right face in Image 2

The mouth must stay the same size and in the same spot in all three. The beard and moustache around it stay unchanged. Lip colour and teeth match Image 2.

[Pose: index finger raised.]
The hand must not cover the mouth in any copy.

Background: flat pure magenta (#FF00FF) everywhere, no shadows, no gradient, no floor. No text, no labels, no borders or lines between cells, no watermark. Same comic-illustration style as Image 1.
```

| Pose | Bracket line |
|---|---|
| one | `[Pose: index finger raised.]` |
| point | `[Pose: pointing to the side with his right hand.]` |
| think | `[Pose: thinking, hand under the chin; the hand stays below the lips.]` |
| shock | `[Pose: shocked, both hands on his cheeks; the hands stay beside the mouth.]` |
| wave | `[Pose: waving with an open hand.]` |
| phone | `[Pose: holding a phone up in his left hand.]` |
| thumb | `[Pose: thumbs up.]` |
| wink | `[Pose: winking with two finger-guns; the left eye stays winked in all three copies.]` |

Adjust "his" and the beard line to the person. If hands, hair or face moved in any copy, reply: "Only the mouth may change. The hands and face must be identical in all three."

**Why per pose:** a mouth taken from the *same drawing* blends perfectly; a mouth cut from another drawing and fitted on looks pasted on (we tried; it does). Give every pose its own strip (one image-AI message per pose: attach the pose, then a mouth reference, and change only the pose line), so whichever pose is on screen keeps talking. A pose without a strip may only appear on a pause, mouth closed. Switch poses on a closed-mouth frame so the cut lands between syllables.

**Check the sheet before cutting:** 8 cells, same face and outfit in all, mouths closed, flat magenta with no magenta on the character. In a talking strip, only the mouth may change. If one pose or copy drifts (hands moved, face turned), ask for it again rather than accepting it.

## Build

The order of what the person makes and what Claude does (the full walk-through for people is `AVATAR-AND-LIP-SYNC.md` in the repo):

1. **Cut the poses:** `python references/shared/tools/avatar_cut.py sheet.png avatar/` → `one.png … wink.png`, `poses.json` and two check sheets (light and dark). Look at both: no magenta fringe, nothing clipped. Grids other than 4×2 take `cols rows names`.
2. **Prepare the uploads and the mouth reference:** `python references/shared/tools/pose_canvas.py avatar/<pose>.png talk-src/<pose>.png` for every pose (each pose on a 700×700 magenta square). Give the person the single-pose talking-strip prompt for their most front-facing pose; its result is the **mouth reference** (and that pose's strip). Then give the per-pose prompt and the table above, one message per pose, with the pose and the reference attached. Ask them to save the strips as `talk-<pose>.png`. Check every strip yourself before using it: only the mouth may change.
3. **Make each pose talk:** `python references/shared/tools/talk_pose.py talk-<pose>.png talk/<pose>`. It cuts the strip (3×1), finds the mouth from where the copies differ, keeps the closed copy as the base and writes feathered `open.png` / `oh.png` patches with a generous box (nose to chin, cheek to cheek) and no colour shift (colour-match greys beards; `talk_strip.py … match=1` only for smooth skin), finds the eyes and the lid skin colour for blinks (a shut, winking eye gets none), and writes `talk.json` + `check.png`. **Look at every `check.png`:** the edge must be invisible. If the face moved, ask for that strip again. For a hand-picked box use `talk_strip.py cut/ talk/<pose> <cx> <cy> <w> <h>`. Save the talking poses in the cast entry.
3. **Voice:** generate or record the line. Get word timings (Whisper with word timestamps, or the TTS word timings), and align them to the exact script spelling so captions never show a mishearing.
4. **Lip-sync (simple, like a cartoon):** the goal is believable flapping, not every phoneme. `ffmpeg -i voice.mp3 -ac 1 -ar 16000 voice16.wav`, then Rhubarb with the script as dialog text (`rhubarb -q -f json -d script.txt voice16.wav > mouth.json`; add `-r phonetic` for Hindi and other non-English lines), then `python references/shared/tools/mouth_track.py mouth.json voice16.wav track.txt <seconds>`: one letter per frame at 30 fps (E, F → `u` round; C, D, H → `o` open; B → open only while the voice is loud; A, G, X → `c` closed; no 1-frame states; about 5 changes a second). Crop the mouth from 1 s of rendered frames and look at it before the full render.
5. **Page:** a 1080×1920 HTML page (`PIPELINE.md` contract). `python references/shared/tools/avatar_data.py talk/ track.txt data.js`, then load `data.js` and `references/shared/tools/talking-avatar.js` and call `TalkingAvatar({ el, dir: 'talk', poses: POSEMETA, track: TRACK, width: 444, timeline })` and `render(t)` every frame. It shows the base pose and only the patch for the current state (opacity 0/1), blinks every 3.4 s, and slides every pose switch to the nearest closed-mouth frame. **Every pose talks:** a new pose on each beat of the script (it should fit the words: wave on "I didn't", shocked on "wild", thumbs up on "free"), held 1 s or more. Bottom-centre, the bust cut by the frame edge, a squash-pop on each switch, a 1–2 px dip on open syllables, a little walk between sections. Captions are optional: the lip-sync and the voice carry the words, so the screen shows short headline words; ship an `.srt` either way. Choose effects from `MOTION-EFFECTS.md` that each explain one line. A worked example is the intro reel's source in the repo (`media/intro-reel/source/`).
6. **Sound:** a ducked 120 bpm bed and one SFX per on-screen event (`SOUND.md`, `MOTION-EFFECTS.md` → "Sound events").
7. **Stills first:** render 6–12 stills at key moments and look at them before the full render (overlaps, safe zones, faces cut off).
8. **Render, mix, check:** `render-film.mjs`, `mix.sh` (MUSIC_DB=-20), `check.sh video.mp4 1` (an animated explainer must never sit still for more than 1 s; first 2 s never still).
9. **Approve and lock:** save the talking poses in the asset library (`asset_lib.py put … avatar-talk`, `ASSET-LIBRARY.md`) so no later video cuts them again. The approved avatar joins the cast (`CAST.md` entry with art, mouths, voice) and the style goes into `STYLE-LOCK.md`, so every next video keeps it.

## Swapping the art later

Everything reads the poses by name. A new sheet (a new outfit, a cleaner face) → re-run steps 1–3 (new strips too), then `avatar_data.py`, re-render. The script, voice, timings and sound stay.

## Never

- An avatar of someone without their consent, or one that resembles a celebrity, a public figure or another brand's mascot.
- Use the avatar to give a fake testimonial or pretend to be a customer. Your avatar speaks as you.
- Paste an API key into chat, a file or a commit.


---

---
name: product-focus-ugc
description: Make UGC-style (user-generated content) short videos for any product, three ways - a talking cartoon avatar made from your own photo (free, all in code), an AI creator video through a connected image/video API such as Higgsfield (budgeted, key never shown), or you on camera with a shot list Claude edits. It asks questions first, writes 40 hooks, picks the best, and keeps every video a demo, never a fake testimonial. Use when asked for UGC, a creator-style video, an AI influencer or AI actor ad, "a person talking about my product", or a talking-head ad, for any product.
---

# UGC videos (any product)

Read `references/shared/RULES.md`, `WORKFLOW.md`, `SHORT-FORM-CRAFT.md`, `MOTION-EFFECTS.md` and `SOUND.md` first, and the product's brand brain.

## Ask first (always, before any output)

One message, a suggested answer for each, skipping what the brain already answers:

1. **Which way?** **A · your cartoon avatar** (free, recommended to start), **B · an AI creator** through a connected API (costs credits), or **C · you on camera** (a phone is enough).
2. **Product, audience and the one action** (comment a keyword, follow, visit a link).
3. **Platform and length** (9:16, 20–45 s; language of voice and captions).
4. **Voice:** your own, a TTS voice from `voices.json`, or (route B) the provider's.
5. **For B:** which provider is connected, and the **maximum spend** for this video. For C: when you can record.
6. **How much I do alone** (full auto / script gate / every step).

## The rule that never bends: a demo, never a testimonial

The person (cartoon, AI creator or you) **shows and explains** the product. They never claim to be a customer, never invent results, reviews or "I made ₹X with this". An AI person posing as a real customer is a fake review in law in many countries. Disclose AI people where the platform asks (e.g. an "AI-generated" label).

## Hooks

Write **40 hooks** in four groups of ten (a surprising result, a problem in the viewer's words, a "you're doing it wrong", a before → after). Score them against `SHORT-FORM-CRAFT.md` §1 and show the best 5 with your pick. The hook is on screen as text from frame 1, in first person and present tense, and the payoff is visible in the first frame.

## Route A · Your cartoon avatar (free)

Follow `product-focus-avatar`. It's the cheapest way to a consistent "person" who can make a video a day.

## Route B · An AI creator (connected API)

Works with any image + image-to-video provider the tool can call (Higgsfield is one; others work the same way).

1. **Key:** read it from an environment variable the user set (e.g. `HF_KEY`). **Never print it, echo it, log it or write it to a file.** If it's missing, tell the user how to set it in their own terminal.
2. **Read the provider's docs** (their `llms.txt` or API reference) for current model names, sizes and prices. Don't trust remembered prices.
3. **Cost first:** list every call (images, clips, seconds, resolution) with the price, and the total. Wait for OK. Draft at the cheapest resolution (e.g. 480p) and upscale only the approved take.
4. **Creator:** generate 4 creator options from a short description (age range, style, setting). The user picks one; lock that reference image.
5. **Frames:** for each beat of the script, make an image-to-image frame from the locked reference: same face, new room, outfit or gesture, and "no text, no captions" in every prompt.
6. **Clips:** image-to-video, 9:16, about 5 s each, one beat per clip. Check face consistency across clips; reject drift.
7. **Assemble** in the pipeline: clips as video layers on the HTML page, word-timed captions, real-product inserts, SFX and music, `mix.sh`, `check.sh`.

## Route C · You on camera

1. Write a **shot list**: the hook line to camera (first 2 s), 3–5 short takes, and B-roll of the real product.
2. Recording tips: phone at eye level, window light in front, 2 takes of every line, 2 s of silence before and after.
3. Edit with `product-focus-founder-edit` (word-boundary cuts, captions, real-product inserts).

## Every route

- **The real product** appears as it works today (captures, not mock screens).
- **Pace:** something changes at least every 1–2 s; the first 2 s are never still (`check.sh video.mp4 1`).
- **Safe zones:** nothing important in the top 220 px, the bottom 420 px or the right-hand icon column.
- **Test like a scientist:** if more than 60% skip in the first 2 s, change only the first 2 s and post again. Never repost the same body unchanged.
- Log the video, the spend and the hook results in the brain.


---

---
name: product-focus-slideshow
description: Make a TikTok photo slideshow or an Instagram carousel for any product, and the same slides as a 9:16 video for Reels and Shorts. It writes the hook and the slides in your voice, puts your real product screens on them, renders them on your computer with the free, open-source open-slideshow tool, checks that the words fit and stay clear of TikTok's buttons, and saves the pictures and caption ready to post. It can also post or schedule through your own Appeeky or Postiz account, only after you say yes to that exact slideshow. Use when asked for a slideshow, carousel, photo post, swipe post, slides for TikTok or Instagram, a week of slideshows, or to turn a script, reel or blog post into slides, for any product.
---

# Slideshows and carousels (any product)

Read `references/shared/RULES.md`, `WORKFLOW.md`, `SHORT-FORM-CRAFT.md` and `INSTAGRAM-POSTING.md` first, and the product's brand brain.

**What does what:** you write the words and choose the pictures. [open-slideshow](https://github.com/appeeky/open-slideshow) (by Appeeky, MIT) draws the slides on the user's computer and checks them. It calls no AI model and needs no account. This pack runs it and doesn't copy it.

## Ask first (always, before any output)

One message, a suggested answer for each, skipping what the brain already answers:

1. **What is it about, and for whom?** One topic per slideshow. Offer three hooks if they have no idea yet.
2. **Where does it go:** TikTok, Instagram, or both? Also as a video for Reels and Shorts?
3. **Who posts it:** the founder's own account or the product's? This decides the voice: "I" or "we".
4. **Which real screens** can go on the slides?
5. **The last slide:** what should people do (search the name, follow, comment a word)?
6. **How do you want to post it:** a folder you post from your phone (suggested), or through your Appeeky or Postiz account?

## Set up (once)

It needs Node 20 or newer. The first run downloads the tool and its packages from npm (about 110 MB), so **ask before the first run**. Keep the version pinned, so a later release can't change the slides:

```bash
export OPEN_SLIDESHOW_DIR="$PWD/slideshows" && mkdir -p "$OPEN_SLIDESHOW_DIR"
npx -y @appeeky/open-slideshow@0.2.0 init --name "PRODUCT"
npx -y @appeeky/open-slideshow@0.2.0 themes
```

Below, `oss` stands for `npx -y @appeeky/open-slideshow@0.2.0`. Set `OPEN_SLIDESHOW_DIR` again in every new terminal. No Node? Say so, and offer to install it, or write the slides as text for now.

`themes` draws one picture with all 10 looks. Show it and let the user pick once. Then write the brand's facts into `slideshows/open-slideshow.yaml` under `brand:` (`one_liner`, `audience`, `tone`, `claims_never`, `words_to_avoid`, `cta`), from the brand brain only.

## Write the slides

**5 to 8 slides. One idea each. Under about 25 words a slide.**

1. **Cover: the hook.** Under 10 words, and specific. Say something a person would say ("I make product videos by typing"), not a headline about the product.
2. **Middle slides: pay it off.** If the cover promises 3 things, there are 3. The title is the point; the body is how or why.
3. **The product comes near the end,** where it answers the problem, not on the cover.
4. **Last slide: one action.**

**Shapes that work:** tips, mistakes and fixes, a story, before and after, a ranking that counts down, a checklist, myth and fact, how-to, a fair comparison. Run `oss templates` to see them drawn. A story or a before-and-after needs the user's real details; ask, never invent.

**Things to test, not promises.** People who grow apps with slideshows often say three things: post as a person, not as the app; keep the app to the last slides; and post often, because most slideshows get few views and a small number carry the account. Try them and read your own numbers. Never promise views, and never quote someone else's numbers as a fact.

Save it as a file, for example `slideshows/first.yaml`:

```yaml
id: typing-product-videos        # lowercase, digits and dashes
theme: pastel-pop                # the look they picked
colors: {bg: "#F8F1E4", fg: "#141414", accent: "#FFB547", muted: "#3D382F"}   # the brand's own colours
size: "4:5"                      # fits TikTok and Instagram
full_cover: false                # false when the cover picture is a screen, not a photo
slides:
  - {kind: cover, title: "I make product videos by *typing*", image: REF}
  - {kind: tip, title: "Say what you *want*", body: "Open Claude in your product's folder.", image: REF}
  - {kind: screenshot, title: "Pick a voice", image: REF}
  - {kind: text, title: "Free and *open source*", body: "Search Product Focus Videos on GitHub."}
caption: "Which would you make first?"
hashtags: [buildinpublic, productvideo]
accounts: [instagram, tiktok]
```

- **Kinds:** `cover`, `tip` (numbers itself), `list` (`items:`), `quote` (`author:`), `bridge`, `screenshot` (inside a phone), `app` (needs an icon), `text`.
- **`*stars*`** give 1–3 words the accent colour.
- **Colours** from the brand brain work on the page looks (`magazine-cream`, `editorial-ink`, `clean-note`, `pastel-pop`, `navy-study`, `terracotta-warm`). On the photo looks only the accent changes.
- **Caption:** one or two lines that add something, not a summary. 3–5 hashtags, in `hashtags` only.

## Pictures

- **Product screens are real captures** (`PRODUCT-TYPES.md`), re-checked against what is live today. A phone screen goes on a `screenshot` slide.
- **Fit wide screens to the card first.** The tool crops a picture card to about 5:3 (3:2 on the cover) and cuts words off the sides, and its check doesn't notice:

  ```bash
  bash references/shared/tools/slide_card.sh capture.png card.png F8F1E4 tip          # or: cover
  bash references/shared/tools/slide_card.sh capture.png card.png F8F1E4 tip 800:480:120:60   # crop w:h:x:y first
  ```
- **Bring each one in** with `oss image import card.png`. It prints the name to use as `image:`.
- **Photos:** `oss image search "desk lamp at night"` finds free ones. Use only `cc0`, `pdm` or `by-*` licences, and credit the author in the caption for `by-*`. Record a licence (`oss license REF own`) only when the user told you it's theirs. No faces that seem to recommend the product, no children, no other brands' logos.

## Make it and look at it

```bash
oss new slideshows/first.yaml
oss render typing-product-videos
```

Later changes go in `slideshows/decks/<id>/deck.yaml`; then render again.

**Open `renders/sheet-safe.jpg` yourself, every time.** The red areas are TikTok's buttons and caption. The written check passing is not enough. Go slide by slide:

- the hook reads at thumbnail size;
- no word is cut off, inside the pictures too;
- no important word sits under red;
- each picture fits its slide, and no slide is half empty;
- every claim is true today, and the banned words in `RULES.md` are gone.

Fix, render, look again. Then show the user `renders/sheet.jpg` and ask for changes. `oss preview <id>` makes a page where they can swipe it like a phone.

**Also as a video:** `oss video <id> --seconds 3` writes `renders/video.mp4` (9:16). It has **no sound**. Either the user adds a sound in the app when posting, or you add a voice and composed music (`SOUND.md`, `tools/mix.sh`) and run `check.sh`. Slides hold still longer than a reel should, so for a real reel use `product-focus-reel`.

## Give it to them, or post it

**A folder (the default).** `oss publish <id> --to export --yes` saves the pictures, `caption.txt` and any photo credits in `slideshows/exports/<id>/`. If you exported before and now have fewer slides, export to a new folder (`--out`), because old pictures stay in the old one. Posting from the phone lets them add a trending sound, which can only be picked in the app. On a Mac, `--to photos` puts them in a Photos album instead; ask first.

**Posting for them.** This is the one skill in the pack that can post, and only like this:

1. The user asked for it, and has their own [Appeeky](https://appeeky.com) or [Postiz](https://postiz.com) account with TikTok or Instagram connected. These are other companies' services: the pictures and caption are sent to them, and they may charge. Say so once.
2. The key is already in the environment (`APPEEKY_API_KEY`, or `POSTIZ_API_KEY`). **Never ask for a key in chat, print it or write it to a file.** If it's missing, tell the user how to set it in their own terminal.
3. Run it **without** `--yes`. That posts nothing and shows what would happen:
   `oss publish <id> --to appeeky --when 2026-12-21T18:30:00+05:30`
4. Show the sheet, the caption, the account and the time with its time zone, and ask: "Post this?"
5. Only after a clear yes **to this slideshow**, run the same command with `--yes`. "Looks good" about the slides is not a yes to posting. One yes covers one slideshow. For a week's plan, list every slideshow with its account and time, and get a yes to that list.
6. Report what was sent and when it goes out. If it fails, say so and don't try another route.

For the user's own product on TikTok, suggest `tiktok: {disclosure: own_brand}`. `tiktok: {inbox_draft: true}` sends it to their TikTok inbox, so they can add a sound and post it themselves. Never use `--again` (posts a second copy) or `--scheduled` (posts every waiting slideshow) unless the user asked for exactly that.

## After posting

- Posted from the folder? Set `status: published` in its `deck.yaml` once they say it's up. Version 0.2.0 doesn't do this after an export, and refuses the numbers until it's set.
- A day or more later, ask for the numbers: `oss results record <id> --platform tiktok --views N --likes N --saves N`. `oss insights` compares the slideshows once there are a few.
- Change one thing at a time: the same slides with a new cover tells you about the hook.
- Log it in the brain: the topic, the hook, where it went, the numbers.
- Once the user approves a look, save the theme, colours and slide order in `video-brain/STYLE-LOCK.md`.


---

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


---

---
name: product-focus-research
description: Find the reels that are working in your product's niche, study them frame by frame, and turn them into a playbook of reels for your own product. Ranks reels by how far each beat its own account (the outlier rule), breaks each one down (hook, music, visuals, cuts, middle, CTA, format), maps each onto your real product screens, and orders them cheapest and strongest first. Works from a list of links you paste, a list of competitor accounts, or a topic. Use when asked "what's working in my niche", "study these reels", "find viral reels for my app", "analyse my competitors' reels", "build a content playbook", or when someone pastes 5 or more reel links.
---

# Research the reels that work, then plan yours

**What you get:** a private playbook (`research/PLAYBOOK.md` in the product kit): every reference reel broken down, its format named, a version for your product in two lines, and the order to make them. Then `product-focus-replicate` builds them one at a time.

**Everything here stays private.** Other creators' videos, transcripts, breakdowns and handles never go in a public repo or a deliverable. Downloads are deleted when the study is done; only your written notes stay.

Read first: `references/shared/REEL-FORMATS.md`, `RULES.md` (the reference-video rules), `INSTAGRAM-POSTING.md`, and the product's kit if it exists (`product-focus-kit`).

## 1 · Ask first (one message, a suggested answer for each)

1. **Where do the reels come from?** Links you paste (best), competitor accounts (6–8 handles), or a topic I search for? If none, I'll suggest accounts from the App Store and their websites and show you the list first.
2. **How many?** 10 for a quick read, 50 for a full playbook. More reels means more downloads and time.
3. **Your product and goal.** Which product (kit path), who it's for, and what a reel should make people do.
4. **What you can film or record.** Real screens you already have; whether you can go on camera; whether you have a mascot or avatar.
5. **Your accounts.** Which accounts will post, and are they Creator or Business?
6. **Read-only browsing.** May I use your signed-in browser to read profiles and view counts? I never like, follow, comment or DM.

## 2 · Find the outliers

An **outlier** is a reel that beat its own account: views at least **5×** the account's median reel (or **3×** when you have fewer than 20 of its reels). A big account's normal post isn't worth copying; a small account's 20× hit is.

For each account, list the recent reels with views, likes, comments, length and date. Ways to get them, in order:

1. Links the user pastes.
2. The user's signed-in browser, read-only (with their OK).
3. A research skill, if installed: `ig-viral` (ranks by outlier, names the hook formula) or `viral-outliers` (5× rule, transcripts). See `SKILL-MAP.md`.

Flag likely paid boosts (like rate far below the account's usual). Show the ranked table before going on.

## 3 · Fetch and break down each reel

For each reel, follow `product-focus-replicate` steps 2–4: fetch (ask first), save the facts, transcribe, contact sheets, cut rate, loudness, music check. Write one breakdown row per reel in `research/BREAKDOWNS.md` (template: `references/templates/reel-breakdown.md`).

Batch tips:

- Name files `NN_<id>.mp4` so the order is kept; keep an `INDEX.csv` (number, link, creator, views, length, format, has speech).
- Expect about a third to be music or text only. Their transcripts are unreliable; read the on-screen text from frames.
- Run the transcription once for all reels, then the frame sheets, then read everything.

## 4 · Map them onto your product

For each reel, two lines: the format, and your product's version (the hook line and the real screen that proves it). Drop any reel that needs a feature you don't have. Never fake it.

Then write `research/PLAYBOOK.md`:

- **Top formats for this niche** (from `REEL-FORMATS.md`), with the evidence (which reels, how far above their median).
- **The reel list**, ordered by cost and strength: what's cheapest to make with what you have, first.
- **What you need to record** (for example "a 20 s phone recording of the full unlock flow").
- **Posting plan** from `INSTAGRAM-POSTING.md`: which account posts which format, and the rhythm the founder can keep.
- **Open questions** for the founder, each with a suggested answer.

## 5 · Hand off

Ask which reel to make first. Build it with `product-focus-replicate`. After each reel posts, add its 48-hour numbers to `reels/REELS-LOG.md`, and after 10 posted reels, reread the playbook against what worked (`ig-audit` helps if installed).

Delete the downloaded reference videos when the reels you need from them are made.


---

---
name: product-focus-kit
description: Set up a private reel kit for one product, so any new Claude session can pick up where the last one stopped and keep making the same reels. Creates a folder (and optionally a private GitHub repo) with START-HERE.md, a starter prompt, the brand brain, the voice and tone, the cast (mascot, avatar, voices), the reference-reel breakdowns and playbook, a log of reels done and next, a map of where every heavy file lives on the computer, and its own skill so one command starts a new reel. Heavy media (videos, recordings, voice audio) stays on the computer; the repo holds text and small images. Use when someone says "set up a kit for my product", "make a starter folder for my app's videos", "so a new chat knows my product", "private repo for my reels", or starts reels for a new product.
---

# A private reel kit for one product

**What you get:** a folder like this, for one product, that a new session can read in two minutes and then keep making reels in the same style.

```
<product>-reels/                 private (a git repo if you want one)
├── SKILL.md                     makes the kit a skill: /<product>-reels starts the next reel
├── START-HERE.md                read first: the product, the rules, where everything is, how to make the next reel
├── STARTER-PROMPT.md            paste this into a new Claude session
├── brain/
│   ├── BRAND-BRAIN.md           the product: name, what it does today, audience, colours, fonts, logo
│   ├── VOICE.md                 how the product talks: tone, words to use and avoid, sample lines
│   ├── CAST.md                  mascot, avatar, presenters and their voices
│   ├── ACCOUNTS.md              which accounts post, Creator or Business, collabs, CTA keyword, who sends DMs
│   ├── STYLE-LOCK.md            the approved look of each format
│   ├── DECISION-LOG.md          dated decisions, in the founder's words
│   └── OPEN-ITEMS.md            what's waiting, and on whom
├── reels/
│   ├── REELS-LOG.md             every reel: done, scheduled, next; files; 48-hour numbers
│   └── <reel>/POST.md           one folder per reel: caption, cover, sound, accounts (+ build notes)
├── research/
│   ├── PLAYBOOK.md              formats that work in the niche and the reels to make next
│   ├── BREAKDOWNS.md            one row per reference reel
│   └── refs.csv                 reference links and facts (no video files)
├── assets/
│   ├── ASSETS.md                where every heavy file lives on the computer, and what it is
│   └── small/                   small images worth keeping in the repo (mascot stills, avatar poses), if the founder agrees
├── media/                       git-ignored: videos, recordings, voice audio, renders
│   └── library/                 the asset library: 3D clips, plates, voice takes, avatar poses, cut screens (ASSET-LIBRARY.md)
└── .gitignore
```

Templates for every file are in `references/templates/kit/`. Two are renamed so they don't load by accident: save `SKILL.template.md` as the kit's `SKILL.md` and `gitignore.template` as its `.gitignore`, replacing `PRODUCT` with the product's name (lowercase with hyphens in the skill name, for example `acme-reels`).

## 1 · Ask first (one message, a suggested answer for each)

1. **Product and folder.** The product's name and repo. Where should the kit live? (Suggest `~/Developer/<product>-reels`, next to the repo, not inside it.)
2. **Private repo?** Push the kit's text to a private GitHub repo so any session can clone it? If yes, the founder creates the empty private repo (or allows `gh repo create --private`).
3. **What exists already?** Finished reels, raw screen recordings, the mascot (files, 3D model), the founder's avatar art, voice samples, captions, earlier chats or docs. Where are they?
4. **Small images in the repo?** Mascot stills and avatar poses are small and help a new session. Include them, or keep only paths? (Private repo: suggest include. Never put them in a public repo.)
5. **Accounts.** Which accounts post, Creator or Business, the CTA keyword and who answers DMs.
6. **Voices.** Which voice for each presenter (for example a female voice for the mascot and a male voice for the founder's avatar), and the voice account.
7. **Rhythm and promises.** How often they can post, and anything a reel must never promise.

## 2 · Build the kit

1. **Copy the templates** from `references/templates/kit/` and fill them in from the product repo, its live site or App Store page, the founder's files and earlier notes. Every blank becomes a question, never a guess.
2. **Inventory the assets.** Find every reel, recording, mascot file, avatar image and voice file the founder pointed to. For each, write one line in `assets/ASSETS.md`: path, what it is, length or size, where it came from. Don't move or delete originals.
   - **Heavy files** (videos, recordings, audio, 3D models): leave them where they are, or copy them into `media/` (git-ignored) if the founder wants one place. The repo only holds the path.
   - **Asset library:** `asset_lib.py init media/library`, then save what's already made (approved 3D clips and plates, voice takes, avatar talking poses, cut screens) so no reel makes them again (`ASSET-LIBRARY.md`).
   - **Small images:** copy into `assets/small/` only if the founder said yes.
3. **Log the reels.** Every finished or posted reel gets a row in `reels/REELS-LOG.md`: title, file, length, format, presenter, voice, accounts, link if posted, numbers if known. Planned reels go under "Next".
4. **Bring in the research.** If there's a reel study, put the playbook in `research/PLAYBOOK.md` and the breakdowns in `research/BREAKDOWNS.md`. Never copy the reference videos.
5. **Write `START-HERE.md`** so a new session knows, in two minutes: what the product is, the rules, the cast and voices, what's done and next, how to make the next reel (which skills, which tools), and where every file is.
6. **Write `STARTER-PROMPT.md`:** the message to paste into a new session (template included).
7. **Write `SKILL.md`** so the kit is a skill. Name it `<product>-reels`. Install it by linking the kit folder into the skills folder (ask first, it changes global config):

   ```bash
   ln -sfn ~/Developer/<product>-reels ~/.claude/skills/<product>-reels
   ```

   Then `/<product>-reels` in Claude Code starts the next reel with everything loaded.
8. **Privacy check before any push:** no API keys, no `.env`, no video or audio files, no other creators' videos, no customer data. Run `git status` and read the list of files before the first commit.
9. **Commit and push** (only to the private repo, only if the founder asked).

## 3 · Keep it current

After every reel, and in the same session:

- add the reel to `reels/REELS-LOG.md` and its `POST.md` to `reels/<reel>/`;
- add new files to `assets/ASSETS.md`;
- add decisions to `brain/DECISION-LOG.md` and update `OPEN-ITEMS.md`;
- update `STYLE-LOCK.md` when the founder approves a new look;
- commit and push the kit if it has a repo.

## Several products

One kit per product, each in its own folder and repo, each with its own skill (`/acme-reels`, `/shop-reels`…). Never mix casts, voices or accounts between kits. Start each request with the product's name when more than one kit is installed.


---

<!-- file: shared/ASSET-LIBRARY.md -->
# The asset library: make it once, reuse it in every video

**The rule:** a heavy asset is made once, saved in the product's library, and reused. A new video only makes what the library doesn't have yet. Nothing heavy is ever rendered or generated again because a folder was wiped or a new chat started.

## Why: where a 3D reel's time went

Measured on a real 20.6 s mascot reel and a 36.6 s one, made the old way (every asset made fresh for each reel, in a temporary folder):

| Step | Old way | With the library |
|---|---|---|
| 3D character frames (Blender Cycles, CPU, about 13 s a frame) | 157 frames ≈ 35 min (20.6 s reel); 293 frames ≈ 64 min (36.6 s reel). Made again for every reel, and lost when `/tmp` was wiped | **0 frames.** Clips come from the library; a missing clip is 24 frames ≈ 5 min, once |
| Voice takes | Generated again for each version (time and credits) | Reused when the line, voice and settings match |
| Screen recordings | Downloaded and cut again for each reel | Cut once into short, colour-fixed clips per screen |
| Assembly (frames + text + encode) | One process writing a PNG per frame, then encoding: 130 s for 20.6 s | `clip_reel.py`: frames go straight into ffmpeg in parallel: 18 s for the same reel |
| **Total machine time** | **~40–70 min** | **~1–2 min** (plus the review) |

Talk-bob, push-in zoom and entry pops used to be baked into every 3D frame, which is why every reel needed its own render. Now they're done in 2D at assembly time, on top of a loop that never changes.

## Where the library lives

In the product's kit (`product-focus-kit`), at `media/library/` (git-ignored; on macOS the tool uses APFS clones, so copies cost almost no disk). **Never in `/tmp` or a cloud container's scratch folder:** those are wiped, and the next reel starts from zero.

```
media/library/
├── library.json                manifest: every asset, its inputs, size, and the minutes or credits it cost
├── mascot-clip/<camera>-<clip>__<key>/0000.png …    3D character on transparent background, 12 fps loops
├── plate/<camera>__<key>/plate.png                  the room without the character, one per camera
├── voice/<line>__<key>/take.mp3 + words.json        a TTS take and its word timings
├── avatar-talk/<set>__<key>/<pose>/…                the avatar's talking poses (talk_pose.py output)
├── capture/<screen>__<key>/clip.mp4                 a real screen, cut, cropped, bt709, 1080 wide
└── sfx/, music/, still/
```

## The tool: `tools/asset_lib.py`

Every asset is saved under a **key made from its inputs**: for a voice, the voice, model, settings and exact text; for a 3D clip, the `.blend` file's content, the camera, the clip and the size. Change any input and the key changes, so a stale asset is never reused by mistake.

```bash
L=<kit>/media/library
python tools/asset_lib.py init $L
# before making anything: is it already there? (exit 0 + path, or exit 3 + key)
python tools/asset_lib.py get $L voice voice=<id> model=<model> stability=50 similarity=75 text="One more reel."
# after making it: save it, with what it cost
python tools/asset_lib.py put $L voice line-03 take.mp3 words.json -- voice=<id> model=<model> stability=50 similarity=75 text="One more reel." --credits 20
python tools/asset_lib.py put $L mascot-clip wide-phone frames/ -- model=C1 camera=wide clip=phone size=1080x1920 fps=12 --file mascot.blend --cost 312
python tools/asset_lib.py list $L
python tools/asset_lib.py plan $L needs.json     # before a video: what's reused, what's missing, minutes and credits
python tools/asset_lib.py stats $L               # minutes and credits saved so far
```

## The fast assembler: `tools/clip_reel.py`

One JSON file describes the video: shots (a library clip over a plate, with zoom, talk-bob from the voice, and a pop), text and captions, the audio. It loads and scales each clip once, renders in parallel parts straight into ffmpeg, joins them and muxes the audio. The full spec is at the top of the file.

```bash
python tools/clip_reel.py work/reel.json     # 20.6 s reel: 18 s on a 4-core laptop
```

Then mix and check as usual (`mix.sh`, `check.sh`). For HTML pages (`render-film.mjs`) the same rule holds: avatar poses, captures and voices come from the library; only the page is drawn.

## Building the library (once per product)

Do this when the cast is approved, before the first series, and add to it as reels need new things:

1. **3D character:** for each camera you use (wide, medium, close), render the room once as a plate, then the character alone on a transparent background: a 2 s loop (24 frames at 12 fps) per expression, and each action (wave, phone, reading) at its own length. Render the clips the next reels need first; the rest can run overnight. Resume skips finished frames.
2. **Voices:** save every approved take with its word timings. Two versions of a reel with the same line share one take.
3. **Avatar:** save the `talk_pose.py` output for each pose once the strips are approved.
4. **Screens:** cut each usable screen (S1, S2…) once from the recordings: crop the status bar, fix iPhone HDR, scale to 1080 wide. Keep a list of which recording and time each came from.
5. **Sound:** keep the SFX and music beds the series uses.

## How a new video uses it

1. Write the beat table. For each beat, list the assets it needs (`needs.json`).
2. `asset_lib.py plan`: everything found is reused. Tell the founder the minutes and credits only for what's missing, and ask before spending credits.
3. Make only the missing assets, and `put` each one as it's made.
4. Assemble with `clip_reel.py` (or the HTML page), mix, check.

**Target:** a reel whose assets are all in the library takes about 5 minutes from approved script to checked file.

## Rules

- Library assets follow every other rule: approved character art only, real product screens only, the founder's avatar and voice stay in the private kit, never in a public repo.
- Never put another creator's footage, audio or art in the library.
- When an approved asset changes (a new outfit, a new `.blend`), its key changes. Make the new one; keep the old one until no live series needs it.

<!-- file: shared/BRAND-BRAIN-TEMPLATE.md -->
# Brand brain: fill this in once per product (the video skills read it before every video)

Save the filled copy in the product's repo, as `video-brain/BRAND-BRAIN.md` (the folder every skill looks in), and point the skills at it. **Anything left blank is a question for the founder, never a guess.** One brain per product. Never reuse another product's values.

## 1 · Product truth

- **Product name**, how it's **written**, and how it's **said** (pronunciation for TTS: spell it the way it sounds if the voice gets it wrong):
- **One-line promise** (the after-state for the customer, not a feature list):
- **Tagline used in videos:**
- **Who it's for** (the ICPs, in priority order):
- **Where the real product lives:** live URL, sample/demo workspace URL, local dev command, repo path:
- **What is LIVE today** (date checked, commit). Only these may be shown working:
  - …
- **What is NOT live** (never show as working; label as roadmap if mentioned at all):
  - …
- **Claims we must never make** (legal or platform policy, e.g. review gating, fake reviews, rankings):
- **Price and trial** (exact, with source page):
- **Numbers we can quote, each with its source** (market size, traction). No source, no number:

## 2 · People

| Name | Role on screen (exact wording) | Appears in videos? | Notes (how to recognise them in footage) |
|---|---|---|---|

- **People never shown:**
- **Who may be named or tagged** (consent on camera):

## 3 · Brand

- **Colours** (exact hex): canvas / text / brand / CTA / accent / dark stage (if any):
- **Fonts** (headings, body) and where the font files are:
- **Logo files** (the current one only) and any **retired logo** that must never appear:
- **Motion tokens** (durations, easing), if the product has a design system:
- **Design-system source of truth** (file paths):

## 4 · Words

- **Banned on screen and in voice** (default: demo, sample, practice preview, example, illustration; add more):
- **Words for investors only / never for investors:**
- **Languages** per platform:

## 5 · Formats and voices

| Format | Platform(s) | Audience | Language | Voice (provider + voice_id + settings) | Characters (ids from `video-brain/CAST.md`) | CTA (exact words) |
|---|---|---|---|---|---|---|
| Short reel | Instagram / Shorts | | | | | |
| Founder video | LinkedIn / X | | | founders' own voices | | |
| Investor video | email / LinkedIn | | | | | "Let's talk" |
| Product video | everywhere | | | **choose and record here** | | |

## 6 · Assets and footage

- **Raw footage folder** and clip table (clip, what it is, orientation, HDR?, audio track to use, usable lines with seconds):
- **Product captures** (file, date or commit, what claim it supports):
- **Capture scripts:**
- **Music and SFX:** composed in code (`tools/synth_kit.py`, `tools/sfx_kit.py`) unless the founder supplies licensed tracks:

## 7 · Working rules for this product

- **Autonomy** (from the kickoff): full auto / script gate / every step:
- **Cast file:** `video-brain/CAST.md` (see `CAST.md`). **Style lock:** `video-brain/STYLE-LOCK.md` (written after the first approved video of each format).

- **Who approves before voice or render:**
- **Post or deliver?** Default: deliver files privately; the founders post.
- **Commit policy:**
- **Credit or budget limits** (TTS credits):
- **Where decisions are logged:**

<!-- file: shared/CAST.md -->
# Characters and mascots (the cast)

Use this whenever a video has a recurring character: a skit duo, a mascot, a 3D character or a narrator with a face.

**Each product has its own cast.** A business with several products keeps one cast file per product and never mixes them. The `product-focus-cast` skill adds, edits and retires characters. Every format skill reads the cast before it scripts.

## Where the cast lives

- **The cast file:** `video-brain/CAST.md` in the product's repo, next to `BRAND-BRAIN.md`.
- **Art:** `video-brain/cast/<character-id>/`.
- **Several products in one repo:** `video-brain/<product>/CAST.md`.
- **Always confirm the product first.** Ask "Which product is this video for?" before loading a cast. Never assume the product from the character's name.

## One entry per character

```
### <Display name>  (id: <lowercase-id>, product: <product>, status: active | retired | draft)
- Kind: human cartoon | animal | object/mascot | 3D character | abstract shape | real person (consented)
- Role in the story: sceptic | believer | guide | narrator | comic relief | customer-type stand-in (never a fake real customer)
- One-line personality, plus 3 traits, and what they would never do or say
- Look: approved art files (paths), the poses/expressions available, the colours they own, scale on a 1080×1920 frame
- Voice: provider + voice_id + model, pitch/speed/style settings, language(s), accent, a 1-line sample read, or "silent" (speaks only through captions, sounds or gestures)
- Catchphrase(s) (optional, used sparingly) and words they never use
- Relationship to the other characters (who teases whom, who explains)
- Allowed formats: reel / product / investor (bridge only) / LinkedIn / none
- On-screen rules: where they stand, how they enter and leave, shrinking to a corner avatar when the real product is on screen
- Consent and rights: who owns the art, licence, consent if a real person, date approved
- Series they belong to, and first episode
```

## Rules for every character

1. **Characters are clearly characters.** A character is never presented as a real customer, a real review or a real result. When a character speaks a customer's words, the words come from real feedback that the founder confirmed. Otherwise they're the character's own lines.
2. **Approved art only.** Use the files listed in the cast entry.
   - Never redraw, restyle or "improve" a character.
   - Create a new character (in code or with an image generator) only when the founder chose "create one" (see "Three ways to get a character"), and use it only after they approve it and it's in the cast.
   - A missing pose or expression is a question, not a drawing.
3. **One voice per character, locked.** Generate every line with the same voice_id, model and settings, and audition before the first episode. A character's voice never changes mid-series unless the founder says so; then re-voice that series and log it.
4. **One character speaks at a time.** Each line has a speaker id. Mouths or emphasis follow only that character.
5. **The real product stays the hero.** During product shots the characters step aside (corner avatars or off screen). They may point at, tap or react to the real screen; they never cover it.
6. **No borrowed characters.** Never use or resemble another company's mascot, a film or cartoon franchise, a celebrity or a real public figure.
7. **Consistency beats novelty.** Size, position, colours, voice, catchphrases and the stage stay the same across episodes. Only the situation and the hook change.
8. **Products never mix.** A character from one product never appears in another product's video, unless the founder explicitly makes a crossover and both casts record it.

## Three ways to get a character

Ask this in the kickoff (`WORKFLOW.md` §1A, question 5), and again whenever someone asks for a character video and the cast is empty.

| The founder says | What you do |
|---|---|
| **"We have characters"** | Ask for the files, or a link or description. Check them (see "Check the art" in `product-focus-cast`). Write one cast entry each with `status: draft`, audition the voices, run the screen test, then set `active`. Never redraw them |
| **"No characters"** | Don't add any. Use the product, a narrator, the founders or text. Don't ask again unless they bring it up, or a format needs one (then offer once) |
| **"Create one for us"** | Ask the four quick questions: kind, job next to the product, personality in three words, audience. Then design an **original** character **in code**: a layered SVG rig with body, head, eyes that blink, brows, and 6–9 mouth shapes for lip-sync, drawn from simple shapes in the product's colours. Show a sheet of **three different directions** (shape, proportion, colour) on the product's light and dark backgrounds. The founder picks one; refine it into front, three-quarter and one action pose. Then run the voice audition and the screen test |
| **"Not sure"** | Suggest three ideas that fit the product and audience (for example: a sceptical owner and a believing helper; a small mascot built from the logo's shapes; no character, with the founder on camera), each in one line with why. Let them pick, or choose "none" |
| **"Make me into a cartoon" (own photo)** | Follow `product-focus-avatar`: consent first, Claude writes the 8-pose sheet prompt, the founder makes the sheet in any free image AI (or a connected API), `tools/avatar_cut.py` cuts it, then one talking strip per pose (closed / open / oh, from the image AI) goes through `tools/talk_pose.py` so every pose talks with its own drawn mouths. The approved avatar gets a cast entry like any character |
| **"Use an image generator"** | Only if a tool is connected and the founder asks for it. First lock one reference sheet (front, side, back, 4 expressions), then generate every pose from that sheet. Check consistency yourself (face, colours, proportions) before showing anything, and reject drifting images. The approved sheet becomes the cast's art |

**When Claude creates a character:** it's original, never a lookalike of a known mascot or franchise. The design is a proposal until the founder approves it. The approved files are saved in `video-brain/cast/<id>/` (the SVG rig, a PNG of each pose, and the sheet), and are never redrawn after that.

## Adding a new character

When the founder says "add a character", ask these together, in one message, with suggested answers:

1. Which product is it for, and which series or formats?
2. What's their name, what kind of character are they, and what's their role next to the existing cast (sceptic, believer, guide, narrator…)?
3. What's their personality in three words, and what would they never say?
4. **Art:** do you have approved art (files, poses, expressions, a 3D model or turnaround), or should I list the exact poses we need for you to commission?
5. **Voice:** pick from 2–3 auditioned voices, a shifted version of an existing cast voice, or silent?
6. **Language and accent?**
7. Should they replace someone, join the existing duo, or start their own series?
8. **Rights:** who owns the art, and if it's based on a real person, do we have their consent?

**Then:**

1. Write the entry with `status: draft`.
2. Run a 10–15 s **screen test**: the new character with the existing cast, one line each, at the final size, with the real product run.
3. Show it to the founder. Only an approved screen test changes the status to `active`.
4. Log it in the brain's decision log.

## Edge cases (decide these, never improvise them)

| Situation | What to do |
|---|---|
| **One character only** (a solo mascot) | Use a narrator-and-mascot structure, or the mascot talking to the camera. The open loops come from on-screen questions instead of a second character |
| **Three or more characters** | At most two speak in any one beat. Each speaker gets a different screen side and a name tag in the first episode. Give the new one a clear job, or the scene gets crowded |
| **A silent or non-speaking mascot** (a 3D logo, an object, an animal) | It communicates through expressions, gestures, sound cues and captions. A narrator or a second character does the talking. Never invent a voice for it |
| **A 3D or animated mascot** | Use only the approved model, renders or clips the founder supplies (turntables, poses, loops). Never redraw or recolour it. See "3D mascots" below |
| **Characters in several languages** | The same voice_id with a multilingual model, or a second voice approved per language. The subtitle language follows the platform's audience. Re-audition the name's pronunciation in each language |
| **A character added in the middle of a series** | Introduce them on screen, with a name tag and one line of "who I am" in their first episode. The existing cast reacts. Never assume viewers know them |
| **Retiring or replacing a character** | Set `status: retired` with the date and reason. Never delete the entry. Don't show them again unless the founder says so, and never re-voice old episodes |
| **The founder asks for a crossover** (a character from another product) | Confirm it's on purpose. Both products' casts record the crossover. Each product's brand and real product stay separate in the frame |
| **Art is missing a pose, angle or expression** | Ask. Offer the closest existing pose or a camera framing that avoids it. Never draw or AI-generate it silently |
| **Kids or a vulnerable audience** | No scary, mocking or unsafe actions. No pressure-to-buy lines. Characters don't ask viewers for personal data |
| **A real person as a character** (a founder playing a role) | Label it as a skit. Get consent on file. Never present it as an unscripted customer moment |
| **The voice provider or voice is unavailable** | Stop and tell the founder. Offer the closest audition. Never swap voices silently |
| **The character's catchphrase gets repetitive** | Use it at most once per episode, and not in every episode |
| **Sensitive topics** (health, money, religion, politics) | Characters don't joke about them, and they make no claims about them beyond what the product does |
| **The founder has only a logo** | Offer a mascot built from the logo's shapes and colours (proposal sheet first), or no character |
| **The founder has one flat image** (no layers, one pose) | Animate it as a cut-out: gentle bob, squash on emphasis, a blink and mouth overlay drawn to match. Ask for layered art or more poses for a longer series. Never redraw the face |
| **The founder sends a sketch or photo of a costume or toy** | Treat it as the brief. Propose a clean code-drawn version that keeps its features, and use it only after approval |
| **The founder wants a famous or another brand's character** | Say no, explain rule 6, and offer an original character with the same energy |
| **The founder wants a cartoon of themselves or a real person** | Only with that person's consent, recorded in the cast entry. Label skits as skits. Use their own voice only if they record it or consent to a clone |
| **The founder wants a cloned voice** (their own) | Only their own voice, with their consent and a voice slot on their account. Otherwise pick from library voices |
| **The founder changes their mind about a character mid-series** | Retire it (never delete it), introduce the replacement on screen, and update `STYLE-LOCK.md` |
| **The voice doesn't support the character's language** | Audition a multilingual model or a second voice for that language. Never ship a mispronounced line; check it with a transcript |
| **A character conflicts with the product's brand look** | The brand wins. Place the character on the product's colours; don't recolour the product to suit the character |

## 3D mascots (what worked)

- **Only the approved model.** Open a copy of the approved file (for example a `.blend`), never the master, and never save over it. Pose it with the rigs and expression scripts that come with it. Don't change its shape, colours or materials.
- **Build an original room around it** (a desk at night, a bedroom, a street). Never copy a reference reel's set.
- **Light the mascot on its own.** Keep the mascot's studio lights linked to the mascot only (light linking), dimmed for night scenes, and light the room separately, so the mascot always looks the way the brand approved.
- **Animate the character "on twos"** (12 poses a second) and move the camera at 30 fps. It reads as hand-made and renders faster.
- **Real product inside the scene:** show real screen recordings as phone-screen shots or cut to them full-screen. Never model a fake app screen on the phone.
- **Stills first.** Render 4–6 stills (hook, phone moment, payoff, end) for approval before building the clip library.
- **Render a clip library once, never a whole reel.** Rendering every frame of every reel in Blender Cycles took 35–64 minutes a reel. Instead, render a plate per camera and the character alone on a transparent background (a 2 s loop per expression, each action once), save them with `tools/asset_lib.py`, and assemble each reel from them with `tools/clip_reel.py` in under a minute. Talk-bob, zoom and pops are added there, not rendered. See `ASSET-LIBRARY.md`. Keep the library in the kit's `media/library/`, never in `/tmp`.
- **Lip-sync:** a 3D mascot with a mouth rig gets the same mouth track as a 2D avatar (`mouth_track.py`), mapped to its mouth shapes. A mascot with no mouth talks through bounces, blinks and captions.

## How each format uses the cast

| Format | Characters |
|---|---|
| Instagram reel or Short | The main use: a skit series with the cast. In product runs, they become corner avatars |
| Product video | Optional host or guide: an intro line, reactions, an outro. The real product fills the screen |
| Investor video | Only as a short bridge between chapters or in a product clip. The founders present, and characters never state numbers |
| LinkedIn / X | Usually none. Founders are the voice. A character may appear in a clip that's reused from a reel |
| Founder edit | None, unless the edit inserts a reel clip |

<!-- file: shared/EDGE-CASES.md -->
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

<!-- file: shared/INSTAGRAM-POSTING.md -->
# Posting a reel on Instagram (any product)

Claude never posts a reel. (A slideshow is the one exception, and only after a clear yes: `product-focus-slideshow`.) It hands the founder a finished file and a `POST.md` with everything needed to post it in two minutes. This file says what goes in `POST.md` and what to check first.

## Before the first post: the accounts

Ask once and save the answers in the product kit (`brain/ACCOUNTS.md`):

1. **Which accounts post?** The product's account, a second brand account, the founder's own account. Note each handle and who it's for.
2. **Creator or Business account?** Business accounts can only use Instagram's royalty-free sound library, not trending songs. If a format needs a trending song, the account must be a Creator account (Settings → Account type and tools).
3. **Collabs.** A Collab post shows on two accounts at once. Post from the account that fits the voice (the founder's avatar posts from the founder's account) and invite the other as a collaborator.
4. **Who answers DMs?** A "Comment WORD" CTA only works if someone (or a DM tool) sends the link to every comment.
5. **Posting rhythm.** Ask how often they can really post. Never promise "a new reel every day" in a reel unless they said they will.

## What goes in `POST.md`

```
# [Reel title]
File: [name].mp4 (length, 1080x1920, loudness)
Post on: [account], Collab with [account]. Slot: [day, time, time zone]
Cover: frame [n] or cover.jpg (the hook readable in the grid crop)
Sound: [voice only, don't add a song] or [add this song in the audio picker: name, artist]
Caption:
  [line 1: the hook, under 125 characters so it survives "... more"]
  [2-3 short lines: what the product does, true today]
  [one CTA: Comment WORD and I'll send you the link]
  [3-5 hashtags]
First comment: [optional]
After posting: reply to every WORD comment with the link; check Insights at 48 hours.
Before an ad or paid post: [anything to clear first, e.g. the voice licence]
```

## Rules for the post

- **Named songs are added in Instagram's audio picker when posting,** never baked into the file. A song baked into the file can get the reel muted or blocked. Keep your own composed music and sound effects in the file.
- **Voice-only references stay voice-only.** If the reel copies a voice-only format, write "voice only, don't add a song".
- **One CTA.** Comment a keyword, follow, or the link in bio. Not two.
- **Two versions of the same reel** (for example a mascot version and an avatar version) go out a few days apart, from different accounts, so they don't compete.
- **Hashtags:** 3–5 that describe the topic. No hashtag walls.
- **Run the caption through `ig-human` (or `ig-caption`) if installed,** to remove AI-sounding words. See `SKILL-MAP.md`.
- **Voice licences.** ElevenLabs' free plan is for non-commercial use. Tell the founder to upgrade before a reel runs as an ad or a paid post.

## After posting

At 48 hours, record in the kit's `reels/REELS-LOG.md`: views, average watch time, skip rate (if shown), shares, saves, follows, and comments with the keyword. Compare with the account's median. A reel at 3× or more of the median is a winner: make another in the same format with a new situation. Use `ig-audit` (if installed) when there are 10 or more posted reels to read.

<!-- file: shared/MOTION-EFFECTS.md -->
# Motion effects for animated explainer reels (any product)

A toolbox of 18 effects that work in the HTML → frames pipeline. **Pick the ones that explain a line; never stack them all.** Each effect should mark a change in meaning (a new idea, an objection, a proof, a step). Use the brand's colours and type, and transform/opacity for movement.

| # | Effect | What it is | Good for |
|---|---|---|---|
| 1 | **Kinetic words** | Headline words pop in one by one on the voice (scale 0.5 → 1 with a slight overshoot) | Hooks and section titles |
| 2 | **Accent highlight** | One phrase in a contrasting italic serif with a marker bar that wipes in behind it | The word that carries the idea |
| 3 | **Stamp slam** | A big rotated stamp drops from 2.5× to 1× in 0.2 s, with confetti, a ring shockwave and a short camera shake | "free", "approved", "done" |
| 4 | **Halftone wipe** | A diagonal band of dots sweeps across on a cut | Section changes |
| 5 | **Glitch bars** | 3–4 frames of coloured horizontal bars that jitter sideways | Hard cuts, a "wait, what?" |
| 6 | **Snap zoom** | The whole frame zooms ~6% in a few frames and eases back | Accent words, a punchline |
| 7 | **Camera drift** | A slow push-in plus a gentle float of the whole stage | Always on, under everything |
| 8 | **Pose swap + walk** | The presenter changes pose on the beat with a small squash-pop, and slides between positions per section | Every few seconds with a presenter |
| 9 | **Flap cards** | Cards fold down from the top in 3D, one by one | Options, formats, features |
| 10 | **Sticker slap** | A tilted sticker or chip slaps on with an overshoot | Labels, handles, "new" |
| 11 | **Phone or window frame** | A real capture inside a device or window frame | Showing the real product |
| 12 | **Typing terminal** | A command types character by character with a blinking cursor, then results tick in | "One line does it", how it works |
| 13 | **Checklist ticks** | Rows slide in and a green tick pops on each | Answers to an objection |
| 14 | **Counter** | A number counts up to its value | Real numbers only |
| 15 | **Particles** | Soft dots drift upward in the background | Gives life to still moments |
| 16 | **REC corners + step chips** | Viewfinder corners, a "// 03 — first" label and progress dashes for the sections | Orientation in a 30–45 s reel |
| 17 | **Before/after split** | The frame splits with a moving divider | Changes, upgrades |
| 18 | **Orbit** | Small icons circle around the central object | "Works with everything", plenty |

Also useful: an **objection bubble crossed out** (a speech bubble with the doubt, a red strike line that draws across), a **comment box typing the keyword** for the CTA, and a **waveform** that moves only while the voice speaks.

## Sound events

Every visible event gets one short sound: cut → whoosh + a glitch tick; word or chip pop → pop; stamp → thump + impact; typing → soft clicks; tick → ding; number or money → coin. Under it, a 120 bpm bed ducked under the voice (`mix.sh`, MUSIC_DB −20). The sounds are synthesised in `tools/sfx_kit.py`.

## The pace check

- Something changes **at least every 1 s** in an animated explainer (2–3 s is fine for calmer formats). Run `check.sh video.mp4 1`.
- The **first 2 s are never still,** and the hook's text is fully readable on frame 1.
- **Safe zones** for 1080×1920: keep text inside x 60–1020, y 285–1635 (`RULES.md`), and keep the right-hand 140 px clear in the lower half, where the app's buttons sit.
- **Look at stills first:** render 6–12 stills at key moments and check them before a full render.

## One-prompt reel (a template the user can paste)

```
Make a 9:16, [35–45] s animated explainer reel about [product] for [audience], presented by [my avatar / character / no presenter].
HOOK: [the payoff in one line], on screen from frame 1.
STRUCTURE: hook → [2–3 objections, each crossed out and answered with proof] → how it works → CTA "Comment [WORD]" (+ [link] on the last frame).
LOOK: [the brand's background, accent colour, type]; captions above the presenter with the spoken word highlighted.
MOTION: choose from MOTION-EFFECTS.md; something changes every second; first 2 s never still; respect the safe zones.
SOUND: [voice]; a ducked 120 bpm bed; one SFX per on-screen event; −14 LUFS.
PIPELINE: ask me your questions first, show 6 stills before the full render, then render, mix, check and show me v1.
```

<!-- file: shared/PIPELINE.md -->
# The video pipeline (any product)

Every video is code: an HTML page draws any moment with `window.render(t)`, Playwright screenshots it frame by frame, Python composes the voice spine, music and SFX, and ffmpeg mixes and encodes. It's deterministic, reviewable and needs no editor. The portable tools are in `tools/` next to this file. In the commands below, `tools/` means that folder: use its full path, or copy it into the product's `video/` folder first. They're proven on real reels and investor films. The talking-avatar tools (`product-focus-avatar`): `tools/avatar_cut.py` cuts a pose sheet into transparent poses, `tools/pose_canvas.py` puts a pose on magenta for the image AI, `tools/talk_pose.py` turns a per-pose talking strip into the base pose plus in-place mouth patches and blink eyes (the lip-sync method, wrapping `talk_strip.py`), `tools/mouth_track.py` turns Rhubarb + loudness into a 30 fps mouth track, `tools/avatar_data.py` writes the page's `data.js`, and `tools/talking-avatar.js` is the drop-in avatar (`mouth_fit.py` is an older fallback); `MOTION-EFFECTS.md` lists the effects and the 1-second pace check for animated explainers.

**Alternative:** Remotion (React video). Use the installed `remotion-*` skills if the founder asks for Remotion or the product team already uses it. Don't mix both pipelines in one video, and check `remotion-license` before a commercial render.

**Make heavy assets once.** 3D clips, plates, voice takes, avatar talking poses and cut screen recordings live in the product's asset library and are reused by every video (`ASSET-LIBRARY.md`, `tools/asset_lib.py`). Check the library before making anything, and save what you make. A reel built from library clips is assembled by `tools/clip_reel.py` in under a minute.

## Setup (once per machine or product)

| Need | Install / check |
|---|---|
| ffmpeg | `ffmpeg -version` (with libx264 and the loudnorm, ebur128 and sidechaincompress filters) |
| Node + Playwright + Chrome | In the product repo or a `video/` folder: `npm i -D playwright react react-dom qrcode.react` (react and qrcode only for `data-qr`). Chrome is used via `channel: 'chrome'`, or set `CHROME_PATH`. **Run `render-film.mjs` from that folder:** it looks up Playwright from the folder you run it in, then next to the script, and stops with a clear message if neither has it |
| Python 3.10+ venv | `numpy scipy soundfile` (system `python3` often lacks numpy; `check.sh` finds a python that has it, or set `PY=<venv python>`). Use `mlx_whisper` (Apple silicon) or `faster-whisper` for transcripts and word timings. Run scripts with `python -I` |
| Optional | Rhubarb Lip Sync (character mouths), Demucs (voice clean-up), Kokoro-82M for the pack's free local voices (`local-voices/`) |
| TTS | ElevenLabs (connector `creative_*` tools; **costs credits**) or the pack's local voices (Kokoro-82M; free, local, see `SOUND.md`) |

**Every install is a download:** ask the founder first, and state the package, its source and its size.

## The page contract (`render-film.mjs`)

- `window.DURATION = <seconds>`
- `window.ready`: a Promise that resolves when fonts and images have loaded (`document.fonts.ready` + image decode)
- `window.render(t)`: a **pure function of t.** Set every element's style for time t; no CSS transitions, no timers, no randomness without a seed.
- Any `<div data-qr>` is filled with a real QR to `QR_URL`. Put it inside a white box with a quiet zone so it scans.
- Load the timeline (lines, word timings, phrases) from a generated `<name>-data.js`.

```bash
cd video   # the folder where Playwright is installed
PAGE=$PWD/ep1.html W=1080 H=1920 QR_URL=https://product.site/ node tools/render-film.mjs work/ep1/frames 30
```

Render long videos in 3 parallel parts by passing `[from] [to]`.

## The voice spine

1. **One TTS take per line.** First `asset_lib.py get … voice` with the voice, model, settings and exact text; reuse a match. Otherwise generate it, then `put` `<id>.mp3` and the word timings (ElevenLabs returns them; otherwise run Whisper with word timestamps) in the library.
2. **Build `speech.wav`.** Place lines with natural gaps (0.15–0.35 s), level each line. When one voice plays two characters, a light pitch and speed change can separate them (e.g. pitch 0.94 for the elder, 1.035 with 1.09 speed for the younger), but ask the founder first and play them both versions: a shifted voice can stop sounding like the voice they chose. Prefer two voices.
3. **Write `timeline.json`**: duration, and per line the start, end, words with times, and subtitle phrases. Export `<name>-data.js` for the page, and the `.srt`.
4. **Local or cloned TTS engines** (Kokoro, Chatterbox, an engine running on the computer): see `SOUND.md`, "Local and cloned engines". Their takes need trimming and Whisper word timings before step 2.
5. **For characters:** run Rhubarb (`-r phonetic` for non-English) per line, and draw the mouth shape over the approved character art at its mouth point every frame. Never redraw the characters.

## Music and SFX

Write a `<name>_music.py` that reads `timeline.json` and writes `music.wav` (stereo bed) and `sfx.wav`, placing each SFX at **word times** (`W(line, word)`), not at guessed seconds. Use `tools/synth_kit.py` for the bed and `tools/sfx_kit.py` for effects. See `SOUND.md`.

## Mix

```bash
OUT=out/ep1.mp4 DURATION=42.4 MUSIC_DB=-20 bash tools/mix.sh work/ep1/frames work/ep1/speech.wav work/ep1/music.wav work/ep1/sfx.wav
```

What the mix does:

- the voice is levelled to −16 LUFS;
- the music is sidechain-ducked under it;
- the SFX go in at −7 dB;
- the final file is −14 LUFS, true peak −1.5;
- H.264 CRF 18, AAC 256k, bt709, faststart.

Make a mobile copy with: `ffmpeg -i X.mp4 -vf scale=720:-2 -c:v libx264 -crf 26 -c:a aac -b:a 128k -movflags +faststart X-mobile.mp4`.

## Raw footage traps

- **iPhone HDR (bt2020):** `scale=in_color_matrix=bt2020:out_color_matrix=bt709,eq=saturation=1.08:contrast=1.04:gamma=0.97`.
- **Newer iPhones may record a near-silent spatial track 0:** probe every audio stream and use the stereo one (`-map 0:a:1`).
- **Vertical clips stored rotated:** read the rotation side data before cropping.

## Checks (before anything is delivered)

```bash
bash tools/check.sh out/ep1.mp4 3      # or PY=<venv python> bash tools/check.sh …
```

It finds a python with numpy by itself (`$PY` first). If it finds none, it prints **SKIPPED … This check has NOT passed**: install numpy or set `PY`, and never deliver with that line. It reports loudness, the attention check (`distractatron.py`) and a frame sheet, and greps the `.srt` for banned words. It ends with **PASSED** or **FAILED** and the checks that failed, and exits 1 on a failed or skipped check, so a script can stop on it. Then:

- **look at the frame sheet** (crops, overlaps, logo, label words, tap landing);
- **transcribe the final mix** and compare it with the script, including the product name's pronunciation;
- **grep the page source** for banned words;
- **list every product frame's source.**

## Gotchas

- Set `page.setDefaultTimeout(5000)` in capture scripts, or one missing button hangs the run.
- z-index every overlay above the character cutouts.
- Never leave the stage empty while a line plays.
- Write Whisper output to a file and read the file.

<!-- file: shared/PRODUCT-TYPES.md -->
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

<!-- file: shared/REEL-FORMATS.md -->
# Reel formats that keep going viral (any product)

These ten formats come from a frame-by-frame study of 50 viral reels about one app category (from 335K to 97M views each, studied in December 2026). The creators and products are left out on purpose: you copy a **format**, never a creator.

Use this file to:

- name the format of any reel someone sends you (`product-focus-replicate`);
- pick a format for a new reel (`product-focus-strategy`, `product-focus-reel`);
- plan a mix of formats for a month (`product-focus-research`).

## The ten formats

| # | Format | How it goes | Length | What you need | Watch out |
|---|---|---|---|---|---|
| 1 | **Launch to camera** | One take of the founder (or the mascot, or your avatar) at a desk: "Today I launched…". The real app pops over the top half as cards. Ends on "Comment [WORD] and I'll send you the link" | 35–60 s | A presenter, 4–6 real screens | Promise a series ("see you tomorrow") only if you really will post every day |
| 2 | **Fake-annoyed UGC + the real loop** | A deadpan face and a caption like "who made this 😭", then a phone screen recording of the product's full loop: blocked → do the task → unlocked | 7–14 s | One real phone recording of the full loop | The recording must be real and uncut where it matters |
| 3 | **Two people, two outcomes** | Split screen, the same person twice: "Two guys have a different [problem]." One ignores the problem, one uses the product | 20–35 s | One actor (or two poses of a mascot or avatar), real screens | Don't make fun of a named competitor's app |
| 4 | **Short text loop** | 2–10 s. One stat reframed ("3.5 hours a day" → "60 days a year"), or a meme template re-captioned. Built to be rewatched | 2–10 s | Text, one shot, a trending sound | No product shot needed; use it for reach, not downloads |
| 5 | **Cinematic essay** | Dark, slow, an object or metaphor ("this isn't a phone, it's…"), a deep voice, an end line that lands | 20–60 s | Strong voice, a metaphor, grade | No swearing, no unsourced health or brain claims |
| 6 | **Animated explainer** | 2D or 3D characters act out the problem; the real app appears inside the story. Includes the "split world" version (5 minutes used well vs the same 5 minutes lost) | 10–90 s | A cast (mascot, avatar) and real screens | The app screens inside the story stay real captures |
| 7 | **Day-N experiment or challenge** | "Day 35 of…", or a challenge the viewer plays ("Can you stop the timer at exactly 5:00? Comment your time") | 8–50 s | A series name and a number, or a playable moment | Only start a numbered series you can keep up |
| 8 | **Quick tip** | "How to stop [problem]" + one to three tips on screen, often "read caption" so the value lives in the caption | 6–40 s | Text slides or one talking shot | Each tip must be true and doable tonight |
| 9 | **Brand film** | A short story with an emotional turn and a twist (the "other gift"), logo at the end | 45–90 s | Footage you own, a story | Expensive; test cheaper formats first |
| 10 | **Product twist** | Setup ("I'm addicted to my phone…") → product → a joke twist at the end | 10–15 s | One actor, the product | The twist has to be quick and clean |

## What the 50 hits had in common

- **The idea is in the first sentence.** "We made an app where…", "Two guys have a different screen time", "Today I officially launched…". No logo intro, no slow build.
- **A hook works on mute.** Most hooks were readable text plus a face or a phone in the first second.
- **Cuts follow the format, not a rule.** Talking heads had 0–3 cuts in 45 s, with app cards doing the moving. Brand films cut on every word (about 10 cuts per 10 s). Loops had 0–1 cuts.
- **The shortest reels got the most views.** Four of the top ten were under 13 s and built to loop.
- **The real product is the proof.** The hits that drove downloads showed a real phone screen doing the real thing, not a feature tour. Most showed the app for under 10 s.
- **Comment-a-keyword CTAs** ("Comment WORD and I'll send it") were the most common ending for product reels. They only work if someone really sends the link.
- **Templates repeat.** The same script was viral for two different apps; one brand reposted its own fake-annoyed UGC template three times, and all three hit. A format that works can be used again with a new situation.
- **Voice-only reels stay voice-only.** When the reference has no music under the voice, don't add a trending song when you post.
- **Check for paid boosts.** A reel with millions of views and a like rate far below its account's usual (for example 0.3% against 6%) was probably an ad. Don't treat it as organic proof.

## How to name a reel's format

Watch the first 3 seconds and the ending, then pick the row that fits best. If two rows fit, name both ("Launch to camera with an animated explainer middle"). Write the format into the breakdown and the beat table.

<!-- file: shared/RULES.md -->
# Video rules for any product (every format, every time)

How every video gets made (ask → build → self-review → founder rounds → style lock) is in `WORKFLOW.md`; characters are in `CAST.md`. These rules are product-agnostic and were learned making a real startup's reels, product films and investor videos. The product's own **brand brain** (`BRAND-BRAIN-TEMPLATE.md`, filled in) supplies the specifics. **If the brain is missing or blank on something a video needs, ask the founder; never guess.**

## 0 · The real-product rule (the strictest one)

**Every product screen in every video is the real product.** This includes cartoons, skits and reels.

- **Allowed:**
  - Captures from the running app (live, its sample workspace, or local dev).
  - The app's own components rendered from its source.
  - Earlier captures checked against the live app.
- **Never:**
  - Invented or "faux" screens presented as the product.
  - Mockup generators or AI-drawn UI.
  - Features that aren't live, shown working.
  - Fake numbers, customers, reviews or testimonials.
- **Framing around a real capture is fine:** a device frame, browser chrome, a cursor, a zoom, a highlight or a callout. Changing what the screen says is not.
- **A screen the story needs that doesn't exist** means you stop and ask.
- **Before every script,** re-check what is live: the brain's "LIVE today" list, recent commits, the live site.

## 1 · Brand

- **Only the brain's colours, fonts and current logo.** Never invent brand colours, and never show a retired logo.
- **Pronounce the product name as the brain says.** Spell it phonetically in TTS text if needed, and check every take.
- **One tagline,** the brain's.
- **A skill's or tool's house style never replaces the brand.**

## 2 · Honesty

1. **Every number has a source;** no source, no number.
2. **Never label a founder or team member as a customer.**
3. **A skit is a skit;** characters are clearly characters.
4. **Drawn or AI faces never stand in for real customers;** use real photos or clearly fictional characters.
5. **Never use footage** that describes the product breaking a platform policy (e.g. review gating).
6. **Name or tag people only with their consent.**
7. **Investor application videos** that ask for "founders talking" (e.g. YC) are never produced or edited.

## 3 · On screen

1. **No "demo", "sample", "practice preview", "example" or "illustration" wording** anywhere: UI badges, overlays, subtitles, voice or CTA. Crop badges out; never paint over UI.
2. **Investor videos never say "pitch", "pitch deck" or "pre-seed pitch".**
3. **Avatars.**
   - The brand's characters or mascots may host reels, product videos and investor videos, clearly as characters. In product moments they shrink to corner avatars; in investor videos the founders stay the presenters.
   - **Customer avatars are real, licensed photos.** Never initials circles ("PR", "SM"); never AI or drawn faces as customers.
4. **Nothing overlaps or crops badly.** The tap lands exactly on the button it presses.
5. **One focal component per shot,** shown whole with margins.
6. **Every chapter gets a spoken intro,** ideally a question.
7. **Real platform icons** when talking about platforms.
8. **The CTA is a clickable-looking button** in the brand's CTA colour, clicked by a cursor.
9. **Text, faces and buttons stay inside the platform safe zone.** For 9:16: x 60–1020, y 285–1635. Text hook in the top third, eyes near the middle, captions lower-middle, nothing under the right-hand buttons.

## 4 · Attention (the dopamine loop)

1. **Frame 0 is complete:** motion, the hook line on screen, and the voice saying the same idea at 0.0 s. Picture, title and voice must each carry the idea alone (the mute test and the eyes-closed test). No logo intro on social.
1a. **The lean inside 3 s:** proof, a pain, a benefit or a surprise. For anything over 25 s, a lock-in promise of what's coming by ~8 s.
2. **Something new every 2–3 s** (a cut, an element landing, a pill changing, a camera move). Check with `tools/distractatron.py`. **Every cut adds information;** no logo stings or unrelated B-roll.
3. **Open loops:** pose a question on screen and answer it a few seconds later; open the next straight away.
4. **A visible progress device:** numbered chapter tags, a counter, a timer.
5. **Re-hook every 5–8 s.**
6. **Answer every question you opened** before the CTA.
7. **One CTA,** aligned with what the video just gave, and someone ready to deliver it.
8. **One or two techniques per video,** chosen on purpose from `SHORT-FORM-CRAFT.md`, with a note of how each changes the edit. Never stack every trick.

The full craft (hook shapes, story structures, retention diagnosis, series design) is in `SHORT-FORM-CRAFT.md`.

## 5 · Sound

- **Music and SFX composed in code** (`tools/synth_kit.py`, `tools/sfx_kit.py`) unless the founder supplies licensed tracks. Never rip music from a reference.
- **The voice leads.** Music is ducked under it (−20 dB for talky reels).
- **SFX have meanings** (see `SOUND.md`). Use them consistently; no constant whoosh.
- **Levels:** each voice line at −16 LUFS; the final file at **−14 LUFS**, true peak ≤ −1.5 dBTP.

## 6 · Working rules

- **Never post.** Deliver the files privately; the founders post. The one exception is a slideshow: `product-focus-slideshow` may post it through the user's own Appeeky or Postiz account, after a clear yes to that exact slideshow, account and time.
- **Don't commit** unless asked.
- **Ask before any download** (file, source, size), and **before spending TTS credits** beyond re-takes.
- **Keep private data private;** never send personal details to outside services.
- **Reference videos from other creators** are studied for principles only. Downloads stay private and are deleted after analysis; never reuse their footage, audio, scripts or look, and never put their frames in a deliverable or a public repo.
- **Remaking a reel copies its structure only:** the format, beats, pace and kind of CTA. Never its footage, art, characters, exact lines, original audio or look (`product-focus-replicate`).
- **Songs:** never bake a named song into the file. The founder adds it in the platform's audio picker when posting (`INSTAGRAM-POSTING.md`).
- **No promises the founder can't keep** in a reel or caption ("new reel every day", "Day 1 of 30") unless they said they will.
- **When a case isn't simple** (only an idea, a login wall, no voice key, a failed render…), follow `EDGE-CASES.md`; for how to get the real product by kind of product, `PRODUCT-TYPES.md`.
- **No AI-sounding words** in scripts, captions or on screen (seamless, delve, game-changing, unlock, elevate, leverage…; see `SHORT-FORM-CRAFT.md` §7).
- **Verify before claiming:** frame sheet, attention check, loudness, a transcript of the final mix, a banned-word grep, a real-product audit.
- **Log every decision and every delivered video** in the product's brain.

<!-- file: shared/SHORT-FORM-CRAFT.md -->
# Short-form craft: hooks, story, retention, series (any product)

Distilled on 11 Dec 2026 from a frame-by-frame and line-by-line study of 26 top-performing Instagram reels about making reels (transcripts, scene cuts, loudness, speech share and sound accents measured). Only the principles are written here, in our own words. It covers **teaching reels, talking-head reels, faceless explainers, story reels, branded stories and product reels**. Character skits follow the same rules.

These are craft rules, not brand rules. `RULES.md` and the product's brand brain always win (the real product only, no demo wording, no invented numbers). **Borrow principles, never another creator's footage, audio, script, layout or look.**

## 1 · The hook (0–3 s)

### 1.1 Align three channels on one idea

At frame 0 the **picture, the on-screen title and the first spoken words all say the same thing**. Delaying context is the most common cause of an early drop. Check by muting the video (does the picture + title alone say it?) and by closing your eyes (does the voice alone say it?).

### 1.2 The three-part hook

1. **Context:** what this is about, said plainly in the first sentence.
2. **The lean:** a reason to care right now. Pick one: proof (a real number, a real result), a pain the viewer has, a benefit they want, or something surprising.
3. **The snapback:** a turn against what they expect ("…but that's not the problem"). Optional, and it must be true.

### 1.3 Hook shapes that keep working (fill the slot, keep it true)

| Shape | Pattern |
|---|---|
| Expertise | "[N years] of [topic] in [N] seconds" |
| Warning | "Never [do X] until you've [done Y]" / "Don't [X] until you've done this one thing" |
| List | "[N] [things] that [result]" (and deliver every one) |
| Ranking | "Rating [X] from worst to best" |
| Desire | "This is exactly what you want to see when [moment]" |
| Promise | "By the end of this you'll [result]" |
| Self-demonstrating | "This is why [audience] [problem]" said over the problem happening |
| Countdown | "[N] [things] in the next [N] seconds" with a visible timer |
| Series | "[Series name], part [N]" (only once the series exists) |

**One power word** turns a flat title into a curiosity gap ("habits that hurt your sleep" → "**hidden** habits…"). Use at most one, and only if it is true: hidden, overlooked, costly, unexpected, actually, finally, mistake, myth, shortcut.

### 1.3b Hook rules that keep paying

- **Payoff in frame one:** the result the video promises is visible before anything else.
- **First person, present tense:** "I make a video with one line", not "Learn how to…".
- **Text on screen from frame 1,** fully readable without sound.
- **Fix the hook, not the body:** if more than 60% skip in the first 2 s, change only the first 2 s and test again.
- **Never repost the same body** unchanged; change the hook, the first frame or the angle.

### 1.4 Visual hooks (motion at frame 0)

The first frame must already be moving. Options seen working: walking toward the camera, sliding into frame, a fast zoom out or pull back, turning a laptop or phone to camera, a top-down or side angle, tearing or flipping paper away from the lens, an object held as a microphone, a physical timer, a split screen, doing an unrelated action while talking, talking from a moving car or a plane seat. **Pick one; it must fit the idea.**

### 1.5 Proof inside the hook

The strongest hooks show the receipt in the first 3 seconds: the real screen, the real result, the real customer moment. For a product, that's the real product doing the thing. Never a number without a source.

## 2 · The body: structures that hold attention

Attention is borrowed again every few seconds. Every sentence must cause the next ("but", "so", "which means"); "and then" sentences are where people leave.

| Structure | Beats | Best for |
|---|---|---|
| **Story arc** | Hook → Context → Tension → Pivot → Payoff | Founder stories, customer stories, product origin |
| **Script format** | Hook → **lock-in zone** (2–3 sentences that promise what's coming and why it's worth staying) → Body 1 → Re-hook → Body 2 → Re-hook → (Body 3) → (Closing) → CTA aligned with what you give | Teaching, explainers, product how-tos |
| **Lead + loops** | Hook → Lead (carries them to ~10 s) → Body → **Open loop** ("but that's not the biggest one…") → Body → Open loop → Body → CTA | Lists, tips, comparisons |
| **Dopamine loop** | Stakes (a character to root for, something at risk, urgency) → the Big Question → the Head Fake (they expect A, you go to B) → Re-hook → repeat, loops cascading | Longer stories (60–120 s) |
| **Numbered list** | Promise N → deliver 1…N with a visible counter → recap | Utility and save-bait posts |
| **Branded story** | A person and their life → their burden (one vivid metaphor, one sourced stat) → the product enters late, as the relief → the "after" (what they now have time or freedom for) | Product films that shouldn't feel like ads |
| **Sell the after** | The viewer's better version of themselves → what stands in the way → the product as the bridge | Any product video. People buy the after, not the features |

**Payoff rules:** answer every question you opened, before the CTA. A self-demonstrating payoff ("that's what I just did to you") works once per series, not every episode.

## 3 · Reading the retention graph

| Where the curve drops | What's broken | Fix |
|---|---|---|
| Steep in the first 3 s | The hook | Re-align picture, title and voice; add the lean; move proof earlier |
| Slow decline through the middle | The build-up | Add a re-hook or open loop every 5–8 s; cut "and then" sentences; make each cut add information |
| A cliff near the end | The payoff | Pay off what the hook promised; shorten the gap between the last loop and its answer |

**Hook asks a question, build-up strengthens it, payoff answers it.** Test hooks with the body identical (see §8).

## 4 · Frame and edit

- **Safe zone (9:16):** the text hook sits in the top third (below the platform top bar), the eyes around the middle, captions in the lower-middle. Keep everything off the right-hand button column, the very top and the bottom caption area. Use `RULES.md`'s pixel box.
- **Something new every 2–3 s.** A cut is one way; others are an overlay landing, a diagram growing, a chapter label, a counter, a camera move, a prop entering, a location change. Some of the biggest reels in the study had **zero hard cuts**.
- **Each cut adds information.** No logo stings, no unrelated B-roll.
- **Captions:** one to three words at a time, centred low, the key word highlighted in one accent colour. Large, high-contrast, no shadow soup.
- **Chapter labels** ("#1 Repetition", "01 · …") double as a progress device. A full progress bar is a choice per series, not a default; some briefs ban it.
- **Proof inserts:** a real screen, a real result, a real photo, cut in for 1–2 s while the voice continues.
- **Handmade beats AI-looking.** Paper, notebooks, props, real places and real hands read as lived-in; generic stock and AI imagery read as fake.
- **Light the face.** The same reel with warm key light and a separated background looks far more watchable than flat light (a 4-second side-by-side made this point on its own).
- **Visual variety, consistent style:** new places and angles each episode, the same captions, colours and closing card.

## 5 · Sound

Measured across the 26 (see `SOUND.md` for targets):

- **The first word at 0.0 s** in every talking reel. No music intro.
- **Delivery is fast and conversational:** 200–260 words a minute for teaching, ~130–150 for calm explainers. Write for the ear; read it aloud.
- **Music sits under the voice** (typically 15–25 dB below for teaching, ~10–13 dB for emotional stories). **No music** works when the words carry it.
- **Accents match the format:** one per item for lists and quick tips; a handful per video for stories and authority pieces.
- **Pick music by job, not by trend:** informational → light, steady, unobtrusive; motivational → building; storytelling → warm, piano or soft strings; emotional → sparse; challenge or fast tips → upbeat. Compose it or license it; never rip it.
- **Let silence work** before a reveal and after a payoff.

## 6 · Series (why people follow)

A one-off reel gets a view; a series gets a follow. A series needs:

1. **Repetition and branding:** a name and a number ("Day 4 of 30", "Part 6").
2. **The appointment effect:** say when the next one is coming.
3. **Browsability:** covers that look alike, so the profile grid reads as a set.
4. **Visual variety:** new places, angles and props each time.
5. **A distinct editing style:** captions, colours, sounds and end card that are yours.
6. **Lived experience:** real stories, real people, the founders' own words. It must not sound like AI.

Change the situation and the hook each episode, not just the caption.

## 7 · Writing voice

- **Ban AI-sounding words** in scripts, captions and on-screen text: seamless, delve, game-changing, unlock, elevate, leverage, revolutionise, robust, "in today's fast-paced world", em-dash chains, "not just X, it's Y" templates.
- Write like a person explaining to a friend over coffee: short sentences, contractions, concrete nouns.
- **Facts tell, stories sell:** show how one person's day changed.
- Specific beats general ("Tuesday's cold brew" beats "great products").

## 8 · CTAs and testing

- **One CTA.** The keyword comment ("Comment [WORD]") drives comments but only if someone really replies with the promised thing. Other single CTAs: follow for the next part, save, send to a friend, a link.
- **Align the CTA with the body:** the thing you offer must be the next step of what they just watched.
- **Test plan:** keep the body identical and swap only the first ~3–5 s. Judge on 3-second hold and completion first, then qualified replies (the right people commenting the keyword, asking for the setup), then clicks. Views alone don't count.

## 9 · Quality gate (run before delivering any short)

1. Muted: do picture + title say the idea at frame 0? Eyes closed: does the voice?
2. Is the lean (proof, pain, benefit or surprise) inside the first 3 s?
3. Is there a lock-in promise in the first ~8 s for anything over 25 s?
4. Does something change every 2–3 s (`tools/distractatron.py`)? Does every cut add information?
5. Is every opened loop answered before the CTA?
6. Is everything inside the safe zone? Are captions readable on a phone?
7. One CTA, aligned with the body, and someone is ready to deliver it?
8. Banned words (brand and AI) grepped? Every number sourced? Every product screen real?
9. −14 LUFS, voice clear over music, first word at 0 s?
10. Which **one or two** techniques from this guide did this video use, and how did each change the edit? Don't stack every trick in one video.

<!-- file: shared/SKILL-MAP.md -->
# Which skill to use, for which job (any product)

The list below is the set this pack was built with. **On every machine or project, run `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` first and drop every row whose skill isn't there.**

Use only the skills below. **If a skill isn't in this table, it isn't installed:** don't pretend to use it, and don't invent its rules. Check with `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` when in doubt.

The pipeline in `PIPELINE.md` (HTML page → Playwright frames → ffmpeg) is the default. Skills help you **design and check** what goes on the page. They never replace the product's brand (from the brand brain) or the real-product rule.

## The map

| Need | Skill (location) | How to use it here | Don't |
|---|---|---|---|
| Series, hooks, scripts, cut lists, captions, hook tests, retention diagnosis, the quality gate | `product-focus-strategy` (this pack) | Run it before any format skill; it writes the script sheet the format skill builds from | Skip the founder's OK on the script sheet |
| Strategy, hooks, scripts, captions, posting plan, quality gate for any short video | `short-form-video-engine` | Its `templates/brand-brain.md` and `video-brief.md`, and its references: hooks, scripts, formats, sound, platforms, quality-gate. Run its quality gate on every reel | Let its generic advice override the founder's rules |
| Your own cartoon avatar from a photo, lip-synced presenter, animated explainer reel | `product-focus-avatar` (this pack) + `MOTION-EFFECTS.md` | Consent first; pose sheet → `avatar_cut.py` → a talking strip per pose → `talk_pose.py` → Rhubarb + `mouth_track.py` → `talking-avatar.js` | Make an avatar of someone who hasn't agreed |
| UGC: cartoon avatar, AI creator via a connected API, or you on camera | `product-focus-ugc` (this pack) | Ask the route, write 40 hooks, budget before any paid call | Fake testimonials; printing an API key |
| TikTok slideshow, Instagram carousel, photo post | `product-focus-slideshow` (this pack) | Runs the open-source open-slideshow tool at a pinned version; real screens fitted with `slide_card.sh`; look at `sheet-safe.jpg` every time | Post without a clear yes to that exact slideshow |
| Motion for one element (entrances, pops, a button press, a card landing) | `animate` | Decide purpose, property, curve, duration. Use the brand brain's motion tokens (a good default: 140/220/420 ms, `cubic-bezier(.2,.7,.2,1)`), transform/opacity only | Animate layout properties |
| Several elements moving together (lists landing one by one, a phone and its caption, the CTA group) | `choreograph` | Stagger, overlap and what stays still | Move everything at once |
| "Framer Motion / Motion" style springs and gestures ("free motion") | `animate` + `choreograph` + `gestures` | These cover the Motion (Framer Motion) library's way of thinking: springs, interruptible motion, drag. **There is no separate "free motion" or "framer motion" skill installed** | Claim a skill by that name |
| Premium polish, Emil Kowalski's craft ("Emil" skills) | `emil-design-eng` (philosophy) and `review-animations` (strict review against Emil's bar) | Review every animated page before rendering | Skip the review on a CTA or a tap |
| Apple-like fluid, physical motion, springs and materials | `apple-design` | Phone and sheet motion, momentum, depth | |
| Find where motion would help a still stretch | `find-animation-opportunities` (read-only) | Run it on the page when `distractatron.py` flags a still gap | |
| Critique existing motion; plans to fix it | `review-animations`, `improve-animations` | After the first render | |
| Jank or dropped frames in the page | `animation-performance` | Composite-only properties | |
| Name an effect | `animation-vocabulary` | | |
| Framing around **real** product captures (phone frame, browser window, cursor walkthrough, bento of real screens) | `stageshow` (`.claude/skills/stageshow`, see its `references/looks.md`) | Use its frames, masks, crops and cursor choreography **around real captures**, mapped to the brand's tokens | **Never use its faux UI as the product.** Every screen inside the frame must be a real capture or the app's own component (real-product rule) |
| Technical anatomy or spec sheet film | `dimensional-drawing` → `dimensional-drawing-motion` | Only for a physical or component anatomy piece | |
| Visual quality of a page or frame | `impeccable` (`critique`, `polish`, `audit`), `ui-review` | Critique the frame sheet like a designer | Let it restyle the brand |
| A different art direction for a marketing piece | `design-taste-frontend`, `oil-ui` | Explore, then map back to the brand's tokens | Import its system wholesale |
| Remotion (React video), when a video is built in Remotion instead of the HTML pipeline | `remotion-best-practices` (router), `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-multimedia`, `remotion-elements`, `remotion-render`, `remotion-studio`, `remotion-docs`, `remotion-interactivity`, `remotion-upgrade`, `remotion-license` | Only when the founder asks for Remotion or a new project starts in it. **Check `remotion-license` before any commercial render** | Mix Remotion and the HTML pipeline in one video |
| Browser automation for captures | `playwright-cli` (`~/.claude/skills/`) and the repo's own capture scripts | Capturing the real app | Sign in with real customer accounts (use a sample workspace or local dev) |
| Data visuals (market size, numbers on screen) | `dataviz` (a built-in skill) | Investor charts, with every number sourced | Invent figures |
| Brand identity | `brand-identity` | Only for deliberate brand work, never as a side effect of a video | |

## Reels from links, research and kits

| Need | Skill | How to use it here | Don't |
|---|---|---|---|
| Remake one reel from a link for your product | `product-focus-replicate` (this pack) | Fetch, transcribe, frame-by-frame breakdown, beat table, build with real screens | Reuse the creator's footage, words, audio or look |
| Study many reels and plan what to make | `product-focus-research` (this pack) | Outlier rule, breakdowns, a playbook in order | Publish anything from the study |
| A private kit per product, with its own command | `product-focus-kit` (this pack) | START-HERE, starter prompt, brain, cast, reels log, asset map | Put a kit in a public repo |
| Find viral reels in a niche, hook formulas, a swipe file | `ig-viral` | Ranking by how far a reel beat its account | Copy a creator's content |
| Hook options and a hook score | `ig-reel` | Score your hooks; aim for 60+ | Ship a hook only because it scored well; it must be true |
| Captions and hashtags; removing AI-sounding words | `ig-caption`, `ig-human` | Run every caption and script through them before delivery | |
| Read your own Instagram numbers | `ig-audit` | After 10 or more posted reels | |
| Weekly plan, stories, carousels, comments, DMs | `ig-plan`, `ig-story`, `ig-carousel`, `ig-comment`, `ig-reply`, `ig-dm` | Around the reels, when the founder asks | Post or send anything yourself |
| Outlier research from a signed-in browser, script cards | `viral-outliers` | The 5× rule, frame-by-frame, transcripts | Like, follow or comment |
| Transcript, on-screen text and beat sheet from a saved reel | `instagram-reel-to-script` | Its `video-eyes.py` for local frames and cuts | Its publishing step; never post |
| Build, drive and record an iOS app in the Simulator | `ios-simulator-skill` | Route A in `PRODUCT-TYPES.md` | Expect device-only features to run there |
| Which video approach to use, social posts, launch plans, store listings | `video`, `social`, `launch`, `aso`, `copywriting` | Ideas and copy around the videos | Let them replace the real-product rule |

## Where to get the skills that aren't in this pack

These are other people's skills. Install them from their own repos; this pack links to them and never copies them.

| Skills | Repo | Licence |
|---|---|---|
| `ig-viral`, `ig-reel`, `ig-caption`, `ig-human`, `ig-audit`, `ig-plan` and the other `ig-*` | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | MIT |
| `viral-outliers` | [w-avw/instagram-viral-reels-research-claude-skill](https://github.com/w-avw/instagram-viral-reels-research-claude-skill) | MIT |
| `instagram-reel-to-script` | [social-media-skills/instagram-reel-to-script](https://github.com/social-media-skills/instagram-reel-to-script) | MIT |
| open-slideshow (the tool behind `product-focus-slideshow`) | [appeeky/open-slideshow](https://github.com/appeeky/open-slideshow) | MIT |
| `ios-simulator-skill` | [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | MIT |
| `video`, `social`, `launch`, `aso`, `copywriting` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT |
| `remotion-*` | [remotion-dev/skills](https://github.com/remotion-dev/skills) | See the repo; check `remotion-license` before a commercial render |

## Skills the founder named that are NOT installed

| Name the founder used | What it actually is | Status | What to do instead |
|---|---|---|---|
| "UI mockup video" | `ui-mockup-video` from the MIT-licensed repo `github.com/jerelvelarde/demo-skills` | **Not installed** (the 11 Dec audit reviewed it and didn't install it) | `stageshow` for the framing + `animate`/`choreograph` for the action → state change → result sequence, with **real captures inside**. Install it only if the founder asks; that's a download, so ask first |
| "SaaS product video demo" / launch video | `launch-video` from the same `demo-skills` repo | **Not installed** | `product-focus-product-video` (this pack) + `short-form-video-engine` + the Remotion skills |
| "free motion" | Most likely "Framer Motion" (the Motion library) | No skill by that name | `animate`, `choreograph`, `gestures` |
| "Emily Covers Slicky" | Emil Kowalski's skills | Installed as `emil-design-eng`, `review-animations` (and `animate`/`choreograph`/`gestures` follow the same school) | Use them |

## Retired

- **Cardboard** (the `.cardboard` editor, `cb` CLI): retired by the founder on 11 Dec 2026. Never use it for these videos, even where it is still installed.

## Not for video

Native iOS/Swift skills, product-code skills, `awwwards-*` (web references only; never copy a site), `token-mapping`, `migrate-design-system`, `build-design-system`.

<!-- file: shared/SOUND.md -->
# Sound (any product)

## Per-format targets

| | Character reel (Instagram, Shorts) | Founder video (LinkedIn, X) | Investor video | Product video |
|---|---|---|---|---|
| Music | A warm groove matched to the setting (e.g. a 92 BPM café Rhodes groove with short bass, rim and soft hats). Low-passed in tense moments; opens fully on the product | Quiet or none when founders talk. Minimal electronic for a lesson, airy for a story | Composed score: sub kick, clap on 2 and 4, soft hats, a pad. Drops out on the twist; the beat drops on the reveal | Minimal groove; silence before the CTA |
| `MUSIC_DB` | −20 | −20 | −12 / −13 | about −16 |
| SFX a minute | 30–60 (every listed item and every loop) | 1–8 | Few: card pops, chapter tick, the end sting | About 8 in 50 s |
| First sound | The first word at 0.0 s, with a low-passed `bass_drop` + soft `ding` | The hook line at 0 s | A short logo sting, then the founders | The hook at 0 s |

**The research behind it** (26 top reels studied, 25 measured):

- The first word lands at 0.0 s in every talking reel.
- Talking reels run at 200–260 words a minute for teaching and ~130–160 for calm explainers and stories. Write for that pace; never pad with pauses.
- Music sits 15–25 dB under the voice for teaching, ~10–13 dB for emotional stories; **no music** works when the words carry it (one of the biggest reels in the set, about 450K likes, had none).
- Accents follow the format: one per item for lists and quick tips (up to ~70 a minute), a handful per video for stories and authority pieces.
- A change every 2–3 s doesn't have to be a cut; 9 of 26 had no hard cuts.
- Platforms play at about −14 LUFS.

**Music by job:** informational → light and steady; challenge or quick tips → upbeat; motivational → building; storytelling → warm (piano, soft strings); emotional or deep → sparse; day-in-the-life → easy groove. Compose it (`tools/synth_kit.py`) or license it.

## The SFX vocabulary (`tools/sfx_kit.py`): one meaning each

| Sound | Means |
|---|---|
| `pop(f)` (rising `f` per item) | An item in a list lands; a loop question opens (`pop(620)`) |
| `ding(n)` | A loop is answered (`88`); something arrives (`91`); the CTA (`96`) |
| `chime_up()` | Five stars, "all of them", the outro sting |
| `click()` | A real, visible tap or click |
| `thump()` / `impact()` | A prop or phone landing; the CTA slamming in |
| `whoosh()` / `swish()` | A real camera move only, at most one every few seconds |
| `riser(d≤1.4)` | The run-up to a scan or reveal |
| `bass_drop()` | Under frame 0 only (low-passed) |

## Choosing a voice (record the choice in the brand brain)

**Start with the starter roster:** `voices.json` lists six voices with a short sample of each in the repo's `voices/` folder: four in Indian English (one female, three male) and two American women. Play them to the founder (or link the samples), let them pick, and copy `voices.json` into `video-brain/` with their choice as `default`. If a listed voice isn't in their account, add it from the ElevenLabs Voice Library or pick the closest one. Then follow the steps below for anything the roster doesn't cover (another language, a character voice).

1. **Shortlist 4–6 voices** with `creative_list_voices`:
   - filter by language (and accent) and use case (advertisement, informative, social_media);
   - include at least one local-accent voice and one for international viewers.
2. **Audition first.** Ask the founder before spending credits. Generate the same two lines with each candidate: one with the product name, one in the second language if there is one.
3. **The founder picks.** Record the voice_id, model and settings (pitch, speed) in the brain. Never pick silently, and never reuse another product's character voice.
4. **One take per line.** Re-take only for a pronunciation error.

Free option: the pack's **local voices**: twenty original Kokoro-82M blends that run on the user's computer, with no account and no credits, and are fine for commercial use (Apache 2.0). They are listed in `voices.json` under `local`, with a role, pitch and sample for each (`voices/all-local-voices.mp3` plays them all). Pick by role: `granite` deep hook, `harbor` warm narrator, `flint` punchy hook, `sprint` young and energetic, `porter` conversational, `sable` smooth and calm, `marigold` bright female, `juniper` mature female, `zinnia` energetic female, `tarang` Indian English narrator, `tarang-hi` Hindi and Hinglish, `saanjh` Indian English female, `rang` Indian English creator, `toofan` punchy Indian English and Hindi, `megh` warm baritone, `dhuan` husky documentary, `nadi` calm narrator, `sutra` clear teacher, `shikhar` confident tech voice, `kesar` energetic Indian English female. Tell the user which voices are open source (free) and which are ElevenLabs (credits, paid plan for business) when you offer a choice; `voices/listen.html` in the repo plays them all.

- **Make a line:** `python local-voices/say.py "<line>" <voice> <out.mp3>` from the repo checkout (`--list` shows them; `--speed 0.9` slows one down).
- **If `local-voices/` isn't on the computer** (the installer copies only the skills), ask before downloading, then fetch only that folder: `git clone --depth 1 --filter=blob:none --sparse https://github.com/sunainuxdesigner-web/product-focus-videos ~/product-focus-voices && git -C ~/product-focus-voices sparse-checkout set local-voices voices`. Setup (a Python 3.10–3.12 venv, about 1 GB, plus a 330 MB model on first use) is in `local-voices/README.md`; state the size and ask first.
- A new voice is a new recipe in `local-voices/voices/`: a weighted mix of Kokoro voicepacks, a speed and a language (all settings: `local-voices/README.md`).
- **The user's own voice:** `local-voices/clone/say_clone.py` speaks any line from one 10–30 s recording of them, with no training. Ask whose voice it is first, and pass it as `--voice-owner`. Refuse voices taken from ElevenLabs or another voice service, creators and celebrities, even if the file says otherwise. Make one line for approval before the rest.

### Local and cloned engines

Engines that run on the computer (Kokoro, Chatterbox and similar) are free, but they need checks that a paid API does for you.

- **Run-on after short lines.** Some engines keep talking after a short line ends and add seconds of made-up words. Transcribe every take with Whisper and word timestamps, and compare the words with the script.
- **Trim every take** at the earlier of the energy end and the last expected word + 0.35 s. If a take runs on, keep only its first N expected words (N = the script's word count) and cut after the Nth word.
- **Cache the word timings per take** (`<id>.words.json`), so a rebuild never re-transcribes. When Whisper's word count differs from the script's, spread the script's words over the spoken span; captions always use the script's spelling.
- **Listen to the lines where Whisper misheard short words** (one-syllable nouns and verbs, names). A mishearing can mean a slurred word. Re-take only that line.
- **Budget the time.** On a CPU, an engine like Chatterbox takes about 4–5 minutes a line, so 16 lines is over an hour. Say so up front, generate in the background, and skip takes that already exist.
- **Don't pitch-shift a cloned voice hard.** Pitch and speed changes make it stop sounding like the voice the founder picked. Use the take as generated; if two characters share the voice, ask before shifting and play both versions.
- **Consent and licence:** clone only a voice whose owner agreed, and check the licence of the engine and of any voice it was built from before anything is posted.

### A roster of switchable voices

If the founder wants to keep several voices and switch between them, keep a roster file in the brand brain. It's a `voices.json` with, for each voice: a short name, the voice_id, the model, the accent and what it's best for. Keep one audition take per voice, all reading the same lines, plus a small listening page.

- **Each brief names its voice.** Keep the script lines in the build folder.
- **To switch voices,** regenerate the same lines with the new voice_id, re-mix, and re-check the beat timings.

## Mixing

All of this is built into `tools/mix.sh`:

- each line levelled to −16 LUFS;
- music sidechain-ducked (threshold 0.012, ratio 6, attack 15 ms, release 400 ms);
- SFX at −7 dB;
- the final file at −14 LUFS, true peak −1.5.

<!-- file: shared/WORKFLOW.md -->
# How every video gets made: ask, build, improve, lock

Every format skill follows these four stages. The founder answers questions once and approves at the gates they chose. Claude does everything else: research, script, capture, voice, music, render, checks and fixes.

```
1 ASK (kickoff questions)  →  2 BUILD v1  →  3 IMPROVE (self-review loop, then founder rounds)  →  4 LOCK (STYLE-LOCK.md)
```

## 1 · Ask: the kickoff questions

**When:**

- the first video of a product;
- the first video of a new format or series;
- whenever the request leaves a real decision open.

**How:**

- Ask everything in **one message** (or one question form if the tool has one).
- Ask at most 8 questions, each with a **suggested answer** so the founder can just reply "ok".
- Never ask what the repo, the live site, the brand brain, the cast or `STYLE-LOCK.md` already answer.
- Save the answers in the brand brain or the video brief so nobody is asked twice.

### A · Always (first video for a product)

1. **Product, audience and goal.** Which product, who should watch, and what should they do afterwards (follow, comment, book, sign up, reply to the email)?
2. **Where it goes.** The platform(s) and shape (9:16, 16:9, 1:1), the length, and the language(s) of voice and captions.
3. **Look and feel.** Calm and premium, energetic, playful, or serious? Any video they love? (Links are studied for principles only, never copied.)
4. **Voice.** Founders' own voices, a narrator, characters from the cast, or no voice (text and music)? For a narrator, suggest three that fit from `voices.json`: the local ones are free and run on their computer, the ElevenLabs ones use their own account and credits. Their own recording or another voice they name is fine too.
5. **Presenter.** Who is on screen: nobody (product, narrator and text), **your own cartoon avatar made from your photo** (`product-focus-avatar`), a character from the cast, **you on camera**, or **an AI creator** (`product-focus-ugc`, costs credits)? For characters, branch on the answer (full flow: `CAST.md` → "Three ways to get a character"):
   - **"Do you already have characters or a mascot?"** If yes: which ones, and where are the files (images, layered art, a 3D model, a link) or a description? Load or create the cast entry.
   - **If not: "Do you want one?"** Options: *no characters* (product, narrator and text only); *yes, Claude creates an original one*; *not sure, suggest some*.
   - **If Claude creates one:** what kind (person, animal, object or mascot, robot, something abstract), its job next to the product (sceptic, believer, guide, narrator), its personality in three words, and who it's for (kids, shop owners, developers…). Then follow `product-focus-cast`.
6. **The real product.** What kind is it (website or web app, iOS or Android app, desktop app, command-line tool, physical product)? Where do I get the real screens: the live link and repo, a test account, the Simulator, or your phone screen recordings (`PRODUCT-TYPES.md` says what each needs)? Which features must or must not appear?
7. **How much I do alone** (pick one; it applies until changed):
   - **Full auto:** I build, self-review and deliver. You review the finished video.
   - **Script gate (recommended):** you approve the script and the voice before I render; everything else is automatic.
   - **Every step:** you approve the script, voice, first cut and final.
8. **Budget.** The maximum voice or AI credits I may spend on this video without asking again.

### B · Extra questions per format (only the ones not already answered)

| Format | Ask |
|---|---|
| **Instagram reel / Short** | Which reel family (character skit, real moment, founder talking head, faceless explainer, numbered list) or which format from `REEL-FORMATS.md`? A one-off or a series (name, number, posting day)? The CTA keyword, and who sends the promised thing? Which accounts post it, and are they Creator or Business (`INSTAGRAM-POSTING.md`)? |
| **Replicate a reel from a link** | The link(s); who presents (mascot, avatar, you, text) and in how many versions; one voice per version; the real screens needed and whether recordings exist; the accounts; anything a reel must never promise (`product-focus-replicate` §1) |
| **Research the reels that work** | Links, competitor accounts or a topic; how many reels; what you can record or film; whether I may read profiles in your signed-in browser, read-only (`product-focus-research` §1) |
| **A private kit for a product** | Where the kit lives; a private repo or not; where the finished reels, recordings, mascot, avatar and voices are; whether small images go in the repo (`product-focus-kit` §1) |
| **Product video** | Which feature or flow is the story? Which customer type is the hero? One cut or several (16:9 + 9:16, 30 s + 60 s)? Is a URL or QR in the end card? |
| **Investor video** | Cold email cut (75–90 s) or full film (2–4 min)? The stage and the ask, if it's to be shown at all? Which numbers are confirmed, with their sources? Who presents, and is there raw founder footage? |
| **Founder video (LinkedIn / X)** | Which story or lesson? Raw footage to use (path), or record new takes (I'll write a shot list)? Is it in a series ("Day N of …")? Who posts it, and when? |
| **Founder edit** | Where is the raw footage? What's the final piece (reel, LinkedIn episode, insert for another video)? Any lines that must stay in or must go? |
| **Avatar or UGC video** | Whose face (own photo or with consent), where the pose sheet comes from (free image AI, a connected API, or drawn in code), the outfit, the on-screen handle, and for an AI creator the provider and spend limit |
| **Slideshow or carousel** | The topic and who it's for; TikTok, Instagram or both, and also as a video?; who posts it (founder or product account); which real screens go on the slides; the last slide's one action; a folder to post from your phone, or your Appeeky or Postiz account (`product-focus-slideshow`) |
| **Character video** | Which characters from the cast? The situation and setting? Is anything new needed (a pose, a voice line, a prop)? |

## 2 · Build v1

1. **Plan.** Use `product-focus-strategy` to write hooks, the script sheet, the claims list and the techniques chosen (one or two).
2. **Gate (if the founder chose script gate or every step).** Show the script sheet, the hook options and the voice plan, then wait.
3. **Check the asset library** (`ASSET-LIBRARY.md`): list what the video needs and run `asset_lib.py plan`. Reuse everything found; make only what's missing, and save each new asset as it's made.
4. **Capture** the real product (`PIPELINE.md`) and look at every capture.
5. **Voice.** Reuse a saved take or generate it yourself (see "Voices without the founder" below). Check the pronunciation of the product and character names with a transcript.
6. **Sound.** Compose music and SFX in code (`tools/synth_kit.py`, `tools/sfx_kit.py`).
7. **Render and mix** with `tools/render-film.mjs` (or `tools/clip_reel.py` for library clips) and `tools/mix.sh`.
8. **Version.** Name the file `v1`.

## 3 · Improve: the loop

### 3a · The self-review loop (before the founder sees anything)

Repeat **up to 3 rounds**, until every check passes:

1. Run `tools/check.sh <video> 3`. It checks loudness, still stretches and the frame sheet.
2. **Look at the frame sheet yourself.** Check that nothing overlaps or crops, text is inside the safe zone, taps land on the real button, the logo is right and every product screen is real.
3. **Transcribe the final mix.** Check the names are said right, there are no banned or AI-sounding words, and the timing matches the captions.
4. Run the quality gate in `SHORT-FORM-CRAFT.md` §9 and the rules in `RULES.md`.
5. **Compare against `STYLE-LOCK.md`,** if the series has one. Every locked value must match.
6. Fix everything found and re-render as v1.1, v1.2, and so on.

Then deliver the best version with a short report:

- what was checked;
- what was fixed;
- anything you couldn't fix, and why.

**Never claim a check you didn't run.**

### 3b · Founder rounds

1. **Turn each note into a concrete change and a rule.** For example, "too fast" becomes: hold every product shot at least 2.5 s.
2. Apply the change and run the self-review loop again.
3. **Deliver v2, v3 and so on,** each with a one-line changelog.
4. Write every new rule into the brain's founder-taste or decision log, so the next video starts with it.
5. **Keep going until the founder approves.** If two rounds pull in opposite directions, show both versions side by side and ask which way to go.

## 4 · Lock: make the approved pattern the standard

When the founder approves a video, write or update `video-brain/STYLE-LOCK.md` (template: `references/templates/style-lock.md`). It has one section per format or series, holding the exact values that made it work:

- length and pace;
- layout zones;
- type sizes;
- colours;
- motion timings and easing;
- transitions;
- caption style;
- cast size and position;
- voices with their settings;
- music BPM, style and level;
- the SFX map;
- the end card and CTA;
- the hook pattern.

**From then on:**

- **Every new video in that format loads `STYLE-LOCK.md` first and matches it.** Only the content changes: the situation, hook, product moment and lines.
- **A lock value changes only when the founder asks.** Update the lock, note the date and reason, and apply it to future videos. Never quietly re-edit approved old videos.
- **A new format starts its own lock.** It never copies another format's values blindly; shared brand values (colours, fonts, logo) still come from the brand brain.

## Voices without the founder

Claude generates every voice line itself, using the first of these that's available:

1. **A voice connector** in the tool (for example ElevenLabs).
2. **An API key** in the environment (`ELEVENLABS_API_KEY`, `OPENAI_API_KEY`).
3. **A local free voice:** the pack's local voices (`granite`, `harbor`, `marigold`, `tarang` and sixteen more; see `voices.json` → `local`), made with `local-voices/say.py`.

**The voice comes from:**

- the cast entry;
- or the brand brain's voice table;
- or the kickoff answer.

**Rules:**

- Estimate the credit cost first and stay inside the budget. Ask only when a job would go over it.
- Never repeat a paid generation just to retry. Re-take only the line that failed.
- With no voice provider at all, say so once. Then offer the local voice or captions-only, and continue with the founder's choice.

## Which skill for which video

In Claude Code, type the slash command, or just describe the video: `product-focus-videos` routes it. Codex and other tools choose the skill from the request.

| You want | Command | What it does |
|---|---|---|
| Not sure, or several videos | `/product-focus-videos` | Asks the kickoff questions, then routes to the right skill |
| Ideas, hooks, a script, a series plan, or why a video lost viewers | `/product-focus-strategy` | Plans and writes. It renders nothing |
| Instagram reel, Short or TikTok | `/product-focus-reel` | Skit, real moment, founder talking head, faceless explainer or list |
| Product, feature, explainer or launch video | `/product-focus-product-video` | The real product, told as a story, 16:9 + 9:16 |
| Investor video | `/product-focus-pitch` | Founders open it, hooked in 30 s, "Let's talk" |
| Founder video for LinkedIn or X | `/product-focus-linkedin-x` | The founders' own voices, a "Day N" series, plus the post text |
| Edit raw founder footage | `/product-focus-founder-edit` | Transcripts, cuts on word boundaries, levelled voice, captions |
| Add, change or retire a character or mascot | `/product-focus-cast` | Interview, art check, voice audition, screen test |
| A talking cartoon of you from one photo | `/product-focus-avatar` | Pose sheet → talking strips → lip-synced presenter |
| A UGC or creator-style video | `/product-focus-ugc` | Your avatar, an AI creator, or you on camera; always a demo |
| A TikTok slideshow or Instagram carousel | `/product-focus-slideshow` | Slides with your real screens, checked against TikTok's buttons; also as a 9:16 video |
| Remake a reel from a link for your product | `/product-focus-replicate` | Fetch, transcribe, frame-by-frame breakdown, your version with real screens |
| Find what works in your niche and plan reels | `/product-focus-research` | Outliers, breakdowns, a playbook in order |
| Set up a private kit so any session keeps making the same reels | `/product-focus-kit` | START-HERE, starter prompt, brain, cast, reels log, asset map, its own command |

## Edge cases for the whole workflow

The full list, by product, reference, voice, output and new user, is in `EDGE-CASES.md`. The most common:


| Situation | What to do |
|---|---|
| **No brand brain yet** | Build it first from the repo and live site, and ask only the blanks |
| **The product can't be captured** (no URL, needs a login, app not running) | Ask once for a test account or the dev command. Never draw the UI instead |
| **A feature in the script isn't live** | Cut it, or show it as clearly labelled roadmap, never as working (investor video only) |
| **The founder wants something that breaks a rule** (fake numbers, "demo" labels, unreleased features as live) | Say which rule and why, and offer the closest honest version |
| **The founder gives a reference video** | Analyse it for structure, pacing and sound only (START-PROMPT part C). Keep the analysis in the brain. Never copy its footage, music or look, never publish its frames, and delete downloads afterwards |
| **There are several products** | Ask which product. Load only that product's brain, cast and lock |
| **Two requests at once** (reel + product video) | Do them one at a time. Share the captures, keep separate locks |
| **The budget runs out mid-video** | Stop before going over it. Say what's left and the cost to finish |
| **A tool is missing** (ffmpeg, Playwright, Python packages) | Say exactly what's missing and the install command. Install only after the founder says yes |
| **The founder goes quiet at a gate** | Wait. Never post, publish or spend past the gate |
| **An approved series needs a fresh look** | Only on the founder's request. Start a new lock version (v2) and leave the old one in history |

<!-- file: templates/episode-brief.md -->
# Character-reel episode brief (fill in; founder's OK before recording voice)

- **Series / episode slug:**
- **The one idea (one sentence):**
- **Source** (content plan / pillar):
- **True in the product today?** (brand brain "LIVE today" line, or the screen you'll capture):
- **Length target** (27–42 s):

## Lines (customer's language; speaker)
| id | speaker | line | on screen |
|---|---|---|---|
| b1 | believer | (the hook, spoken at 0.0 s) | headline + first loop pill |
| s1 | sceptic | | |
| … | | | |
| b_last | believer | "… Comment [WORD]." | CTA button |

## Dopamine loops (question → answer, ≤ 5 words each)
1. ? → ✓   2. ? → ✓   3. ? → ✓   4. ? → ✓

## Chapter tags
01 · … / 02 · … / 03 · … / 04 · …

## Real product shots
| Moment | Screen | Source (capture script / file) |
|---|---|---|

## SFX moments (SOUND.md vocabulary)

## Voice credit estimate (lines × takes):

<!-- file: templates/kit/SKILL.template.md -->
---
name: PRODUCT-reels
description: Make the next Instagram reel for PRODUCT in its approved style. Loads PRODUCT's kit (brand brain, voice, cast, accounts, style lock, reels log, playbook, asset map) and then uses the product-focus-videos skills to replicate a reel from a link, build the next reel in the playbook, or plan new ones. Use whenever the request mentions PRODUCT reels, videos, the PRODUCT mascot or avatar, or pastes a reel link for PRODUCT.
---

# PRODUCT reels

1. Read `START-HERE.md` in this folder, then `brain/` (all files), `reels/REELS-LOG.md` and `research/PLAYBOOK.md`.
2. Ask what to make, with a suggestion: the next reel in the playbook, or "paste a reel link".
3. A reel link → `product-focus-replicate`. The next playbook reel → `product-focus-reel` (or `product-focus-replicate` if it has a reference). New ideas → `product-focus-strategy`. More research → `product-focus-research`.
4. Follow the rules in `START-HERE.md` and `brain/`. Real product only.
5. When the reel is done: update `reels/REELS-LOG.md`, add `reels/<reel>/POST.md`, add new files to `assets/ASSETS.md`, log decisions in `brain/DECISION-LOG.md`, and commit the kit if it has a repo.

<!-- file: templates/kit/START-HERE.md -->
# PRODUCT reels: start here

Read this first. It tells a new session everything it needs to keep making PRODUCT's reels in the same style.

## 1 · What PRODUCT is (one paragraph)

[What it does today, for whom, on which platforms, the store link. Only what is live today.]

## 2 · Rules for every PRODUCT reel

- Only the real product on screen: real recordings or captures. Never mock up a screen.
- [Product-specific rules: words to avoid, promises never to make, features not live yet.]
- Copy the structure of reference reels, never their footage, words or audio.
- Never post. Deliver the file and `POST.md`; the founder posts.
- Ask before spending voice or render credits (say the cost first) and before downloads.

## 3 · The cast and voices

| Presenter | What it is | Files | Voice | Notes |
|---|---|---|---|---|
| [Mascot] | [2D / 3D, approved model] | [path] | [voice name and settings] | [never redraw or recolour] |
| [Founder's avatar] | [cartoon from the founder's photo] | [path] | [voice] | [not for reuse outside PRODUCT] |

Details: `brain/CAST.md`.

## 4 · Where things are

| What | Where |
|---|---|
| Product repo | [path] |
| Real screen recordings | [path] (see `assets/ASSETS.md`) |
| Finished reels | [path] |
| Mascot files | [path] |
| Avatar art | [path] |
| Voice files | [path] |
| Asset library (3D clips, plates, voice takes, avatar poses, cut screens) | `media/library/` (`asset_lib.py list media/library`) |
| Reference-reel study | `research/` (text only; videos stay local or are deleted) |

## 5 · What's done and what's next

See `reels/REELS-LOG.md`. In short: [N] reels done, [N] posted. Next: [the next reel and why].

## 6 · How to make the next reel

1. Paste a reel link and say "replicate this for PRODUCT" (`product-focus-replicate`), or say "make the next reel in the playbook".
2. Claude asks a few questions, shows the beat table, and builds after your yes. It reuses everything in `media/library/` and makes only what's missing (`ASSET-LIBRARY.md`), so a reel takes minutes, not an hour.
3. Tools on this computer: [ffmpeg, Python venv path, Node and Playwright, Blender, Rhubarb, voice account].
4. Output: 1080×1920, 30 fps, −14 LUFS, plus `POST.md`.

## 7 · Accounts

See `brain/ACCOUNTS.md`.

<!-- file: templates/kit/STARTER-PROMPT.md -->
# Starter prompt for PRODUCT reels

Open Claude Code in this folder (or with the `PRODUCT-reels` skill installed) and paste:

```
We're making Instagram reels for PRODUCT. Use the PRODUCT-reels skill and the product-focus-videos skills.
1. Read START-HERE.md, everything in brain/, reels/REELS-LOG.md and research/PLAYBOOK.md.
2. Check the tools listed in START-HERE §6 without installing anything.
3. Tell me in five lines where things stand: reels done, posted, next, and anything waiting on me.
4. Then ask me what to make, with your suggestion: the next reel in the playbook, or a reel link I paste.
Ask your questions before making anything. Don't spend credits, download or post without asking.
```

To replicate one reel straight away:

```
/PRODUCT-reels
Replicate this reel for PRODUCT: [link]. Ask me your questions first, then show me the breakdown and the beat table before you build.
```

<!-- file: templates/kit/assets/ASSETS.md -->
# Where PRODUCT's files are

Heavy files stay on the computer. This file says where.

| What | Path | Size / length | Notes |
|---|---|---|---|

<!-- file: templates/kit/brain/ACCOUNTS.md -->
# Where PRODUCT reels are posted

| Account | Whose | Creator or Business | Posts | Collab with |
|---|---|---|---|---|
| | | | | |

- CTA keyword: [WORD]. Who sends the link: [person or DM tool].
- Rhythm the founder can keep: [for example 3 a week]. Never promise more in a reel.

<!-- file: templates/kit/brain/BRAND-BRAIN.md -->
# PRODUCT brand brain

| Field | Value | Source |
|---|---|---|
| Name and how to say it | | |
| One line: what it does | | |
| Who it's for | | |
| Platforms and store link | | |
| LIVE today (features you can show) | | |
| NOT live (never show working) | | |
| Colours (hex) | | |
| Fonts | | |
| Logo files | | |
| Tagline | | |
| Real numbers you may show (with source) | | |

<!-- file: templates/kit/brain/CAST.md -->
# PRODUCT cast

## [Mascot name]
- What: [2D / 3D; approved model or art file and path]
- Rules: [never redraw or recolour; how it moves; expressions available]
- Voice: [provider, voice name, settings]
- Used in: [reels]

## [Founder's avatar]
- What: [cartoon from the founder's photo; poses and talking strips; path]
- Voice: [provider, voice name, settings]
- Rights: the founder's likeness. Use only for PRODUCT and the founder's own videos.

<!-- file: templates/kit/brain/DECISION-LOG.md -->
# PRODUCT decision log

| Date | Decision | Founder's words | Where |
|---|---|---|---|

<!-- file: templates/kit/brain/OPEN-ITEMS.md -->
# PRODUCT open items

| # | Item | Waiting on | Since |
|---|---|---|---|

<!-- file: templates/kit/brain/STYLE-LOCK.md -->
# PRODUCT style lock

One section per approved format (see the pack's `templates/style-lock.md` for the full list of values). Change a value only when the founder asks; note the date and reason.

<!-- file: templates/kit/brain/VOICE.md -->
# How PRODUCT talks

- **Tone:** [for example: playful, a little roasting, never mean]
- **Say:** [words and phrases that fit]
- **Never say:** [words, claims, promises to avoid]
- **Sample lines that were approved:** [quote them, with the reel they came from]
- **Captions:** [hook-first, length, emoji use, hashtags]

<!-- file: templates/kit/gitignore.template -->
# copy to .gitignore in the kit
media/
*.mp4
*.mov
*.m4a
*.mp3
*.wav
*.blend
*.zip
.env
.DS_Store

<!-- file: templates/kit/reels/POST-TEMPLATE.md -->
# [Reel title]

File: [name].mp4 ([length], 1080x1920, [loudness])
Post on: [account], Collab with [account]. Slot: [day, time, time zone]
Cover: [frame or cover file]
Sound: [voice only, don't add a song] or [add in the picker: song, artist]

## Caption
[hook line]

[2-3 short lines, true today]

[one CTA]

[3-5 hashtags]

## After posting
- Reply to every [WORD] comment with the link.
- Add the 48-hour numbers to reels/REELS-LOG.md.

<!-- file: templates/kit/reels/REELS-LOG.md -->
# PRODUCT reels log

## Done

| # | Reel | File | Length | Format | Presenter and voice | Posted on (link) | 48 h numbers |
|---|---|---|---|---|---|---|---|

## Next

| # | Reel | Format | Reference | What it needs |
|---|---|---|---|---|

<!-- file: templates/kit/research/BREAKDOWNS.md -->
# Reference reel breakdowns (private)

| # | Link | Views | Length | Format | Hook (0-3 s) | Music and audio | Visuals and animation | Transitions and pace | Middle | CTA | Why it works |
|---|---|---|---|---|---|---|---|---|---|---|---|

<!-- file: templates/kit/research/PLAYBOOK.md -->
# PRODUCT reel playbook

## Formats that work in this niche
[From the study, with evidence.]

## Reels to make, in order
| # | Reference | Format | PRODUCT version (hook + real screen) | Needs |
|---|---|---|---|---|

## What to record
## Posting plan
## Open questions

<!-- file: templates/kit/research/refs.csv -->
number,link,creator,views,likes,comments,length_s,format,has_speech,posted

<!-- file: templates/reel-breakdown.md -->
# Reel breakdown (one per reference reel; private, never published)

| Field | What to write |
|---|---|
| Link and facts | Link, creator, views, likes, comments, length, posted date, music credit. Like rate vs the account's usual (a far lower rate suggests a paid boost) |
| Format | From `REEL-FORMATS.md` (name two if it mixes) |
| Hook (0–3 s) | The first frame, the first words spoken, the text on screen. Why a thumb stops |
| Music and audio | Voice only, voice over music, or music only; trending song or original; loudness (LUFS) |
| Visuals and animation | Who or what is on screen; captions (font, colour, position, word-by-word or lines); overlays and how they move |
| Transitions and pace | Cuts per 10 s; hard cuts, whips, zooms, split screens; the longest still moment |
| Middle | Each beat with its time: setup, tension, reveal, proof, payoff |
| CTA | The exact ending: comment a keyword, follow, link, a question, or none |
| Why it works | The one or two things it couldn't lose without flopping |
| Your product's version | The format, the new hook line, and the real screen that proves it (recording + time) |

<!-- file: templates/script-sheet.md -->
# Script sheet (one per episode; founder's OK before voice or credits)

- **Series · episode:**
- **The one idea (one sentence, true in the product today):**
- **Audience and the moment they watch:**
- **Structure** (story arc / script format / lead + loops / dopamine loop / numbered list / branded story / sell the after):
- **Length target:**
- **Lessons used (1–2 from `SHORT-FORM-CRAFT.md`) and how each changes this video:**
  1.
  2.

## Hooks (body identical after the hook)

| | Frame-0 picture | On-screen title | First spoken words | Lean (proof / pain / benefit / surprise) |
|---|---|---|---|---|
| A | | | | |
| B | | | | |

Muted test: picture + title say it? Eyes-closed test: voice says it?

## Timecoded script and cut list

| Time | Voice line | On-screen title / caption | Picture (real source: file, capture, timecode) | Sound (cue → meaning) | New information this cut adds |
|---|---|---|---|---|---|
| 0.0– | | | | | |
| | | | | | |

Loops: opened at __ s → answered at __ s (every one answered before the CTA).

## CTA (one)

- Words:
- Who delivers it (who replies to the keyword, where the link goes):

## Caption

```
[hook restated]
[the pain, in the customer's words]
[the after]
[the one CTA]
[3–5 hashtags]
```

## Claims and how each was verified

| Claim | Verified by (seen in live product / source of number) |
|---|---|

## Test plan

What changes between A and B, the date and slot, and what decides the winner (3-s hold, completion, qualified replies).

<!-- file: templates/series-plan.md -->
# Series plan (one per series)

- **Series name and numbering** ("[Name] · 01", "Part N", "Day N of 30"):
- **Platform(s) and cadence** (and the appointment line said at the end, e.g. "Part 3 on Thursday"):
- **Who it's for:**
- **The repeatable shape:** one moment → one action → one payoff:
- **What changes each episode** (situation, hook, location, person):
- **What never changes** (series tag, captions style, colours, sound cues, end card, CTA):
- **Cover rule** (so the profile grid reads as one set):
- **Host** (founders / a character / faceless) and **voice**:
- **The real product moment in every episode:**
- **Claims it must never make:**

## Six-attribute check (`SHORT-FORM-CRAFT.md` §6)

| Attribute | How this series does it |
|---|---|
| Repetition and branding | |
| Appointment effect | |
| Browsability | |
| Visual variety | |
| Distinct editing style | |
| Lived experience | |

## First five episodes

| # | Situation | Hook A | Hook B | Payoff | Real product moment |
|---|---|---|---|---|---|
| 01 | | | | | |
| 02 | | | | | |
| 03 | | | | | |
| 04 | | | | | |
| 05 | | | | | |

<!-- file: templates/style-lock.md -->
# STYLE-LOCK: the approved pattern (save as `video-brain/STYLE-LOCK.md`)

Every new video in a locked format matches these values. Only the content changes. A value changes only when the founder asks; give each change a date and a reason.

## <Format or series name>   (lock v1 · approved <date> from <video file + version>)

**Shape**

- Aspect, size, fps:
- Length (target, min–max):
- Pace (words a minute), the longest still stretch allowed:
- Hook pattern (frame-0 picture, title, first words):
- Structure (beats with times):
- Techniques used (1–2) and how:

**Look**

- Canvas or stage (hex):
- Layout zones (top bar, kicker, headline, middle, loop pill, subtitles, footer), with pixel boxes:
- Type (font, size, weight per role):
- Colours per role (headline line 1 and 2, accent, CTA):
- Product framing (device frame, scale, shadow, safe margins):
- Transitions (which ones, at most how many):
- Motion (durations, easing, stagger):
- Captions (words per card, position, highlight colour):

**Cast** (if any)

- Who appears, their size and position, their product-mode corner position:
- Voice per character (provider, voice_id, model, pitch, speed):

**Sound**

- Music (style, BPM, level under the voice, where it drops or opens):
- SFX map (sound → meaning, level):
- Loudness (−14 LUFS integrated, true peak ≤ −1.5):

**End**

- End card, CTA wording, button style, cursor click, QR or URL:

**Changes**

| Date | Value | From → To | Reason (founder's words) |
|---|---|---|---|

<!-- file: templates/video-brief.md -->
# Video brief (fill in, get the founder's OK before recording voice or rendering)

- **Format:** Instagram reel / LinkedIn-X / Investor video / Product video / Founder edit
- **Platform(s) and who watches:**
- **Length and size(s):**
- **The one idea (one sentence):**
- **The hook (frame 0, word for word):**
- **The CTA (word for word, on the orange button):**

## True today? (every claim → its source)
| Claim / screen | Source (brand brain LIVE line, capture file, footage clip + seconds) |
|---|---|

## Script / beat sheet
| Time | On screen (real product source) | Voice line | Sound (music state, SFX) |
|---|---|---|---|

## Voice
- Who speaks (founders’ real takes / character voice / narrator / product voice: chosen? ______)
- Credit estimate if ElevenLabs:

## Skills to use (from SKILL-MAP.md only)

## Deliverables
- [ ] master .mp4  - [ ] -mobile.mp4  - [ ] .srt  - [ ] cover .png  - [ ] post text / caption  - [ ] notes .md

## Open questions for the founder
