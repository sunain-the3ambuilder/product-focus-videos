#!/usr/bin/env python3
"""Say a line in one of the local voices (free, runs on your computer).

  python say.py --list
  python say.py "I typed one line, and Claude made all of it." granite hook.mp3
  python say.py "A slower take." harbor take2.wav --speed 0.9
  python say.py --save-pt granite granite.pt     # the blended voicepack, for other Kokoro tools

.wav is written directly; .mp3 and other formats need ffmpeg. The first run downloads
Kokoro-82M (about 330 MB) from Hugging Face.
"""
import argparse, json, pathlib, re, subprocess, sys, tempfile

RECIPES = json.loads(r"""
{
"dhuan": {"name": "dhuan", "role": "Husky documentary male (Indian English)", "lang_code": "h", "speed": 0.87, "gap_s": 0.4, "pitch_semitones": 2.0, "tilt_db": 6.0, "mix": {"hm_omega": 0.5, "hf_alpha": 0.3, "am_eric": 0.2}, "pitch_hz": 178},
"flint": {"name": "flint", "role": "Punchy male hook voice (American)", "lang_code": "a", "speed": 1.08, "mix": {"am_fenrir": 0.5, "am_puck": 0.3, "am_michael": 0.15, "am_onyx": 0.05}, "pitch_hz": 123},
"granite": {"name": "granite", "role": "Deep, firm male hook voice (American)", "lang_code": "a", "speed": 1.0, "mix": {"am_onyx": 0.35, "am_michael": 0.4, "am_fenrir": 0.25}, "pitch_hz": 110},
"harbor": {"name": "harbor", "role": "Deep, warm male narrator (American)", "lang_code": "a", "speed": 0.95, "mix": {"am_michael": 0.6, "am_adam": 0.25, "am_echo": 0.15}, "pitch_hz": 118},
"juniper": {"name": "juniper", "role": "Mature, reassuring female (American)", "lang_code": "a", "speed": 0.95, "mix": {"af_sarah": 0.5, "af_kore": 0.3, "af_heart": 0.2}, "pitch_hz": 172},
"kesar": {"name": "kesar", "role": "Energetic female (Indian English)", "lang_code": "b", "speed": 0.85, "gap_s": 0.1, "pitch_semitones": 2.0, "tilt_db": 6.0, "compress": true, "mix": {"hf_alpha": 0.5, "af_bella": 0.5}, "pitch_hz": 232},
"marigold": {"name": "marigold", "role": "Bright, warm female (American)", "lang_code": "a", "speed": 1.03, "mix": {"af_heart": 0.5, "af_bella": 0.3, "af_aoede": 0.2}, "pitch_hz": 193},
"megh": {"name": "megh", "role": "Warm baritone, male (Indian English)", "lang_code": "b", "speed": 0.93, "gap_s": 0.1, "pitch_semitones": 2.0, "tilt_db": 4.0, "mix": {"hm_psi": 0.5, "bm_george": 0.5}, "pitch_hz": 157},
"nadi": {"name": "nadi", "role": "Calm narrator, male (Indian English)", "lang_code": "b", "speed": 0.83, "gap_s": 0.4, "pitch_semitones": 2.0, "tilt_db": 6.0, "mix": {"hm_omega": 0.6, "am_eric": 0.4}, "pitch_hz": 158},
"porter": {"name": "porter", "role": "Natural, conversational male (American)", "lang_code": "a", "speed": 1.0, "mix": {"am_adam": 0.45, "am_fenrir": 0.35, "am_liam": 0.2}, "pitch_hz": 129},
"rang": {"name": "rang", "role": "Charismatic creator, male (Indian English)", "lang_code": "h", "speed": 0.85, "gap_s": 0.4, "pitch_semitones": 2.0, "tilt_db": 6.0, "mix": {"hm_psi": 0.5, "am_eric": 0.3, "hm_omega": 0.2}, "pitch_hz": 154},
"saanjh": {"name": "saanjh", "role": "Indian English / Hinglish female (bright, friendly)", "lang_code": "h", "speed": 1.0, "mix": {"hf_alpha": 0.6, "hf_beta": 0.4}, "pitch_hz": 198},
"sable": {"name": "sable", "role": "Smooth, calm male (American)", "lang_code": "a", "speed": 0.95, "pitch_semitones": 1.4, "mix": {"am_eric": 0.8, "am_fenrir": 0.2}, "pitch_hz": 163},
"shikhar": {"name": "shikhar", "role": "Confident tech voice, male (Indian English)", "lang_code": "b", "speed": 0.97, "gap_s": 0.3, "pitch_semitones": 1.56, "tilt_db": 4.0, "mix": {"hm_psi": 0.7, "hf_alpha": 0.3}, "pitch_hz": 167},
"sprint": {"name": "sprint", "role": "Young, energetic male (American)", "lang_code": "a", "speed": 1.1, "mix": {"am_liam": 0.6, "am_fenrir": 0.25, "am_puck": 0.15}, "pitch_hz": 124},
"sutra": {"name": "sutra", "role": "Clear teacher, male (Indian English)", "lang_code": "h", "speed": 0.92, "gap_s": 0.2, "pitch_semitones": 1.55, "tilt_db": 6.0, "compress": true, "mix": {"hm_psi": 0.7, "hf_beta": 0.3}, "pitch_hz": 157},
"tarang-hi": {"name": "tarang-hi", "role": "Hindi / Hinglish male narrator (Hindi G2P, write Hindi in Devanagari)", "lang_code": "h", "speed": 0.95, "mix": {"hm_omega": 0.6, "hm_psi": 0.4}, "pitch_hz": 123},
"tarang": {"name": "tarang", "role": "Indian English male narrator (English text, Indian timbre)", "lang_code": "a", "speed": 0.95, "mix": {"hm_omega": 0.6, "hm_psi": 0.4}, "pitch_hz": 126},
"toofan": {"name": "toofan", "role": "Punchy male (Indian English and Hindi)", "lang_code": "h", "speed": 0.92, "gap_s": 0.5, "pitch_semitones": 1.78, "tilt_db": 6.0, "mix": {"hm_omega": 0.5, "am_eric": 0.5}, "pitch_hz": 154},
"zinnia": {"name": "zinnia", "role": "Energetic female (American)", "lang_code": "a", "speed": 1.12, "mix": {"af_bella": 0.45, "af_nova": 0.35, "af_heart": 0.2}, "pitch_hz": 184}
}
""")


def load_recipe(name):
    """A voice from the list above, or the path of your own recipe file."""
    if name in RECIPES:
        return RECIPES[name]
    if name.endswith(".json") and pathlib.Path(name).is_file():
        return json.loads(pathlib.Path(name).read_text())
    raise SystemExit(f"unknown voice {name!r}; choose from: {', '.join(RECIPES)}")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("text", nargs="?")
ap.add_argument("voice", nargs="?")
ap.add_argument("out", nargs="?")
ap.add_argument("--speed", type=float, help="override the voice's speed (1.0 = normal)")
ap.add_argument("--list", action="store_true", help="list the voices and exit")
ap.add_argument("--recipe", metavar="VOICE", help="print a voice's recipe, to start your own")
ap.add_argument("--save-pt", nargs=2, metavar=("VOICE", "OUT"), help="write a voice's blended .pt voicepack")
a = ap.parse_args()

if a.list:  # no model needed
    for r in RECIPES.values():
        print(f"{r['name']:10s} {r.get('pitch_hz', ''):>4} Hz  {r['role']}")
    sys.exit()

if a.recipe:
    print(json.dumps(load_recipe(a.recipe), indent=2, ensure_ascii=False))
    sys.exit()

try:
    import kokoro, misaki
    import numpy as np
    import soundfile as sf
    import torch
    from huggingface_hub import hf_hub_download
except ImportError as e:
    sys.exit(f"say.py: {e.name} is not installed. The local voices need a one-time setup: see SOUND.md, Setup. Ask the user before installing.")

REPO = "hexgrad/Kokoro-82M"
REVISION = "f3ff3571791e39611d31c381e3a41a3af07b4987"  # the Kokoro release these recipes were tuned on
SR = 24000
_pipes = {}


def base_pack(kokoro_voice):
    path = hf_hub_download(REPO, f"voices/{kokoro_voice}.pt", revision=REVISION)
    return torch.load(path, weights_only=True)


def blend(mix):
    """mix: {kokoro_voice: weight}. Weights are normalised to sum to 1."""
    total = sum(mix.values())
    return sum(base_pack(v) * (w / total) for v, w in mix.items())


def save_pack(name, out):
    """Write a voice's blended voicepack as a .pt file (for tools that want one)."""
    torch.save(blend(load_recipe(name)["mix"]), out)
    return out


def _pipeline(lang_code):
    from kokoro import KModel, KPipeline
    if lang_code not in _pipes:
        model = next(iter(_pipes.values())).model if _pipes else KModel(repo_id=REPO).eval()
        _pipes[lang_code] = KPipeline(lang_code=lang_code, repo_id=REPO, model=model)
    return _pipes[lang_code]


def _ffmpeg(audio, chain):
    out = subprocess.run(
        ["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
         "-af", chain, "-f", "f32le", "-ar", str(SR), "-"],
        input=audio.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(out, dtype=np.float32)


def shift_pitch(audio, semitones):
    """Small pitch nudge that keeps duration (ffmpeg resample + time-stretch)."""
    if not semitones:
        return audio
    ratio = 2 ** (semitones / 12)
    return _ffmpeg(audio, f"asetrate={SR * ratio:.3f},aresample={SR},atempo={1 / ratio:.6f}")


def shape_tone(audio, tilt_db, compress):
    """Optional finish: tilt_db brightens (+) or darkens (-) the voice; compress evens out loud and quiet words."""
    chain = []
    if tilt_db:
        chain.append(f"treble=g={tilt_db}:f=3000")
    if compress:
        chain.append("acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=1.5")
    if not chain:
        return audio
    return _ffmpeg(audio, ",".join(chain + ["alimiter=limit=0.95:level=false"]))


def sentences(text):
    return [t for t in re.split(r"(?<=[.!?।…])\s+", text.strip()) if t]


def trim(audio, floor=0.01, pad=0.03):
    """Cut the silence at both ends, keeping a few milliseconds."""
    loud = np.flatnonzero(np.abs(audio) > floor * max(np.abs(audio).max(), 1e-6))
    if not len(loud):
        return audio
    n = int(pad * SR)
    return audio[max(0, loud[0] - n):loud[-1] + n]


def synth(text, voice, speed=None):
    """Return float32 audio at 24 kHz for text in the named voice."""
    r = load_recipe(voice)
    pack = blend(r["mix"])
    pipe = _pipeline(r["lang_code"])

    def say(t):
        return torch.cat([a for _, _, a in pipe(t, voice=pack, speed=speed or r.get("speed", 1.0)) if a is not None]).numpy()

    if "gap_s" in r:  # a fixed pause between sentences
        gap = np.zeros(int(r["gap_s"] * SR), np.float32)
        parts = [trim(say(t)) for t in sentences(text)]
        audio = np.concatenate([x for p in parts for x in (p, gap)][:-1])
    else:
        audio = say(text)
    return shape_tone(shift_pitch(audio, r.get("pitch_semitones", 0)), r.get("tilt_db", 0), r.get("compress", False))


def write(audio, out):
    """Write .wav directly; any other extension (.mp3, .m4a) goes through ffmpeg."""
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() == ".wav":
        sf.write(out, audio, SR)
        return out
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        sf.write(t.name, audio, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t.name, "-b:a", "192k", str(out)], check=True)
    return out


if a.save_pt:
    load_recipe(a.save_pt[0])
    print(save_pack(*a.save_pt))
    sys.exit()
if not (a.text and a.voice and a.out):
    ap.error("need: text voice out (or --list)")
load_recipe(a.voice)
print(write(synth(a.text, a.voice, a.speed), a.out))
