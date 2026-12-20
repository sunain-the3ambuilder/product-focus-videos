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

Free option: the pack's **local voices**: twenty original Kokoro-82M blends that run on the user's computer, with no account and no credits, and are fine for commercial use (Apache 2.0). They are listed in `voices.json` under `local`, with a role, pitch and sample for each (`voices/all-local-voices.mp3` plays them all). Pick by role: `granite` deep hook, `harbor` warm narrator, `flint` punchy hook, `sprint` young and energetic, `porter` conversational, `sable` smooth and calm, `marigold` bright female, `juniper` mature female, `zinnia` energetic female, `tarang` Indian English narrator, `tarang-hi` Hindi and Hinglish, `saanjh` Indian English female, `rang` Indian English creator, `toofan` punchy Indian English and Hindi, `megh` warm baritone, `dhuan` husky documentary, `nadi` calm narrator, `sutra` clear teacher, `shikhar` confident tech voice, `kesar` energetic Indian English female. Tell the user which voices are open source (free) and which are ElevenLabs (credits, paid plan for business) when you offer a choice; https://sunainuxdesigner-web.github.io/product-focus-videos/voices/listen.html plays them all.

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
