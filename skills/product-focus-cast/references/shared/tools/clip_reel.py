#!/usr/bin/env python3
"""Assemble a vertical video from saved library clips in minutes, with no 3D render.

    python clip_reel.py reel.json

Each shot puts a saved clip (a folder of PNG frames, an animated WebP or GIF, or one image)
over a background (a saved plate or a still), loops it, and adds the motion that used to be
rendered in 3D: a slow push-in (zoom), a talk-bob that follows the voice, and a pop on entry.
Text and captions go on top. Frames go straight into ffmpeg (no PNG files) in parallel parts,
then the parts are joined and the audio is muxed.

reel.json:
{
  "size": [1080, 1920], "fps": 30, "duration": 20.6, "out": "out/reel.mp4",
  "audio": "work/mix.wav",            # optional: muxed, and drives "bob"
  "workers": 4,                       # parallel parts (default: CPU count, at most 8)
  "font": "/path/Bold.ttf",           # optional; else a common bold font on the computer
  "shots": [
    {"t0": 0, "t1": 3.9, "bg": "lib/plate/wide.png", "bg_blur": 0, "bg_dim": 1.0,
     "clip": "lib/mascot-clip/wide-phone", "clip_fps": 12,
     "x": 540, "y": 1180, "height": 1250,  # clip centre and height on screen
     "zoom": [1.0, 1.08], "bob": 14, "pop": 0.25}
  ],
  "text": [
    {"t0": 0, "t1": 3.9, "y": 200, "size": 80, "style": "shadow",
     "lines": [["My own app", "#ffffff"], ["blocked me at 1 AM.", "#FFD84D"]]},
    {"t0": 5.4, "t1": 6.4, "y": 1440, "size": 54, "style": "pill", "lines": [["Excuse me?", "#ffffff"]]}
  ]
}
"""
import json, math, os, subprocess, sys, tempfile, time, wave
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
         "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "C:/Windows/Fonts/arialbd.ttf"]

SPEC = None
CACHE = {}


def color(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def font(size):
    k = ("font", size)
    if k not in CACHE:
        path = SPEC.get("font") or next((f for f in FONTS if os.path.exists(f)), None)
        CACHE[k] = ImageFont.truetype(path, size) if path else ImageFont.load_default()
    return CACHE[k]


def clip_frames(src, height):
    """Load a clip once and scale every frame once (not once per output frame)."""
    k = ("clip", src, height)
    if k in CACHE:
        return CACHE[k]
    p = Path(src)
    if p.is_dir():
        frames = [Image.open(f).convert("RGBA") for f in sorted(p.glob("*.png"))]
    else:
        im = Image.open(p)
        frames = []
        for i in range(getattr(im, "n_frames", 1)):
            im.seek(i)
            frames.append(im.convert("RGBA"))
    if not frames:
        sys.exit(f"no frames in {src}")
    out = []
    for f in frames:
        w = round(f.width * height / f.height)
        out.append(f.resize((w, height), Image.LANCZOS))
    CACHE[k] = out
    return out


def background(shot):
    W, H = SPEC["size"]
    k = ("bg", shot.get("bg"), shot.get("bg_blur", 0), shot.get("bg_dim", 1.0), shot.get("bg_color"))
    if k in CACHE:
        return CACHE[k]
    if shot.get("bg"):
        im = Image.open(shot["bg"]).convert("RGB")
        s = max(W / im.width, H / im.height)
        im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H))
        if shot.get("bg_blur"):
            im = im.filter(ImageFilter.GaussianBlur(shot["bg_blur"]))
        if shot.get("bg_dim", 1.0) != 1.0:
            im = Image.eval(im, lambda v, d=shot["bg_dim"]: int(v * d))
    else:
        im = Image.new("RGB", (W, H), color(shot.get("bg_color", "#0b0d14")))
    CACHE[k] = im
    return im


def envelope():
    """Voice loudness, 0..1, sampled at the video frame rate."""
    if "env" in CACHE:
        return CACHE["env"]
    env = None
    a = SPEC.get("audio")
    if a and a.endswith(".wav") and os.path.exists(a):
        w = wave.open(a)
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if ch > 1:
            x = x.reshape(-1, ch).mean(1)
        hop = sr / SPEC["fps"]
        n = int(len(x) / hop) + 1
        env = np.zeros(n)
        for i in range(n):
            s = x[int(max(0, i * hop - 0.06 * sr)):int(i * hop + 0.06 * sr)]
            env[i] = min(1.0, float(np.sqrt((s ** 2).mean())) * 7) if len(s) else 0
    CACHE["env"] = env
    return env


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def draw_text(im, item):
    d = ImageDraw.Draw(im, "RGBA")
    f = font(item.get("size", 60))
    W = im.width
    y = item.get("y", 200)
    for txt, col in item["lines"]:
        tw = d.textlength(txt, font=f)
        asc, desc = f.getmetrics()
        x = (W - tw) / 2
        if item.get("style") == "pill":
            d.rounded_rectangle((x - 30, y - 16, x + tw + 30, y + asc + desc + 16), 26, fill=(0, 0, 0, 150))
        else:
            for dx, dy in ((0, 5), (2, 5), (-2, 5)):
                d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
        d.text((x, y), txt, font=f, fill=color(col))
        y += asc + desc + item.get("gap", 12)


def frame(i):
    W, H = SPEC["size"]
    fps = SPEC["fps"]
    t = i / fps
    shot = next((s for s in SPEC["shots"] if s["t0"] <= t < s["t1"]), SPEC["shots"][-1])
    im = background(shot).copy()
    k = t - shot["t0"]
    if shot.get("clip"):
        fr = clip_frames(shot["clip"], int(shot.get("height", H * 0.6)))
        n = int(k * shot.get("clip_fps", 12))
        c = fr[n % len(fr)] if shot.get("loop", True) else fr[min(n, len(fr) - 1)]
        x, y = shot.get("x", W // 2), shot.get("y", H // 2)
        env = envelope()
        bob = shot.get("bob", 0) * (env[min(i, len(env) - 1)] if env is not None else 0)
        pop = shot.get("pop", 0)
        if pop and k < pop:
            s = 0.85 + 0.15 * ease(k / pop)
            c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))), Image.BILINEAR)
        im.paste(c, (int(x - c.width / 2), int(y - c.height / 2 - bob)), c)
    z0, z1 = shot.get("zoom", [1.0, 1.0])
    if z0 != 1.0 or z1 != 1.0:
        z = z0 + (z1 - z0) * k / max(0.01, shot["t1"] - shot["t0"])
        cw, ch = W / z, H / z
        im = im.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    for item in SPEC.get("text", []):
        if item["t0"] <= t < item["t1"]:
            draw_text(im, item)
    return im.tobytes()


def part(args):
    spec, a, b, out = args
    global SPEC
    SPEC = spec
    W, H = spec["size"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(spec["fps"]), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                          "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(frame(i))
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on part {out}")
    return out


def main():
    global SPEC
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    t_start = time.time()
    SPEC = json.loads(Path(sys.argv[1]).read_text())
    SPEC.setdefault("size", [1080, 1920])
    SPEC.setdefault("fps", 30)
    N = int(round(SPEC["duration"] * SPEC["fps"]))
    workers = int(SPEC.get("workers") or min(8, os.cpu_count() or 2))
    out = Path(SPEC["out"])
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        bounds = [round(N * k / workers) for k in range(workers + 1)]
        jobs = [(SPEC, bounds[k], bounds[k + 1], f"{tmp}/p{k:02d}.mp4") for k in range(workers) if bounds[k] < bounds[k + 1]]
        with Pool(len(jobs)) as pool:
            parts = pool.map(part, jobs)
        lst = Path(tmp) / "parts.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst)]
        if SPEC.get("audio"):
            cmd += ["-i", SPEC["audio"], "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"]
        cmd += ["-c:v", "copy", "-movflags", "+faststart", str(out)]
        subprocess.run(cmd, check=True)
    print(f"{out}: {N} frames in {time.time() - t_start:.1f} s with {len(jobs)} parts")


if __name__ == "__main__":
    main()
