"""One timeline for voice, lips, captions, pictures and sound. N = new film time, O = time in the approved 83.4 s film, V = time in the new voice take. film.html and data.js hold the same times already."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
HOLD = 0.2                                            # a short breath after step one
A = (11.72, 15.80, 11.643, 14.902)                    # old span out, new span in: "fourteen Claude skills that make videos about your product."
B = (32.086, 38.37, 31.387, 33.696)                   # "get the skills, and connect them to Claude."
C = (73.71, None, 68.854, 73.80)                      # "Comment Focus, ... Because, remember…"
a0 = A[0]; a1 = a0 + A[3] - A[2]; b0 = a1 + B[0] - A[1]; b1 = b0 + B[3] - B[2] + HOLD; c0 = b1 + C[0] - B[1]
v2a = lambda v: round(a0 + v - A[2], 3)
# [N, O] segments. Inside A the words are pinned to each other; inside B and C the old clock just runs on.
pins = [(a0, A[0]), (v2a(12.10), 12.73), (v2a(13.04), 13.77), (v2a(13.66), 14.41), (a1, A[1])]
SEG = [[0, 0, a0, a0]] + [[p[0], p[1], q[0], q[1]] for p, q in zip(pins, pins[1:])] + [[a1, A[1], b0, B[0]], [b0, B[0], b1, B[0] + b1 - b0], [b1, B[1], c0, C[0]], [c0, C[0], c0 + 30, C[0] + 30]]
SEG = [[round(x, 4) for x in s] for s in SEG]
VOICE_END = c0 + 73.725 - C[2]; GUIDE_END = c0 + 72.317 - C[2]
LOOP = round(round((VOICE_END + 0.16) * 30) / 30, 4); D_REEL = round(LOOP + 10 / 30, 4); D_WIDE = round(round((GUIDE_END + 1.5) * 30) / 30, 4)
def new(o):
    for n0, o0, n1, o1 in SEG:
        if o0 <= o <= o1: return n0 + (o - o0) * (n1 - n0) / (o1 - o0)
    return None                                        # that moment is no longer in the film
def voice(n):
    """where the sound at film time n comes from: ('old', t) or ('new', t) or (None, 0)"""
    if n < a0: return 'old', n
    if n < a1: return 'new', A[2] + n - a0
    if n < b0: return 'old', A[1] + n - a1
    if n < b1 - HOLD: return 'new', B[2] + n - b0
    if n < b1: return None, 0
    if n < c0: return 'old', B[1] + n - b1
    return ('new', C[2] + n - c0) if C[2] + n - c0 < C[3] else (None, 0)
