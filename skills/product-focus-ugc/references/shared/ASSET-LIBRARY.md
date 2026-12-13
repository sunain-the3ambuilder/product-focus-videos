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
