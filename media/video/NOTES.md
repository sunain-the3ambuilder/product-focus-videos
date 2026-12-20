# Launch video (16:9 and 9:16): notes and sources

**What it is:** the introduction video for Product Focus Videos, in the hook and style of the Instagram intro reel (`../intro-reel/`). It explains what the 14 skills make and how to use them in three steps. Updated on 20 December 2026: shorter, a new step one, and a reel that loops.

**Files**
- `product-focus-videos-launch.mp4` (1920×1080, 72 s) is the wide video. It ends on a card with The 3AM Builder logo.
- `product-focus-videos-launch-mobile.mp4` is a smaller copy for WhatsApp.
- `product-focus-videos-reel.mp4` (1080×1920, 74 s) is for Reels, Shorts and TikTok. It ends with "Comment Focus", and its last frame matches its first, so the replay carries straight on.
- `launch-video.srt` and `reel.srt` hold the captions, which are also burned in.
- `narration.mp3` is the reel's voice.
- `source/` holds the page for both shapes (`film.html`; for 9:16, render it with `W=1080 H=1920 QUERY=9x16`), the data (`data.js`: poses, mouth track and word timings), `timeline.py` and `score.py`, four real slides in `slides/` and frames from earlier videos in `thumbs/`.

**Voice:** Bismil (ElevenLabs, eleven_v4). The original narration was kept and three lines were replaced, joined in at the pauses. `timeline.py` maps the old times to the new ones, so voice, lips, captions, pictures and sound all read one clock. The mouth track comes from Rhubarb with loudness (`mouth_track.py`).

**Script (reel)**
> Claude made this entire video. I didn't edit a single frame. Wild, right? Stay, I'll show you exactly how, and how you can do it too. It's called Product Focus Videos: fourteen Claude skills that make videos about your product. Reels, product launches, investor videos, LinkedIn videos, and even a talking cartoon of you, like me. And now, slideshows too. TikTok slides and Instagram carousels, with your real screens, ready to post. Here's how to use it. Step one: get the skills, and connect them to Claude. Step two: ask for a video. Type slash product focus videos, and say what you want. It reads your app, captures the real screens, and asks you a few questions first. Step three: it builds everything. The script, the voice, the music, every frame in code, and it lip-syncs your cartoon on every syllable. Then it checks its own work: loudness, pace, and that only your real product is on screen. You give notes, it fixes them. Approve it once, and every next video keeps your style. It works with Claude Code, Codex, and other agent tools. Comment Focus, and I'll send you the link and the step-by-step guide. Because, remember…

The wide video stops after "other agent tools."

**Where the things on screen come from**

| On screen | Source |
|---|---|
| The list of 14 skills | The real folder names in `skills/` |
| The typed requests | The real slash commands of the installed skills |
| `slides/` | The slideshow made with `product-focus-slideshow` (`../slideshow/`) |
| `thumbs/` | Frames of `../intro-reel/intro-reel.mp4` and an earlier 16:9 film |
| check.sh numbers | The real check of the intro reel v4: −14.4 LUFS, peak −1.8, no still moment over 1 s |
| v1, v2, v3 notes | Real founder notes from making the intro reel |
| The presenter | The author's own avatar poses (`../intro-reel/avatar/talk/`), driven by this video's mouth track |

**Rights:** the author's face, avatar and likeness are not licensed for reuse (see `../../LICENSE`, EXCLUSIONS). The voice audio is under ElevenLabs' terms.
