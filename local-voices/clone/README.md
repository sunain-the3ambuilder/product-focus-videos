# Use your own voice

Record yourself once, and Claude can voice every video in your voice. It's free and runs on your own computer with
[Chatterbox](https://github.com/resemble-ai/chatterbox) (MIT). No voice is included here: you bring your own.

**You don't train a model.** Chatterbox listens to your recording each time it speaks, so there is nothing to wait for:
better recording in, better voice out.

## Whose voice you may use

| ✅ Fine | ❌ Never |
|---|---|
| Your own voice | A voice from ElevenLabs or any other voice service, even from audio you generated or paid for |
| Someone who clearly said yes to this use (keep their message) | A celebrity, a creator, a customer or a stranger |
| | Anything that pretends to be a real person, fraud, political or sexual content |

The script asks for `--voice-owner` every time, and Chatterbox puts an inaudible watermark in every line.

## 1 · Record

- **10 to 30 seconds**, one person, no music, a quiet room with soft things in it. A phone is fine, a hand's width away.
- **Talk the way you want the videos to sound.** An energetic recording gives an energetic voice.
- **Use the language you'll make videos in.** Not sure what to say? Describe your product to a friend.
- Save it as `my-voices/me.wav` in this folder (`.m4a` and `.mp3` work too). Git ignores `my-voices/`, so it stays private.

## 2 · Set up (once)

Python 3.10 to 3.12 and ffmpeg, on Apple Silicon, Linux or Windows (not Intel Macs). It needs its own environment, because
its PyTorch version differs from the other local voices. The model is about 3 GB and downloads the first time you run it.

```bash
cd local-voices/clone
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## 3 · Speak

```bash
.venv/bin/python say_clone.py my-voices/me.wav "I built this for people like us." line1.wav --voice-owner me
.venv/bin/python say_clone.py my-voices/me.wav "आज ही ट्राई करो।" line2.wav --lang hi --voice-owner me
```

Write Hindi in Devanagari. It speaks 23 languages (`--lang en`, `hi`, `es`, `fr`, `de`, `ar`, `ja` and more).

| It sounds… | Change |
|---|---|
| Flat | `--emotion 0.7`, or record again with more energy |
| Rushed | `--pace 0.3` |
| Not like you | A cleaner recording, with no echo or music |
| With made-up words at the end | Make the line again, or cut after the last word. Short lines do this most |

Keep each line under about 15 seconds. Without a graphics card, one line can take a few minutes.

**With Claude,** say: "Use my own voice. My recording is `my-voices/me.wav`, and it's me." Claude makes one line first for you to approve.

## Real training (fine-tuning)

You don't need it for videos. Training a model on your voice takes a lot of clean speech, a strong graphics card and
machine-learning experience, and this pack doesn't include it.
