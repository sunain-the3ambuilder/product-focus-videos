"""Local voices for Product Focus Videos: Kokoro-82M voicepacks blended by recipe.

Each voice is a recipe in voices/<name>.json: a weighted mix of Kokoro's own voicepacks, a speed
and a language. The blend is a weighted average of the voicepacks' style tensors, computed on the
fly from the pinned Kokoro release, so the repo ships no model weights and no binary files.
"""
import json, pathlib, re, subprocess, tempfile
import numpy as np
import soundfile as sf
import torch
from huggingface_hub import hf_hub_download

HERE = pathlib.Path(__file__).resolve().parent
VOICES = HERE / "voices"
REPO = "hexgrad/Kokoro-82M"
REVISION = "f3ff3571791e39611d31c381e3a41a3af07b4987"  # the Kokoro release these recipes were tuned on
SR = 24000
_pipes = {}


def list_voices():
    return sorted(p.stem for p in VOICES.glob("*.json"))


def load_recipe(name):
    path = VOICES / f"{name}.json"
    if not path.exists():
        raise SystemExit(f"unknown voice {name!r}; choose from: {', '.join(list_voices())}")
    return json.loads(path.read_text())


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
