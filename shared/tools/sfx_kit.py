# A small, original SFX pack synthesised from scratch (nothing to license): whooshes, swishes, impacts, a bass drop,
# camera shutter, mouse click, pops, bell dings, a rising star chime, a cash-register "ka-ching", a glitch stutter,
# a record scratch, a riser and a heartbeat. Every function returns a stereo (N, 2) float array at SR.
# The first part is synth_kit.py, kept in this file so it runs on its own.
import sys
import numpy as np
from scipy.signal import butter, lfilter
import soundfile as sf

SR = 48000; DUR = 29.5; BPM = 128; BEAT = 60 / BPM; BAR = 4 * BEAT; S16 = BEAT / 4
N = int(SR * DUR); rng = np.random.default_rng(5)
mus = np.zeros(N); sfx = np.zeros(N)

def add(buf, at, sig, g=1.0):
    """Mix a sound into a buffer. Both can be mono (N,) or stereo (N, 2)."""
    i = int(at * SR)
    if not 0 <= i < len(buf): return
    sig = sig[: len(buf) - i]
    if buf.ndim == 1 and sig.ndim == 2: sig = sig.sum(1) / np.sqrt(2)   # stereo sound, mono buffer
    if buf.ndim == 2 and sig.ndim == 1: sig = sig[:, None]
    buf[i:i + len(sig)] += sig * g
def t_(d): return np.arange(int(d * SR)) / SR
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def filt(x, f, kind='low'): b, a = butter(2, np.clip(np.array(f) / (SR / 2), 1e-4, .999), kind); return lfilter(b, a, x)

def kick(g=1.0):
    t = t_(0.32); f = 45 + 140 * np.exp(-t * 32)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8.5); click = np.exp(-t * 400) * 0.6
    return np.tanh(2.2 * (s + click)) * g
def clap():
    t = t_(0.28); n = rng.standard_normal(len(t)); env = np.zeros(len(t))
    for o in (0, 0.01, 0.021): env += (t >= o) * np.exp(-np.maximum(t - o, 0) * (70 if o < 0.021 else 16))
    return filt(n, [1000, 3200], 'band') * env
def snare():
    t = t_(0.18); return (filt(rng.standard_normal(len(t)), [1500, 7000], 'band') * 0.8 + np.sin(2 * np.pi * 190 * t) * 0.5) * np.exp(-t * 26)
def hat(open_=False):
    t = t_(0.22 if open_ else 0.05); return filt(rng.standard_normal(len(t)), 7500, 'high') * np.exp(-t * (14 if open_ else 90))
def bass(f, d=BEAT / 2 * 0.9):
    t = t_(d); env = np.minimum(1, t / 0.004) * np.exp(-t * 6)
    s = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7))           # saw-ish
    return np.tanh(1.8 * filt(s, 900)) * env
def pluck(f, d=0.32):
    t = t_(d); env = np.minimum(1, t / 0.002) * np.exp(-t * 11)
    return (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 20) + 0.25 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 40)) * env
def stab(freqs, d=0.22):
    t = t_(d); env = np.minimum(1, t / 0.003) * np.exp(-t * 9)
    s = sum(sum(np.sin(2 * np.pi * f * k * t * (1 + 0.003 * j)) / k for k in range(1, 10)) for j, f in enumerate(freqs))
    return filt(s, 3200) * env
def bell(f, d=1.2):
    t = t_(d); env = np.minimum(1, t / 0.002) * np.exp(-t * 3.5)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 7) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 14)) * env
def noise_sweep(d, f0, f1, up=True):
    t = t_(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); k = 16; seg = len(t) // k
    for i in range(k):
        c = f0 * (f1 / f0) ** (i / (k - 1)); out[i * seg:(i + 1) * seg] = filt(n, [c * .6, min(c * 1.7, 22000)], 'band')[i * seg:(i + 1) * seg]
    env = (t / d) ** 2 if up else np.sin(np.pi * t / d) ** 2
    return out * env
def impact():
    t = t_(1.6); sub = np.sin(2 * np.pi * np.cumsum(60 * np.exp(-t * 2) + 30) / SR) * np.exp(-t * 2.5)
    crash = filt(rng.standard_normal(len(t)), 4000, 'high') * np.exp(-t * 3)
    return sub * 0.9 + crash * 0.35
def pop(f=700):
    t = t_(0.09); fr = f * (1 + 1.3 * np.exp(-t * 60)); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 45)

_impact, _pop = impact, pop      # the mono versions above; the stereo ones below replace the names

def st(x, pan=0.0):                                   # mono -> stereo with constant-power pan (-1 left … 1 right)
    a = (pan + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1)
def st_sweep(x, p0, p1):                              # pan that moves over the sound
    pan = np.linspace(p0, p1, len(x)); a = (pan + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1)
def _sweep(n, f0, f1, k=18):
    out = np.zeros(len(n)); seg = max(1, len(n) // k)
    for i in range(k):
        c = f0 * (f1 / f0) ** (i / (k - 1)); out[i * seg:(i + 1) * seg] = filt(n, [max(40, c * .55), min(c * 1.8, 22000)], 'band')[i * seg:(i + 1) * seg]
    return out

def whoosh(d=0.32, f0=6000, f1=500, p0=-0.8, p1=0.8):     # whip-pan transition
    t = t_(d); n = rng.standard_normal(len(t)); x = _sweep(n, f0, f1)
    env = np.minimum(1, t / (d * .35)) ** 2 * np.exp(-np.maximum(t - d * .35, 0) * 9)
    return st_sweep(x * env * 1.4, p0, p1)
def swish(d=0.16, p=0.0):                                 # small text pop
    t = t_(d); x = _sweep(rng.standard_normal(len(t)), 9000, 2500, 8); return st(x * np.sin(np.pi * t / d) ** 2, p)
def zoom_whoosh(d=0.45):                                  # zoom transition: rising then a soft thud
    t = t_(d); x = _sweep(rng.standard_normal(len(t)), 400, 7000) * (t / d) ** 2
    s = np.sin(2 * np.pi * np.cumsum(200 + 600 * (t / d) ** 2) / SR) * (t / d) ** 2 * .3
    return st(x + s)
def impact(g=1.0): return st(_impact() * g)
def thump(): t = t_(0.18); return st(np.sin(2 * np.pi * np.cumsum(45 + 90 * np.exp(-t * 40)) / SR) * np.exp(-t * 18))
def bass_drop(d=1.1):
    t = t_(d); f = 70 * (0.45 ** (t / d)); x = np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 2.2)
    return st(x + filt(rng.standard_normal(len(t)), 3000, 'high') * np.exp(-t * 6) * .25)
def shutter():
    t = t_(0.12); n = rng.standard_normal(len(t)); env = np.exp(-t * 120) + (t > .045) * np.exp(-np.maximum(t - .045, 0) * 90) * .8
    return st(filt(n, [1500, 7000], 'band') * env)
def click():
    t = t_(0.05); return st(filt(rng.standard_normal(len(t)), 2500, 'high') * np.exp(-t * 160) + np.sin(2 * np.pi * 1400 * t) * np.exp(-t * 90) * .6)
def pop(f=900, p=0.0): return st(_pop(f), p)
def ding(n=88, d=0.9, p=0.0): return st(bell(440 * 2 ** ((n - 69) / 12), d), p)
def chime_up(notes=(76, 79, 83, 86, 88), gap=0.09):       # five stars
    out = np.zeros((int((len(notes) * gap + 1.2) * SR), 2))
    for i, n in enumerate(notes):
        x = ding(n, 1.0, -0.6 + i * 0.3); j = int(i * gap * SR); out[j:j + len(x)] += x[: len(out) - j]
    return out
def kaching():
    out = np.zeros((int(1.4 * SR), 2)); t = t_(0.12)
    cha = filt(rng.standard_normal(len(t)), [3000, 9000], 'band') * np.exp(-t * 40); out[:len(t)] += st(cha) * .8
    for i, n in enumerate((96, 100, 103, 108)):
        x = ding(n, 1.1, (-1) ** i * .3) * .7; j = int((0.06 + i * .025) * SR); out[j:j + len(x)] += x[: len(out) - j]
    for k in range(10):                                   # coins
        j = int((0.1 + rng.random() * .35) * SR); c = st(np.sin(2 * np.pi * (3000 + rng.random() * 2500) * t_(0.03)) * np.exp(-t_(0.03) * 150), rng.random() * 2 - 1) * .25
        out[j:j + len(c)] += c
    return out
def glitch(d=0.35):
    t = t_(0.035); g = np.sign(np.sin(2 * np.pi * 220 * t)) * .5 + filt(rng.standard_normal(len(t)), 2000, 'high') * .5
    reps = int(d / 0.045); out = np.concatenate([np.concatenate([g * (1 - i / reps), np.zeros(int(.01 * SR))]) for i in range(reps)])
    return st(np.round(out * 6) / 6)
def scratch(d=0.38):
    t = t_(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = len(t) // 10
    for i in range(10):
        c = 2500 * (0.25 ** (i / 9)) if i < 7 else 900 * (2 ** (i - 7)); out[i * seg:(i + 1) * seg] = filt(n, [c * .5, c * 1.5], 'band')[i * seg:(i + 1) * seg]
    return st(np.tanh(3 * out) * np.exp(-t * 2))
def riser(d=1.4):
    t = t_(d); x = _sweep(rng.standard_normal(len(t)), 300, 10000) * (t / d) ** 2
    s = np.sin(2 * np.pi * np.cumsum(150 * (8 ** (t / d))) / SR) * (t / d) ** 2 * .25
    return st_sweep(x + s, -.4, .4)
def heartbeat():
    t = t_(0.5); x = np.zeros(len(t))
    for o, a in ((0, 1), (0.16, .7)): x += (t >= o) * np.sin(2 * np.pi * 50 * np.maximum(t - o, 0)) * np.exp(-np.maximum(t - o, 0) * 22) * a
    return st(np.tanh(2 * x))
