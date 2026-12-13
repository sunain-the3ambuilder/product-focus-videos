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
