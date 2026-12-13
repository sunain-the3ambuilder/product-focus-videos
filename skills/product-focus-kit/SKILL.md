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
