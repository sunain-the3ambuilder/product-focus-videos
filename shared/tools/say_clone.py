#!/usr/bin/env python3
"""Say a line in your own voice, from one short recording of you (Chatterbox, MIT; free, runs on your computer).

  python say_clone.py my-voices/me.wav "I built this for people like us." out.wav --voice-owner me
  python say_clone.py my-voices/me.wav "आज ही ट्राई करो।" out.wav --lang hi --voice-owner me
  python say_clone.py my-voices/asha.wav "Hello!" out.wav --voice-owner "Asha, said yes on 20 Dec 2026"

--voice-owner is required: say whose voice it is. Clone only yourself, or someone who clearly agreed. Never clone
a celebrity, a stranger, or a voice from ElevenLabs or any other voice service, even from audio you paid for.
There is no training step: the recording is read each time. The model (about 3 GB) downloads on the first run.
Chatterbox adds an inaudible watermark to every line.
"""
import argparse, pathlib, subprocess, sys, tempfile

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("recording", help="10 to 30 seconds of one person talking, no music")
ap.add_argument("text")
ap.add_argument("out", help="a .wav file")
ap.add_argument("--voice-owner", required=True, help='"me", or the name of the person who agreed')
ap.add_argument("--lang", default="en", help="en, hi, es, fr, de, ar, ja ... (23 languages; default en)")
ap.add_argument("--emotion", type=float, default=0.5, help="0.3 calm, 0.5 normal, 0.7 lively")
ap.add_argument("--pace", type=float, default=0.5, help="lower is slower and steadier (try 0.3 with a lively voice)")
a = ap.parse_args()

if not a.voice_owner.strip():
    sys.exit("--voice-owner is empty: say whose voice this is.")
rec = pathlib.Path(a.recording)
if not rec.is_file():
    sys.exit(f"No such recording: {rec}")
if pathlib.Path(a.out).suffix.lower() != ".wav":
    sys.exit("The output must be a .wav file.")

with tempfile.TemporaryDirectory() as tmp:
    ref = pathlib.Path(tmp) / "ref.wav"  # any format ffmpeg can read becomes a clean mono wav
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(rec), "-vn", "-ac", "1", "-ar", "24000", str(ref)], check=True)
    seconds = (ref.stat().st_size - 44) / 48000
    if seconds < 6:
        sys.exit(f"The recording is {seconds:.1f} s long. Use 10 to 30 seconds.")

    import torch, torchaudio
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
    model = ChatterboxMultilingualTTS.from_pretrained(device=device)
    wav = model.generate(a.text, language_id=a.lang, audio_prompt_path=str(ref), exaggeration=a.emotion, cfg_weight=a.pace)
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    torchaudio.save(a.out, wav, model.sr)
print(a.out)
