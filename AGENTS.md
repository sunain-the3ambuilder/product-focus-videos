# Product Focus Videos: notes for AI agents

This repository is a pack of 14 Agent Skills for making videos about a product: Instagram reels (including remaking a reel from a link), niche research, a private reel kit per product, LinkedIn and X videos, investor videos, product videos, founder edits, cartoon avatars made from your own photo, UGC videos, and TikTok slideshows and Instagram carousels. The product on screen is always the real one.

- **The skills** are in `skills/`. Each has a `SKILL.md` and a `references/` folder.
- **Start with `skills/product-focus-videos/SKILL.md`.** It asks the kickoff questions and routes every request to the right format playbook in `references/formats/`. Every format follows `references/shared/WORKFLOW.md` (ask → build → self-review → founder rounds → `video-brain/STYLE-LOCK.md`), and characters come from the product's `video-brain/CAST.md` (`references/shared/CAST.md`).
- **Installing** means running `./install.sh`. It copies the fourteen folders into `~/.claude/skills`, `~/.codex/skills` and `~/.agents/skills`, whichever exist, or into a project with `--project DIR`.
- **Talking avatars:** `skills/product-focus-avatar/SKILL.md`; the step-by-step guide for people, with every image-AI prompt, is `AVATAR-AND-LIP-SYNC.md`. The avatar tools are in `references/shared/tools/` (`avatar_cut.py`, `pose_canvas.py`, `talk_pose.py`, `talk_strip.py`, `mouth_track.py`, `avatar_data.py`, `talking-avatar.js`).
- **A reel link:** `skills/product-focus-replicate/SKILL.md`. **Research:** `skills/product-focus-research/SKILL.md`. **A private kit per product:** `skills/product-focus-kit/SKILL.md` (templates in `references/templates/kit/`).
- **Slideshows and carousels:** `skills/product-focus-slideshow/SKILL.md`. It runs [open-slideshow](https://github.com/appeeky/open-slideshow) (MIT) at a pinned version; when you raise the version, read its changes and re-test first.
- **By kind of product** (website, mobile app, desktop, CLI, physical): `references/shared/PRODUCT-TYPES.md`. **When things aren't simple:** `references/shared/EDGE-CASES.md`.
- **If your tool can't load skills,** read `PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md`. It holds everything in one file.

**Rules that always apply** (from `references/shared/RULES.md`):

- Show only the real product.
- Never use "demo", "sample", "preview", "example" or "illustration" wording, and never put "pitch" on screen.
- Ask the founder about every blank in the brand brain instead of guessing.
- Never post, and don't commit unless asked. (Only `product-focus-slideshow` can post, after a clear yes to that exact slideshow.)
- Ask before downloads and before spending voice credits.
- Keep private data private.
- Always ask a few questions before making anything, and follow the answers.
- Avatars only of people who agreed; UGC is a demo, never a fake testimonial; never print an API key.

**Editing this repo:**

- Keep `name:` in each SKILL.md equal to its folder name.
- Keep descriptions under 1024 characters.
- Run `bash tests/run.sh` before every commit; add a line to `tests/scenarios.tsv` for every new edge case.
- Never add other creators' reels, breakdowns or handles, or any product's private reels, to this repo.
- After changing any shared file, keep every skill's `references/shared/` copy identical.
