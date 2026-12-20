# Product Focus Videos

**Make videos about your product just by asking.** Claude does the work for you: it writes, records, edits and checks the video. You answer a few questions and say "yes" or "change this".

[![The 83-second launch video, made with these skills: the 14 skills, slideshows, and how to use them in three steps](media/video/preview.gif)](media/video/product-focus-videos-launch.mp4)

▶️ **[Watch the launch video with sound (MP4, 83 s, 16:9)](media/video/product-focus-videos-launch.mp4)** · [smaller copy for phones](media/video/product-focus-videos-launch-mobile.mp4) · [captions](media/video/launch-video.srt). Claude made all of it with the tools in this repo: the frames, the composed music, the sound effects, the lip-sync and the voice (Bismil, generated with [ElevenLabs](https://elevenlabs.io)). Every screen in it is real: the live GitHub page, the real installer, the README, and a slideshow made with `product-focus-slideshow`. How it was made, and the source of every screen: [`media/video/NOTES.md`](media/video/NOTES.md).

[![The same video as a vertical reel: a talking cartoon avatar, made from photos, explains the 14 skills](media/video/reel-preview.gif)](media/video/product-focus-videos-reel.mp4)

▶️ **[Watch it as a reel (MP4, 83 s, 9:16)](media/video/product-focus-videos-reel.mp4).** The same video, laid out again for Reels, Shorts and TikTok, from the same page and the same voice. The presenter is a talking cartoon made from photos with `product-focus-avatar` (art from ChatGPT, everything else in code). The avatar is the author's own face: [not licensed for reuse](#19--questions-and-problems). Every one of its 8 poses has its own drawn mouths (closed, open, round), swapped in place on every syllable, with blinks and a pose change on each beat. Source for both shapes: [`media/video/source/`](media/video/source/). How to make your own avatar: [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).

---

## Quick start (2 minutes)

**1 · Install it, with one command.** Open a terminal inside your product's folder (the code of the app the videos are about) and paste:

```bash
curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash
```

**…or let Claude install it.** Open Claude Code in your product's folder and paste this as your first message:

```
Install the Product Focus Videos skills from https://github.com/sunainuxdesigner-web/product-focus-videos
Run its one-line installer: curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash -s -- --yes --start none
Then tell me what it installed and which video tools are missing (and how to get them).
After that, use the product-focus-videos skill: read it, look at the product in this folder, and ask me your first questions before making anything.
```

If the `/product-focus-…` commands don't show up straight away, restart Claude Code (`/exit`, then `claude`) so it loads the new skills. **Codex:** paste the same message. **A chat-only AI** (claude.ai, ChatGPT, Gemini): upload [`PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`](PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md) and paste the first prompt from [START-PROMPT.md](START-PROMPT.md).

**2 · Ask for a video.** For example:

```
/product-focus-videos
Make a 30-second Instagram reel about [product] for [who it's for]. Ask me your questions first.
```

It asks a few questions, shows you the script, makes the video, checks it, and saves the style you approve. More prompts: [section 5](#5--start-the-first-prompt) and [section 10](#10--prompts-for-every-kind-of-video). **Want your own talking cartoon?** [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).

**3 · Or paste a reel you like.** Saw a reel that went viral? Paste its link:

```
/product-focus-replicate
Make this reel for my product: https://www.instagram.com/reel/XXXXXXXX/
```

Claude watches it frame by frame, tells you why it works, and shows you a plan for your own version with your real product. It builds only after you say yes. [How it works](#7--make-a-reel-from-a-link).

---

## Contents

1. [What is this? (the simple version)](#1--what-is-this-the-simple-version)
2. [What you can make](#2--what-you-can-make)
3. [Install it (one command)](#3--install-it-one-command)
4. [What gets installed](#4--what-gets-installed)
5. [Start: the first prompt](#5--start-the-first-prompt)
6. [What to give it: a website, a mobile app, or something else](#6--what-to-give-it-a-website-a-mobile-app-or-something-else)
7. [Make a reel from a link](#7--make-a-reel-from-a-link)
8. [Your private product kit](#8--your-private-product-kit)
9. [How a video gets made, step by step](#9--how-a-video-gets-made-step-by-step)
10. [Prompts for every kind of video](#10--prompts-for-every-kind-of-video)
11. [Characters and mascots](#11--characters-and-mascots)
12. [Voices (listen here)](#12--voices-listen-here)
13. [Slash commands: which one for which video](#13--slash-commands-which-one-for-which-video)
14. [Which AI tools it works with, and skills that help](#14--which-ai-tools-it-works-with-and-skills-that-help)
15. [What you need on your computer](#15--what-you-need-on-your-computer)
16. [What's in this repo, and the tests](#16--whats-in-this-repo-and-the-tests)
17. [Rules it always follows](#17--rules-it-always-follows)
18. [When things aren't simple (edge cases)](#18--when-things-arent-simple-edge-cases)
19. [Questions and problems](#19--questions-and-problems)

---

## 1 · What is this? (the simple version)

- **A "skill" is a set of instructions an AI assistant can learn.** This repo has **14 skills** that teach Claude (or Codex) to make videos.
- **You install them once** with one command.
- **Then you talk to Claude** in your product's folder: "Make an Instagram reel about my app." Or paste a reel link: "Make this for my app."
- **Claude asks you a few questions,** like "Which voice do you like?" or "Do you want a character?"
- **Claude makes the video by itself:**
  - takes pictures and recordings of your real app;
  - writes the script;
  - makes the voice;
  - makes the music;
  - puts it all together.
- **Claude watches its own video** and fixes mistakes before you see it.
- **You say what to change.** It makes a new version, and repeats until you're happy.
- **When you say "approved",** it remembers that style, and your next videos look and sound the same.

That's it. You don't need to know video editing.

---

## 2 · What you can make

| | Video | What you get |
|---|---|---|
| 📱 | **Instagram reel, YouTube Short, TikTok** | A vertical video of up to about 60 s with a strong first second, captions and a call to action. Six styles: a **character skit**, a **real customer moment**, a **founder talking to camera**, a **faceless explainer**, an **animated explainer with a presenter**, and a **numbered list** |
| 🎬 | **Product video** | An explainer, feature or launch video (20–90 s) in wide 16:9 and vertical 9:16, told as a short story with your real app on screen |
| 📈 | **Investor video** | A 75–90 s video you can send to investors by email: the founders open it, it hooks in 30 s, and it ends with "Let's talk" |
| 💼 | **LinkedIn / X founder video** | A founder-led series ("Day 1 of 10"), with captions and the post text written for you |
| ✂️ | **Founder footage edit** | Your phone recordings turned into a clean edit: cut on words, levelled voice, name cards, captions |
| 🧑‍🎨 | **Your own cartoon avatar** | Upload one photo, get an 8-pose cartoon of you that talks, lip-synced to every word, presenting fast animated reels |
| 🤳 | **UGC videos** | Creator-style videos three ways: your cartoon avatar (free), an AI creator through a connected API (budgeted), or you on camera with a shot list |
| 🖼️ | **TikTok slideshows and Instagram carousels** | 5–8 slides with a hook, your real screens and a caption, checked so no words sit under TikTok's buttons. Also as a 9:16 video. [See one](#make-a-slideshow-or-carousel) |
| 🎭 | **Characters and mascots** | Your own characters, or brand-new ones Claude designs, kept the same in every video |
| 🔁 | **A reel from a link** | Paste any Instagram reel, TikTok or Short. Claude breaks it down frame by frame and makes your version: same structure, your real product, your voice and characters |
| 🔎 | **Research and a playbook** | Finds the reels that beat their own accounts in your niche, breaks each one down, and gives you an ordered list of reels to make |
| 🗂️ | **A private kit for your product** | One folder (and an optional private repo) so any new chat knows your product, your cast, your voices and what's done and next, with its own command |
| 🧠 | **Plans and scripts** | Series ideas, hooks, timed scripts, captions, and "why did people stop watching?" fixes |

---

## 3 · Install it (one command)

**Open a terminal inside your product's folder** (the code of the app the videos are about), then paste:

```bash
curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash
```

**Or clone it first:**

```bash
git clone https://github.com/sunainuxdesigner-web/product-focus-videos.git && cd product-focus-videos && ./install.sh
```

**What the installer does:**

1. It finds the AI tools on your computer and installs the 14 skills for each one:
   - **Claude Code:** `~/.claude/skills`;
   - **Codex:** `~/.codex/skills`;
   - **other Agent Skills tools:** `~/.agents/skills`.
2. If you already have a skill with the same name, it keeps a backup of it.
3. It checks the video tools (ffmpeg, Node + Playwright, Python). It tells you what's missing and how to install it, but never installs anything by itself.
4. It says **"✅ Everything is done"**, then offers to open Claude Code or Codex right there with the first prompt already typed.

**Installer options:**

| Flag | What it does |
|---|---|
| `--claude` / `--codex` / `--agents` | Install only for that tool |
| `--project [DIR]` | Install into one project (`DIR/.claude/skills` + `DIR/.agents/skills`) instead of your home folder |
| `--start claude\|codex\|none` | Choose what opens after installing |
| `--yes` | Don't ask anything |
| `--uninstall` | Remove the skills |

**Or let Claude do it:** open Claude Code in your product's folder and paste:

```
Install the Product Focus Videos skills from https://github.com/sunainuxdesigner-web/product-focus-videos
Run its one-line installer: curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash -s -- --yes --start none
Then tell me what it installed and which video tools are missing (and how to get them).
After that, use the product-focus-videos skill: read it, look at the product in this folder, and ask me your first questions before making anything.
```

Pass options through curl like this: `curl -fsSL …/install.sh | bash -s -- --codex --start codex`.

**Updating:** run the same command again. **Removing:** add `--uninstall`.

---

## 4 · What gets installed

Fourteen folders, one per skill. Each has a `SKILL.md` (the instructions) and a `references/` folder (guides, templates and tools).

| Skill | Slash command | What it does |
|---|---|---|
| **product-focus-videos** | `/product-focus-videos` | **Start here.** It reads your product, asks the kickoff questions, and sends each request to the right playbook. It holds all the shared guides, templates and tools |
| **product-focus-strategy** | `/product-focus-strategy` | Plans before building: series ideas, hooks, timed scripts, captions, hook A/B tests, retention fixes |
| **product-focus-reel** | `/product-focus-reel` | Instagram reels, Shorts and TikTok |
| **product-focus-replicate** | `/product-focus-replicate` | Paste a reel link: it breaks the reel down and makes your version with your real product |
| **product-focus-research** | `/product-focus-research` | Finds and studies the reels that work in your niche, then plans yours in order |
| **product-focus-kit** | `/product-focus-kit` | Sets up a private kit for one product, so every new chat keeps making the same reels |
| **product-focus-product-video** | `/product-focus-product-video` | Product, explainer, feature and launch videos |
| **product-focus-pitch** | `/product-focus-pitch` | Investor videos sent by email (the word "pitch" is only in the skill name, never on screen) |
| **product-focus-linkedin-x** | `/product-focus-linkedin-x` | LinkedIn and X founder videos, plus the post text |
| **product-focus-founder-edit** | `/product-focus-founder-edit` | Editing founders' raw recordings |
| **product-focus-cast** | `/product-focus-cast` | Characters and mascots: add, create, voice, test, retire |
| **product-focus-avatar** | `/product-focus-avatar` | Your photo → an 8-pose cartoon → a lip-synced presenter in animated explainer reels |
| **product-focus-ugc** | `/product-focus-ugc` | UGC-style videos: your avatar, an AI creator (Higgsfield or another connected API), or you on camera |
| **product-focus-slideshow** | `/product-focus-slideshow` | TikTok slideshows and Instagram carousels, made with the open-source [open-slideshow](https://github.com/appeeky/open-slideshow) |

**Inside every skill's `references/`:**

| File | What it's for |
|---|---|
| `shared/RULES.md` | The rules every video follows (section 17) |
| `shared/PRODUCT-TYPES.md` | What to give it for a website, a mobile app and other products (section 6) |
| `shared/EDGE-CASES.md` | What it does when things aren't simple (section 18) |
| `shared/REEL-FORMATS.md` | Ten reel formats that keep going viral, from a study of 50 reels |
| `shared/INSTAGRAM-POSTING.md` | What goes in `POST.md`, Creator vs Business accounts, songs, and reading your numbers |
| `shared/WORKFLOW.md` | How every video is made: ask → build → self-review → your notes → lock |
| `shared/CAST.md` | How characters and mascots work, with every edge case |
| `shared/ASSET-LIBRARY.md` | Make heavy assets once (3D clips, voices, avatar poses, screen cuts) and reuse them, so a reel takes minutes, not an hour |
| `shared/MOTION-EFFECTS.md` | 18 motion effects, the sound for each event, the 1-second pace check and a one-prompt reel template |
| `shared/SHORT-FORM-CRAFT.md` | The craft of short videos: hooks, structure, retention, editing, sound, series, a 10-point quality gate |
| `shared/PIPELINE.md` | The video pipeline, step by step |
| `shared/SOUND.md` | Voice, music, sound effects and loudness |
| `shared/voices.json` | The starter voices (section 12) |
| `shared/SKILL-MAP.md` | Other skills that can help, if you have them installed |
| `shared/BRAND-BRAIN-TEMPLATE.md` | The form Claude fills in about your product |
| `shared/tools/` | `render-film.mjs` (draws frames), `mix.sh` (mixes and encodes), `check.sh` (checks the video), `synth_kit.py` (music), `sfx_kit.py` (sound effects), `distractatron.py` (finds boring still moments), `slide_card.sh` (fits a screen to a slide without cutting it), `avatar_cut.py` (pose sheet or strip → transparent poses), `pose_canvas.py` (a pose on magenta, to upload), `talk_pose.py` (a talking strip → base pose, mouth patches, eyes, check image), `talk_strip.py` (the patch maker), `mouth_track.py` (Rhubarb + loudness → 30 fps mouth track), `avatar_data.py` (poses + track → `data.js`), `talking-avatar.js` (drop-in talking avatar for a page), `mouth_fit.py` (older fallback), `asset_lib.py` (the asset library: save a 3D clip, voice take, avatar pose or screen cut once, reuse it everywhere), `clip_reel.py` (assembles a reel from library clips in under a minute) |
| `templates/` | `script-sheet.md`, `series-plan.md`, `episode-brief.md`, `video-brief.md`, `style-lock.md`, `reel-breakdown.md`, and `kit/` (every file of a product kit) |

**What Claude creates in your product's folder** (nothing is created outside it):

```
video-brain/
├── BRAND-BRAIN.md     your product: name, colours, fonts, logo, audience, what's live today
├── CAST.md            your characters and mascots (if any)
├── STYLE-LOCK.md      the approved style of each format, written after you approve a video
├── voices.json        your chosen voices
└── cast/<name>/       character art (yours, or the ones Claude designs and you approve)
```

The videos themselves go in a build folder Claude tells you about (for example `videos/<name>/`), with an MP4 for each size, captions (`.srt`) and a cover image.

---

## 5 · Start: the first prompt

Open **Claude Code** in your product's folder and paste this. Change `[YOUR URL]` to your website, or delete that part.

```
/product-focus-videos

Get ready to make videos for the product in this folder.
1. Read the product-focus-videos skill and everything in its references (rules, workflow, cast, craft, pipeline, sound, voices, skill map, templates).
2. Build the brand brain (video-brain/BRAND-BRAIN.md) from this repo and the live site [YOUR URL]: name and pronunciation, colours, fonts, logo, who it's for, what's LIVE today and what isn't. Never guess.
3. Check for video-brain/CAST.md (characters/mascots) and video-brain/STYLE-LOCK.md (approved patterns) and load them if they exist.
4. Work out what kind of product this is (website, mobile app or other), find where the real product can be captured, and test one capture.
5. Check the video tools and the voice options you can use (connector, API key or a free local voice).
6. Ask me the kickoff questions you can't answer yourself — in one message, with a suggested answer for each — including characters, voice, how much you should do on your own, and my credit budget.
Then reply "done" and ask which video to make first.
```

**In Codex or another tool without slash commands,** delete the first line and start with: *"Use the product-focus-videos skill."*

**The kickoff questions it will ask** (only the ones it can't answer from your repo):

| # | Question | Example answer |
|---|---|---|
| 1 | Who's the video for, and what should they do after watching? | "Salon owners; try the free plan" |
| 2 | Where will it be posted, how long, and in what language? | "Instagram, 30 s, English" |
| 3 | What should it look and feel like? | "Our brand colours, calm and premium" |
| 4 | Whose voice? (founders, one of the starter voices, a character, or none) | "sarah" |
| 5 | **Who's on screen:** nobody, your cartoon avatar, a character, you on camera, or an AI creator? | "My cartoon avatar from my photo" |
| 6 | **What kind of product is it, and where do the real screens come from?** (the live link and repo, a test login, the Simulator, or your phone recordings: [section 6](#6--what-to-give-it-a-website-a-mobile-app-or-something-else)) | "An iPhone app; use the Simulator, I'll record the Screen Time shield on my phone" |
| 7 | **How much should it do on its own?** Full auto, show me the script first, or ask at every step | "Show me the script first" |
| 8 | **Credit budget** for paid voices | "Up to 2,000 ElevenLabs credits a month" |

The format you pick adds a few questions of its own. For a reel, for example: which reel style or format, a one-off or a series, the CTA keyword, and which accounts post it (Creator or Business). For a reel from a link: who presents, how many versions, and which real screens it needs.

---

## 6 · What to give it: a website, a mobile app, or something else

Every video shows your **real** product. What you need to give depends on what your product is. Claude works out which kind it is from your folder or link, and asks only for what's missing.

### 🌐 A website or web app

**You give:**

1. the link to the live site;
2. the GitHub repo link (or open Claude in the repo's folder);
3. any reels you like, as links (optional);
4. a test login, if the pages you want to show are behind sign-in.

**Claude does the rest:** reads the repo and the site for your name, colours, fonts, logo and what's live today; picks the voices and the reel format itself (and tells you why, so you can change them); records your real site with Playwright (the live site, or your local dev server); writes, builds, checks and sends you v1.

```
/product-focus-videos
My product is a website: [live link], repo: [GitHub link]. Reels I like: [links, or "none"]. Make an Instagram reel for [who it's for]. Pick the voice and format yourself and tell me why.
```

### 📱 A mobile app (iPhone or Android)

Claude offers **two ways to get your real screens**, and recommends one:

| | Route A · Claude drives the Simulator | Route B · You record your phone |
|---|---|---|
| **You give** | The app's repo, on a Mac with Xcode (iPhone) or Android Studio (Android) | 10–30 s screen recordings of the flows Claude lists for you |
| **Claude does** | Builds the app, opens the Simulator or emulator, taps through each flow and records it, with a clean status bar | Cuts your clips, crops the status bar, checks every frame for private details |
| **Best for** | The app's own screens; no work for you | Anything the Simulator can't show: Screen Time shields, notifications from other apps, the camera, widgets, purchases. Also when the app doesn't build on this computer |
| **How to record** | Nothing to do | iPhone: Control Centre → Screen Recording. Android: Quick Settings → Screen record. Turn on Do Not Disturb first |

Many reels use both: the Simulator for the app's screens, your phone for the moments only a real phone can show. Claude tells you which shots need your phone.

```
/product-focus-videos
My product is a mobile app: repo [link or this folder], App Store / Play link [link]. Make an Instagram reel. Tell me which screens you can record in the Simulator and which ones I should record on my phone.
```

### 🧩 Something else

| Your product | What you give | Where the real screens come from |
|---|---|---|
| **Desktop app** | The repo or the installed app, a test account | A recording of the app window |
| **Command-line tool** | The repo and the install command | A real terminal session, recorded |
| **Physical product or service** | Photos and videos you own, your website | Your own footage (Claude never generates the product) |
| **Only an idea or a Figma file** | The idea or the file | No app screens yet: Claude offers a founder reel about what you're building, or waits for a build. Figma frames are shown only as designs, never as a working app |

Every case, step by step: [`PRODUCT-TYPES.md`](skills/product-focus-videos/references/shared/PRODUCT-TYPES.md).

---

## 7 · Make a reel from a link

Paste a link to any Instagram reel, TikTok or YouTube Short. Claude copies **how it's made** (the hook, the beats, the pace, the cuts, the kind of ending), never **what's in it** (the creator's footage, words, music or look).

```
/product-focus-replicate
Make this reel for my product: [link]
```

**What happens, step by step:**

1. **It asks a few questions** (one message, with a suggested answer for each): which product, which real screens it needs and whether you have recordings, who presents (your mascot, your cartoon avatar, you, or text only, and whether you want two versions), which voice, which accounts will post it and whether they're Creator or Business accounts, anything a reel must never promise, and your credit budget.
2. **It fetches the reel privately.** It asks before downloading. If Instagram blocks the download, it asks you to save the reel (Share → Download) and drop the file in. The download is deleted when your reel is done.
3. **It transcribes it** with word timings. Music-only reels are flagged, because their transcripts are unreliable.
4. **It breaks it down frame by frame:** the first frame, the hook at 0.2 s, 1 s and 2.2 s, a contact sheet, the number of cuts, the loudness, and whether music sits under the voice. It writes one row: format, hook, music and audio, visuals, transitions and pace, middle, CTA, and why it works. It names the format from [ten proven formats](skills/product-focus-videos/references/shared/REEL-FORMATS.md).
5. **It writes your version:** the same length and beats, every line new and about your product, every shot your real product. Three hook options (scored, if you have a hook scorer such as `ig-reel` installed). Every claim checked as true today.
6. **It shows you the plan** (the breakdown, a beat table, the voices, the screens, the cost) and **builds only after your yes**.
7. **It builds and checks it:** voice, captions from the voice's word timings, your real screens, your presenter, music and sounds, 1080×1920 at −14 LUFS. Then it watches its own video and fixes what it finds.
8. **You get** the MP4 and a `POST.md`: caption, cover, which account posts it, collab, time slot, and whether to add a song in Instagram's audio picker. Claude never posts.

**Several links?** Use `/product-focus-research` to rank them and turn them into a playbook, then make them one at a time.

```
/product-focus-research
Here are [N] reels from my niche: [links]. Break each one down, tell me which formats work, and give me a list of reels to make for [product], cheapest and strongest first.
```

---

## 8 · Your private product kit

A kit is one folder for one product that holds everything a new chat needs to keep making your reels the same way: what the product is, your voice and tone, your mascot and avatar, your voices, your accounts, the reels you've made and the ones next, your research, and a map of where every video and recording is on your computer. It's also a skill, so one command starts the next reel.

```
/product-focus-kit
Set up a private reel kit for [product]. My finished reels are in [folder], my screen recordings in [folder], my mascot in [folder]. Make it a private GitHub repo too.
```

**What it makes** (a private folder, never in this public repo):

```
<product>-reels/
├── SKILL.md            /<product>-reels starts the next reel
├── START-HERE.md       read first: the product, rules, cast, where everything is, how to make the next reel
├── STARTER-PROMPT.md   paste into any new chat
├── brain/              brand brain, voice, cast, accounts, style lock, decision log, open items
├── reels/              REELS-LOG.md (done, scheduled, next) and a POST.md per reel
├── research/           playbook, breakdowns, reference links
├── assets/ASSETS.md    where every video, recording, mascot and avatar file lives on your computer
└── media/              your heavy files (git-ignored: they stay on your computer)
```

**Videos, recordings and voice audio stay on your computer.** The private repo holds the text, and small images (mascot stills, avatar poses) only if you say yes. After every reel, Claude updates the log, the asset map and the decision log.

---

## 9 · How a video gets made, step by step

These pictures are frames from the video at the top of this page.

| | |
|---|---|
| ![Run one command](media/steps/2-install.jpg) | **1 · Install.** One command installs the skills into Claude Code and Codex. |
| ![Answer a few questions](media/steps/3-questions.jpg) | **2 · Questions.** Claude asks what it can't find out itself, once, in one message, with a suggested answer for each. |
| ![Claude builds it](media/steps/4-build.jpg) | **3 · Build.** It captures your real product, writes a timed script, generates the voice, composes the music and renders every frame in code. |
| ![It checks its own work](media/steps/5-checks.jpg) | **4 · Self-review.** It checks its own video (loudness, no still moments longer than 3 s, the transcript matches the script, no banned words, only the real product), fixes what it finds, and repeats up to 3 times before you see it. |
| ![You approve, it becomes your style](media/steps/6-approve-and-lock.jpg) | **5 · Your notes, then lock.** You say what to change; you get v2, v3… each with a one-line changelog. When you say "approved", the exact style goes into `video-brain/STYLE-LOCK.md`, and every later video in that format matches it. |

**What happens behind the scenes:**

```
your words ──► brand brain + kickoff answers ──► brief / script sheet
                                                    │
   real product captures (Playwright) ◄─────────────┤
   voice (ElevenLabs, or a free local voice) ◄──────┤
   music + sound effects composed in code ◄─────────┤
                                                    ▼
          HTML page with window.render(t) ──► frames (Playwright) ──► ffmpeg mix at −14 LUFS ──► MP4
                                                    │
                    check.sh: loudness · still stretches · frame sheet · transcript · banned words
                                                    │
                          you: notes ──► v2, v3 … ──► "approved" ──► STYLE-LOCK.md
```

**What it never does without asking:** post anything, commit to git, spend more credits than your budget, download files, or show features that aren't live.

---

## 10 · Prompts for every kind of video

Fill in the brackets, or leave them out and Claude will ask. All of these are also in [START-PROMPT.md](START-PROMPT.md).

**📱 Instagram reel / Short / TikTok**

```
/product-focus-reel
Make an Instagram reel for [product] aimed at [who]. Style: [character skit / real customer moment / founder talking head / faceless explainer / numbered list — or suggest one]. Idea: [one line, or "suggest three"]. Language: [ ]. CTA: [Comment WORD / follow / link].
Ask me anything the brain, cast and style lock don't answer, then build it, self-review it, and send me v1.
```

**🎬 Product video**

```
/product-focus-product-video
Make a [30 / 60 / 90] s product video for [product] showing [feature or flow], with [customer type] as the hero. Sizes: [16:9 + 9:16]. Voice: [narrator name / founder / character / none]. End card: [URL or QR].
Only the real product on screen. Ask what's missing, then build, self-review and send me v1.
```

**📈 Investor video**

```
/product-focus-pitch
Make an investor video for [product]: [a 75–90 s cold-email cut / a full 2–4 min film]. Founders: [names and roles], raw takes in [folder] (or write us a shot list). Numbers we can show, with sources: [ ]. Ask: [show it or not].
Founders open it, hook in 30 s, close on "Let's talk". Ask what's missing, then build it.
```

**💼 LinkedIn / X founder video**

```
/product-focus-linkedin-x
Make a founder video for LinkedIn and X about [story or lesson] — [Day N of our series / a one-off]. Footage: [folder], or write us a shot list and we'll record it. Write the post text too.
```

**✂️ Edit raw founder footage**

```
/product-focus-founder-edit
Edit the raw footage in [folder] into [a 60 s founders reel / a LinkedIn episode / an insert for the investor video]. Keep: [lines]. Cut: [anything]. Transcribe everything first and show me the chosen lines before cutting.
```

**🧠 Plan first**

```
/product-focus-strategy
Plan a [reel series / content month / launch] for [product] aimed at [who]. Give me 3 series ideas, 3 hooks each, and a full script sheet for the best episode. Nothing rendered yet.
```

**🔁 Notes, approval and changing the style**

```
v[N] notes: [what's wrong, in your words]. Fix these, self-review again, and send v[N+1] with a one-line changelog.
```

```
Approved. Lock this as the pattern for [format/series] in video-brain/STYLE-LOCK.md and use it for every future [format] video.
```

```
Change the lock: [value] → [new value], because [reason]. Apply it from the next video on.
```

**🔁 Make a reel like one you saw (from a link)**

```
/product-focus-replicate
Make this reel for [product]: [link]. Presenter: [my mascot / my cartoon avatar / me / text only / two versions]. Voice: [name, or "pick one"]. Ask me your questions, then show me the breakdown and the beat table before you build.
```

**🔎 Study a niche and plan reels**

```
/product-focus-research
Find what's working for [kind of product] on Instagram. Start from these accounts or reels: [handles or links]. Break down the top [10 / 50], and give me a playbook of reels for [product], cheapest and strongest first.
```

**🗂️ Set up a private kit for a product**

```
/product-focus-kit
Set up a private reel kit for [product] in [folder]. My reels are in [folder], recordings in [folder], mascot in [folder]. Make it a private GitHub repo: [yes / no].
```

**👀 Learn from a video without remaking it**

```
Analyse this video for structure, pacing and sound only — not its footage, music or look: the hook, the beat sheet with timestamps, cuts a minute, the music level, every sound effect, the voice and the CTA. Tell me the one or two techniques worth using for [product], write the brief, and wait for my OK. Keep the analysis private and delete any download afterwards.
```

### Make a slideshow or carousel

Slideshows are the photo posts people swipe through on TikTok and Instagram. You need no camera, no voice and no editing. Claude made this one about this repo, with its real screens:

![Six slides made with product-focus-slideshow: "I make product videos by typing", say what you want, answer its questions, pick a voice, let it check itself, free and open source](media/slideshow/slideshow.jpg)

**How to make yours:**

1. **Paste the prompt** in Claude Code or Codex, in your product's folder:

   ```
   /product-focus-slideshow
   Make a slideshow about [topic] for [who], for [TikTok / Instagram / both]. It's posted by [me / the product's account]. Use these real screens: [folder, or "capture them"]. Last slide: [search our name / follow / comment WORD]. Ask me your questions first, show me the looks to pick from, then the slides. Save them to a folder I can post from my phone.
   ```
2. **Say yes to the download,** the first time. Claude uses [open-slideshow](https://github.com/appeeky/open-slideshow), a free tool by Appeeky (MIT). It needs Node 20 or newer and about 110 MB, and runs on your own computer with no account.
3. **Pick a look.** Claude shows all 10 in one picture and uses your brand's colours.
4. **Check the slides.** Claude writes them, adds your real screens, and checks that the words fit. Say what to change.
5. **Post it.** You get a folder with the pictures and the caption. Send them to your phone, add a sound in the app, and post.

**Want Claude to post it for you?** It can post or schedule through your own [Appeeky](https://appeeky.com) or [Postiz](https://postiz.com) account. Those are separate services that receive your pictures and caption, and they may charge. Claude shows you the slides, the caption, the account and the time, and posts only after you say yes to that slideshow. Your key stays in your computer's environment; never paste it in the chat.

**Want it as a Reel or Short too?** Ask for the video. It's a 9:16 MP4 with no sound, so add a sound in the app, or ask Claude for a voice and music.

The file behind the slides above: [`media/slideshow/deck.yaml`](media/slideshow/deck.yaml).

---

## 11 · Characters and mascots

Characters are optional. Claude asks about them in the kickoff, and again the first time a video could use one.

**Claude asks:** "Do you already have characters or a mascot? If not, do you want one?"

| Your answer | What happens |
|---|---|
| **"Yes, we have them"** | Share the files (images, layered art, a 3D model, a link) or describe them. Claude checks the art, writes one cast entry per character, auditions 2–3 voices for each, and makes a 10–15 s **screen test**. Your characters are never redrawn |
| **"No characters"** | None are added. Videos use the product, a narrator, the founders or text |
| **"Create one for us"** | Claude asks 4 quick questions (what kind: person, animal, object, robot…; its job; personality in three words; who it's for). Then it **designs an original character in code**: a layered drawing with blinking eyes and lip-sync mouths, in your colours. You get **three different designs** to pick from, then three poses, a voice audition and a screen test |
| **"Not sure"** | Claude suggests three ideas that fit your product, or "none", and you pick |
| **"Use an image generator"** | Only if you have one connected and ask for it. Claude locks one reference sheet first, then checks every image matches it |

**After that:**

- Nothing is used until you approve the screen test.
- Approved characters are saved in `video-brain/CAST.md` and `video-brain/cast/<name>/`, and look and sound the same in every video.
- **Add one later** with `/product-focus-cast`:

  ```
  /product-focus-cast
  Add a character for [product]: [name], a [kind] who is the [sceptic / believer / guide / narrator]. Art is in [folder] — or create one for us. Audition 2–3 voices within [budget], then make a 10–15 s screen test with the rest of the cast and the real product.
  ```

- **Several products, each with its own mascots?** Each product's folder has its own `video-brain/CAST.md`, so they never mix. With more than one product, start each request with its name: "For [product B], …".

**Edge cases it already handles:**

- **The size of the cast:**
  - a single mascot;
  - three or more characters, with at most two talking at once.
- **The kind of character:**
  - a silent mascot (no invented voice);
  - a 3D mascot (the approved model only, never redrawn; stills for approval before a full render; see `CAST.md`, "3D mascots");
  - only a logo, which becomes a mascot made from its shapes;
  - one flat image, animated as a cut-out with a matched blink and mouth;
  - a sketch or photo of a toy, used as the brief.
- **Changes over time:**
  - a character joining mid-series, introduced on screen;
  - retiring a character (kept on record, never deleted).
- **Voices and languages:**
  - several languages;
  - a voice that's unavailable (it asks you, and never swaps silently);
  - a cloned voice (only your own, with consent).
- **Things it refuses or limits:**
  - a famous or another brand's character: it says no and offers an original one;
  - a cartoon of a real person: only with their consent;
  - kids as the audience: nothing scary and no pressure to buy;
  - sensitive topics: no jokes.

### Your own cartoon avatar (from one photo)

**Full step-by-step guide, with every prompt and example images: [AVATAR-AND-LIP-SYNC.md](AVATAR-AND-LIP-SYNC.md).** In short:

1. **Claude asks first:** whose face (yours, or someone who said yes), where the art comes from, the outfit, your on-screen handle, the voice and the video.
2. **You make the pose sheet** where it's free for you: Claude writes the exact prompt, you upload your photo to ChatGPT, Gemini or Canva and paste it. You get 8 poses on a magenta background (one finger up, pointing, thinking, shocked, waving, phone, thumbs up, wink). Already have an image API connected (for example Higgsfield)? Claude can do it there, after telling you the cost. No photo? Claude draws an original character in code.
3. **A talking strip for every pose:** first one "mouth reference" (one pose drawn 3 times: closed, open, "oh"), then one message per pose with that pose and the reference attached. Only the mouth changes, so every pose can talk with mouths drawn on that exact pose.
4. **Claude does the rest:** cuts the poses (`avatar_cut.py`), turns each strip into a talking pose with blinks (`talk_pose.py`), builds the lip-sync track from the voice (Rhubarb + `mouth_track.py`), puts the avatar in the reel (`talking-avatar.js`) with a pose per beat, motion effects and sound, checks the pace, and shows you stills before the full render.
5. **New outfit later?** Send a new sheet and new strips; the same reel re-renders with them.

```
/product-focus-avatar
Turn me into a talking cartoon presenter for [product]. Ask me your questions first. Give me the prompts one at a time: the 8-pose sheet (outfit: [a plain t-shirt in our colour]), then the mouth reference, then one talking strip per pose; I'll make them in [ChatGPT / Gemini / Canva] and save them. Then make every pose talk, lip-sync my lines in the [voice] voice, add blinks, and make a 40–50 s animated explainer reel: the payoff on frame 1, open loops, "Comment [WORD]" at the end. Show me 6 stills before the full render.
```

### UGC videos

Three ways, and Claude asks which: **your cartoon avatar** (free), **an AI creator** through a connected image and video API such as Higgsfield (cost shown first; your key stays in an environment variable and is never printed), or **you on camera** with a shot list it edits. It writes 40 hooks and picks the best. The person on screen shows the product; **it's never a fake customer review**.

```
/product-focus-ugc
Make a UGC-style video for [product] for [audience]. Ask me your questions first: which way (my cartoon avatar, an AI creator through my [provider] key, or me on camera), the hook, the voice and the budget. Write 40 hooks and pick the best 5. Keep it a demo, never a testimonial.
```

---

## 12 · Voices (listen here)

There are **37 ready voices: 20 open source and 17 from ElevenLabs**. You can also use your own voice. Claude makes every line for you.

| | 🟢 Open source (20) | 🔵 ElevenLabs (17) | 🎙️ Your own voice |
|---|---|---|---|
| **Cost** | Free, no limit | Credits from your ElevenLabs plan | Free |
| **Account** | None | Your own ElevenLabs account | None |
| **Runs on** | Your computer, offline after setup | ElevenLabs' servers | Your computer |
| **Videos for a business** | ✅ Yes (Apache 2.0) | Paid plan only | ✅ Yes, if it's you or someone who agreed |
| **Best at** | Free drafts and finished videos | The most natural, emotional reads | Sounding like you |
| **How to spot it** | File starts with `local-` | Any other file in `voices/` | Your recording |
| **Say to Claude** | "Use granite" | "Use bismil" | "Use my own voice" |

**▶︎ [Play all 37 voices on one page](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/listen.html)**, with filters for open source, ElevenLabs, Indian, American, women and men. The ▶︎ links below also play in your browser.

### Free local voices (no account, no credits)

🟢 **Twenty open-source voices** built on [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M). Each one is an original blend of Kokoro's own voicepacks, tuned for one job. All of them read the same reel hook. A lower pitch is a deeper voice:

| Voice | Listen | Sounds like | Good for | Pitch |
|---|---|---|---|---|
| **granite** | [▶︎ local-granite.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-granite.mp3) | Deep, firm male hook voice (American) | Bold reel hooks (deepest) | 110 Hz |
| **harbor** | [▶︎ local-harbor.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-harbor.mp3) | Deep, warm male narrator (American) | Deep narration, faceless reels, launch videos | 118 Hz |
| **flint** | [▶︎ local-flint.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-flint.mp3) | Punchy male hook voice (American) | Fast, punchy reel hooks | 123 Hz |
| **sprint** | [▶︎ local-sprint.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-sprint.mp3) | Young, energetic male (American) | Reels and Shorts with energy | 124 Hz |
| **porter** | [▶︎ local-porter.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-porter.mp3) | Natural, conversational male (American) | Conversational explainers | 129 Hz |
| **sable** | [▶︎ local-sable.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-sable.mp3) | Smooth, calm male (American) | Calm product videos | 163 Hz |
| **marigold** | [▶︎ local-marigold.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-marigold.mp3) | Bright, warm female (American) | Friendly product videos | 193 Hz |
| **juniper** | [▶︎ local-juniper.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-juniper.mp3) | Mature, reassuring female (American) | Trustworthy product films, investor videos | 172 Hz |
| **zinnia** | [▶︎ local-zinnia.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-zinnia.mp3) | Energetic female (American) | Upbeat reels and promos | 184 Hz |
| **tarang** | [▶︎ local-tarang.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-tarang.mp3) | Indian English male narrator (English text, Indian timbre) | Indian English narration | 126 Hz |
| **tarang-hi** | [▶︎ local-tarang-hi.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-tarang-hi.mp3) | Hindi / Hinglish male narrator (Hindi G2P, write Hindi in Devanagari) | Hindi and Hinglish lines | 123 Hz |
| **saanjh** | [▶︎ local-saanjh.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-saanjh.mp3) | Indian English / Hinglish female (bright, friendly) | Indian English and Hinglish reels | 198 Hz |
| **rang** | [▶︎ local-rang.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-rang.mp3) | Charismatic creator, male (Indian English) | Creator reels with personality | 154 Hz |
| **toofan** | [▶︎ local-toofan.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-toofan.mp3) | Punchy male (Indian English and Hindi) | Punchy reels, Hindi and Hinglish skits | 154 Hz |
| **megh** | [▶︎ local-megh.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-megh.mp3) | Warm baritone, male (Indian English) | Cinematic narration, trailers | 157 Hz |
| **dhuan** | [▶︎ local-dhuan.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-dhuan.mp3) | Husky documentary male (Indian English) | Documentary narration | 178 Hz |
| **nadi** | [▶︎ local-nadi.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-nadi.mp3) | Calm narrator, male (Indian English) | Calm narration, investor videos | 158 Hz |
| **sutra** | [▶︎ local-sutra.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-sutra.mp3) | Clear teacher, male (Indian English) | Step-by-step explainers | 157 Hz |
| **shikhar** | [▶︎ local-shikhar.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-shikhar.mp3) | Confident tech voice, male (Indian English) | Tech, AI and launch videos | 167 Hz |
| **kesar** | [▶︎ local-kesar.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/local-kesar.mp3) | Energetic female (Indian English) | Reels and energetic promos | 232 Hz |

🎧 **[All twenty, one after another](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/all-local-voices.mp3)** · recipes and licence: [local-voices/README.md](local-voices/README.md)

**Hindi and Hinglish:** use `tarang-hi`, `saanjh`, `rang`, `toofan`, `dhuan` or `sutra`, and write Hindi in Devanagari.

**The easy way:** tell Claude "Use a free local voice" or name one. It asks before it downloads anything.

**By hand** (Python 3.10 to 3.12 and ffmpeg; about 1 GB, plus a 330 MB model the first time):

```bash
git clone --depth 1 https://github.com/sunainuxdesigner-web/product-focus-videos
cd product-focus-videos/local-voices
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python say.py --list
.venv/bin/python say.py "I typed one line, and Claude made all of it." granite hook.mp3
```

### Make a new voice, or use your own

| You want | Do this | Training needed? |
|---|---|---|
| **A new voice nobody else has** | Copy a recipe in `local-voices/voices/`, change the mix, speed and pitch, and listen. [How to blend](local-voices/README.md#make-your-own-voice-by-blending-no-recording-no-training) | No |
| **Videos in your own voice** | Record 10 to 30 seconds of yourself and run `say_clone.py`. [How to use your own voice](local-voices/clone/README.md) | No |

Only clone your own voice, or the voice of someone who clearly agreed. Never clone an ElevenLabs voice, a creator or a celebrity.

### ElevenLabs voices (your own account)

🔵 **Seventeen starter voices.** Connect ElevenLabs to Claude (its connector, or an `ELEVENLABS_API_KEY`), then name a voice. The free plan is non-commercial and asks for attribution, so use a paid plan for business videos.

| Voice | Listen | Sounds like | Good for |
|---|---|---|---|
| **ameya** | [▶︎ ameya.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/ameya.mp3) | Female, Indian English, energetic | Reels and promos |
| **aryan** | [▶︎ aryan.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/aryan.mp3) | Male, Indian English, clear teacher | Step-by-step explainers, Hinglish |
| **deepak** | [▶︎ deepak.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/deepak.mp3) | Male, Indian English, confident | Tech, AI and launch videos |
| **mayur** | [▶︎ mayur.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/mayur.mp3) | Male, Indian English, calm | Calm narration, investor videos |
| **bella** | [▶︎ bella.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/bella.mp3) | Female, American, bright and warm | Friendly product videos |
| **sarah** | [▶︎ sarah.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/sarah.mp3) | Female, American, mature and reassuring | Trustworthy product films |

**Eleven more voices, all reading the same reel hook,** so you can compare them (lower pitch = deeper):

| Voice | Listen | Sounds like | Pitch |
|---|---|---|---|
| **bismil** | [▶︎ bismil.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/bismil.mp3) | Male, Indian English, charismatic creator | 159 Hz |
| **brian** | [▶︎ brian.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/brian.mp3) | Male, American, deep and warm | 117 Hz |
| **adam** | [▶︎ adam.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/adam.mp3) | Male, American, deep and firm | 112 Hz |
| **ian** | [▶︎ ian.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/ian.mp3) | Male, American, deep and punchy | 121 Hz |
| **liam** | [▶︎ liam.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/liam.mp3) | Male, American, young and energetic | 125 Hz |
| **chris** | [▶︎ chris.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/chris.mp3) | Male, American, natural, down-to-earth | 131 Hz |
| **eric** | [▶︎ eric.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/eric.mp3) | Male, American, smooth | 163 Hz |
| **nikhil** | [▶︎ nikhil.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/nikhil.mp3) | Male, Indian English, warm baritone | 162 Hz |
| **akshay** | [▶︎ akshay.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/akshay.mp3) | Male, Indian English, deep and calm | 127 Hz |
| **bunty** | [▶︎ bunty.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/bunty.mp3) | Male, Indian English and Hindi, punchy | 152 Hz |
| **lokesh** | [▶︎ lokesh.mp3](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/lokesh.mp3) | Male, Indian English, husky | 205 Hz |

🎧 **[The first six, one after another](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/all-six.mp3)** · 🎧 **[The eleven hook voices, one after another](https://sunainuxdesigner-web.github.io/product-focus-videos/voices/all-hook-voices.mp3)** · voice IDs and setup: [voices/README.md](voices/README.md)

### Switching and costs

**To switch voices,** just say so: "Use mayur for this one" or "use granite". Claude regenerates the lines and re-mixes.

**Where the voice comes from:**

- **ElevenLabs:** through its Claude connector or an `ELEVENLABS_API_KEY`. The free plan gives 10,000 credits a month; about 13 credits make one second of speech, so a 30 s reel costs roughly 400. Claude tells you the cost first and stays inside your budget.
- **The open-source voices:** free, on your own computer, through `local-voices/say.py`.
- **Your own voice:** a recording you read yourself, or your voice cloned on your own computer with `local-voices/clone/`.

---

## 13 · Slash commands: which one for which video

| You want | Claude Code | Codex / other tools (say this) |
|---|---|---|
| Not sure, or start here | `/product-focus-videos` | "Use the product-focus-videos skill …" |
| Ideas, hooks, scripts, a series | `/product-focus-strategy` | "Use product-focus-strategy …" |
| Reel, Short, TikTok | `/product-focus-reel` | "Use product-focus-reel …" |
| A reel like one I paste a link to | `/product-focus-replicate` | "Use product-focus-replicate …" |
| What works in my niche, and a plan of reels | `/product-focus-research` | "Use product-focus-research …" |
| A private kit for my product (so every chat remembers it) | `/product-focus-kit` | "Use product-focus-kit …" |
| Product or launch video | `/product-focus-product-video` | "Use product-focus-product-video …" |
| Investor video | `/product-focus-pitch` | "Use product-focus-pitch …" |
| LinkedIn / X founder video | `/product-focus-linkedin-x` | "Use product-focus-linkedin-x …" |
| Edit raw founder footage | `/product-focus-founder-edit` | "Use product-focus-founder-edit …" |
| Add, create or change a character | `/product-focus-cast` | "Use product-focus-cast …" |
| Make me a cartoon presenter from my photo | `/product-focus-avatar` | "Use product-focus-avatar …" |
| A UGC or creator-style video | `/product-focus-ugc` | "Use product-focus-ugc …" |
| A TikTok slideshow or Instagram carousel | `/product-focus-slideshow` | "Use product-focus-slideshow …" |

**You don't have to remember these.** `/product-focus-videos` picks the right one for you. Even without a slash command, Claude Code loads the right skill on its own when you ask for a video.

---

## 14 · Which AI tools it works with, and skills that help

| Tool | How |
|---|---|
| **Claude Code** (terminal, desktop app, IDE) | Installed to `~/.claude/skills`; use the slash commands |
| **Codex** | Installed to `~/.codex/skills`; say "Use the product-focus-… skill" |
| **Other Agent Skills tools** | Installed to `~/.agents/skills` |
| **claude.ai, ChatGPT, Gemini** (chat only, no skills) | Upload [`PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`](PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md) and paste the prompt from [START-PROMPT.md](START-PROMPT.md) §6. A chat can plan and script; rendering needs a tool that can run commands |

**Optional helpers** (used only if you have them):

- **ElevenLabs connector or API key:** voices.
- **Playwright:** product captures and frames.
- **Whisper:** transcripts of reference reels and checks of your own.
- **yt-dlp:** fetching a reel from a link.
- **Motion and design skills:** `animate`, `choreograph`, `stageshow`, `impeccable` and more.

**Other people's skills that work well with this pack** (install them from their own repos; this pack links to them and doesn't copy them):

| Skills | What for | Repo |
|---|---|---|
| `ig-viral`, `ig-reel`, `ig-caption`, `ig-human`, `ig-audit` and more | Finding viral reels, scoring hooks, captions without AI-sounding words, reading your numbers | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) |
| `viral-outliers` | Outlier research from your signed-in browser | [w-avw/instagram-viral-reels-research-claude-skill](https://github.com/w-avw/instagram-viral-reels-research-claude-skill) |
| `instagram-reel-to-script` | Transcript, on-screen text and beat sheet from a saved reel | [social-media-skills/instagram-reel-to-script](https://github.com/social-media-skills/instagram-reel-to-script) |
| `ios-simulator-skill` | Building and driving an iPhone app in the Simulator (route A) | [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) |
| `video`, `social`, `launch`, `aso`, `copywriting` | Choosing a video approach, social posts, launches, store listings | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |
| open-slideshow | The tool behind `product-focus-slideshow`: draws, checks, and can post slideshows | [appeeky/open-slideshow](https://github.com/appeeky/open-slideshow) |
| `remotion-*` | Building videos in Remotion instead of the HTML pipeline | [remotion-dev/skills](https://github.com/remotion-dev/skills) |

[`SKILL-MAP.md`](skills/product-focus-videos/references/shared/SKILL-MAP.md) says what each skill is for and when not to use it.

Claude does all the work with its own tools; there are no extra agents to set up.

---

## 15 · What you need on your computer

| For | You need | Check |
|---|---|---|
| Making video | **ffmpeg** with `loudnorm` | `ffmpeg -filters \| grep loudnorm` |
| Drawing frames and capturing the product | **Node 18+**, **Playwright** and Chrome or Chromium | `npx playwright --version` |
| Music, sound effects and checks | **Python 3** with `numpy`, `scipy`, `soundfile` | `python3 -c "import numpy, scipy, soundfile"` |
| Transcripts (reference reels and checks) | **Whisper**: `faster-whisper`, or `mlx_whisper` on Apple Silicon | `python3 -c "import faster_whisper"` |
| A reel from a link | **yt-dlp** | `yt-dlp --version` |
| Talking avatars | **Rhubarb Lip Sync** | `rhubarb --version` |
| Recording an iPhone app (route A) | A Mac with **Xcode** | `xcrun simctl list devices` |
| Recording an Android app (route A) | **Android Studio** (emulator and `adb`) | `adb version` |
| A 3D mascot (only if you have one) | **Blender** | `blender --version` |
| Voices | ElevenLabs (the free plan works, but it's non-commercial), or the free local voices (`local-voices/`, Python 3.10–3.12), or your own voice | |

The installer checks all of this and prints the exact install command for anything missing.

---

## 16 · What's in this repo, and the tests

```
product-focus-videos/
├── README.md                          you are here
├── START-PROMPT.md                    every prompt, ready to copy
├── install.sh                         the one-command installer
├── AGENTS.md                          notes for AI tools working on this repo
├── PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md everything in one file, for chat-only AIs
├── AVATAR-AND-LIP-SYNC.md             the talking-avatar guide: every prompt, every step, fixes
├── skills/                            the 14 skills (this is what gets installed)
├── voices/                            17 ElevenLabs and 20 open-source samples (local-*), listen.html
├── local-voices/                      the 20 open-source voices: recipes, say.py, and clone/ for your own voice
├── tests/                             run.sh (the tests) and scenarios.tsv (every edge case and where it's handled)
├── .github/workflows/tests.yml        runs the tests on every push
├── media/
│   ├── video/                         the 83 s launch video at the top in 16:9 and 9:16, the preview GIFs, captions, narration, notes and source
│   ├── intro-reel/                    the first avatar reel (47 s, the worked example in AVATAR-AND-LIP-SYNC.md), its GIF, narration, captions, the poses, the talking mouths and the source
│   ├── slideshow/                     the slideshow shown in section 10, and the file it was made from
│   ├── avatar-guide/                  the guide's example images: pose sheet, mouth reference, all 8 talking strips, a mouth check
│   └── steps/                         still frames used in this README
└── LICENSE                            MIT (local-voices/ is Apache 2.0)
```

**The installer copies only `skills/`.** The voices, local voices and media stay on GitHub, so the install stays small. For the free local voices, clone the repo (or ask Claude to fetch just `local-voices/`).

**The tests.** From the repo folder, run:

```bash
bash tests/run.sh
```

They check that every skill loads (its name and description), every skill ships the same guides, every guide, template and tool a skill mentions exists, the tools compile, the installer installs and uninstalls all 14 skills, the README and prompts cover every skill, every edge case in `tests/scenarios.tsv` is handled in a guide, and no key or oversized file is in the repo. They run on GitHub on every push.

---

## 17 · Rules it always follows

1. **Only the real product.** Screens are captured from your running app or rendered from its own code, never mocked up. Features that aren't live are never shown as working.
2. **No "demo", "sample", "example" or "illustration" labels** on screen, and never the word "pitch".
3. **A hook at frame 0:** the first word is spoken at 0.0 s, and the picture is never still for more than 3 s.
4. **Sound is part of the story:** composed music, sound effects that mark something on screen, and a final mix at −14 LUFS.
5. **Characters are clearly characters,** never fake customers or fake reviews.
6. **Your approval sets the style:** approved videos are locked in `STYLE-LOCK.md` and followed every time.
7. **Never posts, commits, downloads or spends credits** beyond what you said. Only the slideshow skill can post, through your own account, after you say yes to that exact slideshow.
8. **A reel from a link copies the structure, never the creative:** no footage, words, music or look from the original. Downloads stay private and are deleted.
9. **No promises you can't keep:** no "new reel every day" unless you said you'll post every day. Named songs are added in Instagram's audio picker when you post, never baked into the file.

---

## 18 · When things aren't simple (edge cases)

Claude follows [`EDGE-CASES.md`](skills/product-focus-videos/references/shared/EDGE-CASES.md). The most common:

| Situation | What it does |
|---|---|
| You only have an idea or a Figma file | Says a product video needs the real product, and offers an honest founder reel about what you're building. Figma frames only as designs |
| The app is still in development | Shows only what runs today (a dev or TestFlight build). Build-in-public reels fit best |
| Your web app needs a login | Asks for a test account. You sign in once in the browser; it never types your password |
| A live site but no repo, or a repo but no live site | Captures the live site, or runs the repo locally. If it won't run, asks for a recording |
| Android as well as iPhone | Asks which platform the reel is for and records that one |
| No reference reel | Picks a proven format for your product and says why |
| The Instagram link won't download | Asks you to save it (Share → Download) or screen-record it. Never asks for your Instagram password |
| A TikTok or YouTube Shorts link | Works the same way |
| The reference uses a song | Never copies it. Composed music in the file, or you add a song in Instagram's audio picker when posting |
| No ElevenLabs, or credits run out | Offers a free local voice, your own voice, or text and music. Says the cost before spending |
| Not in English | Asks the voice and caption languages (they can differ) and checks one line with you first |
| No avatar or mascot yet | Offers none, your cartoon avatar from one photo, an original mascot, or you on camera |
| 9:16, 1:1, 4:5, 16:9 or an App Store preview | Renders to the right size and safe zone; App Store previews use Apple's sizes and only footage from the app |
| Private details in a recording | Crops or cuts them, or asks for a new recording. Never paints over the app |
| A render fails halfway | Re-renders only the missing frames, then mixes again |
| A reel would render 3D or make a voice again | Reuses the clip or take from the asset library and makes only what's missing. A 3D reel goes from about an hour to a few minutes |
| First install, nothing set up | The installer lists what's missing and the command for each; nothing is installed without you |

---

## 19 · Questions and problems

| Problem | Fix |
|---|---|
| `/product-focus-videos` isn't found | Restart Claude Code after installing. Check `ls ~/.claude/skills` shows the 14 folders, or re-run the installer |
| "ffmpeg not found" / "no loudnorm" | Install ffmpeg (`brew install ffmpeg` on Mac, `sudo apt install ffmpeg` on Linux) |
| Playwright can't find a browser | `npx playwright install chromium` |
| A voice isn't in my ElevenLabs account | Add it from the ElevenLabs Voice Library, or say "use the closest voice I have" |
| I don't want to pay for voices | Say "use a free local voice" (or name one, like `granite`) or "no voice, text and music only" |
| I have two products | Make a kit for each (`/product-focus-kit`); each gets its own folder, cast, voices and command |
| A reel link won't download | Save the reel in Instagram (Share → Download) or screen-record it, and give Claude the file |
| My account can't use trending songs | Business accounts only get Instagram's royalty-free library. Switch to a Creator account, or use the composed music |
| A new chat doesn't know my product | Make a kit once (`/product-focus-kit`), then start every chat with `/<product>-reels` or the kit's starter prompt |
| I want to change an approved style | "Change the lock: [value] → [new value]" |
| I want it to stop and ask me more | In the kickoff, choose "ask at every step", or say it any time |

**License:** the code, skills and docs are MIT (see [LICENSE](LICENSE)). **Not covered by MIT:**

- **The author's face and cartoon avatar: no reuse.** The author's face, cartoon avatar and likeness are not licensed for reuse. This covers every image, pose, talking strip, mouth and look in `media/intro-reel/avatar/` and `media/avatar-guide/`, and the videos and GIFs that show the avatar. They are included only so you can see how the method works. All rights are reserved: do not copy, edit, retrain on, animate, or publish them, and do not use the avatar or the author's likeness in your own videos or present it as yours. Make your own avatar from your own photo, with the prompts in AVATAR-AND-LIP-SYNC.md.
- **Voice audio:** `voices/`, the narrations and the videos' voice tracks were generated with [ElevenLabs](https://elevenlabs.io) and follow ElevenLabs' terms. Make your own lines with your own account.
