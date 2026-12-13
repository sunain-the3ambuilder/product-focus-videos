#!/usr/bin/env python3
"""Say a line in one of the local voices (free, runs on your computer).

  python say.py --list
  python say.py "I typed one line, and Claude made all of it." granite hook.mp3
  python say.py "A slower take." harbor take2.wav --speed 0.9
  python say.py --save-pt granite granite.pt     # the blended voicepack, for other Kokoro tools

.wav is written directly; .mp3 and other formats need ffmpeg. The first run downloads
Kokoro-82M (about 330 MB) from Hugging Face.
"""
import argparse, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("text", nargs="?")
ap.add_argument("voice", nargs="?")
ap.add_argument("out", nargs="?")
ap.add_argument("--speed", type=float, help="override the voice's speed (1.0 = normal)")
ap.add_argument("--list", action="store_true", help="list the voices and exit")
ap.add_argument("--save-pt", nargs=2, metavar=("VOICE", "OUT"), help="write a voice's blended .pt voicepack")
a = ap.parse_args()

if a.list:  # no model needed
    for p in sorted((HERE / "voices").glob("*.json")):
        r = json.loads(p.read_text())
        print(f"{r['name']:10s} {r.get('pitch_hz', ''):>4} Hz  {r['role']}")
    sys.exit()

from voicelib import synth, write, save_pack, load_recipe

if a.save_pt:
    load_recipe(a.save_pt[0])
    print(save_pack(*a.save_pt))
    sys.exit()
if not (a.text and a.voice and a.out):
    ap.error("need: text voice out (or --list)")
load_recipe(a.voice)
print(write(synth(a.text, a.voice, a.speed), a.out))
