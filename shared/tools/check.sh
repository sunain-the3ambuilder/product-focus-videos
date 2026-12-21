#!/usr/bin/env bash
# The pre-delivery checks for any video. Usage: bash check.sh <video.mp4> [max-still-seconds=3] [banned-regex]
# Prints: loudness, the attention check, banned words in the .srt, a frame sheet path, then PASSED or FAILED.
# Every check runs even if one fails; it exits 1 if any check failed or was skipped. Then run a transcript (see PIPELINE.md) and look at the sheet.
set -euo pipefail
V=$1; MAX=${2:-3}; BAN=${3:-"demo|sample|preview|example|illustrat|pitch"}
# The attention check needs numpy. Use $PY if set, else the first python here that has it (system python3 often doesn't).
if [ -z "${PY:-}" ]; then
  for C in python3 "$PWD/.venv/bin/python" "$PWD/video/.venv/bin/python" python3.12 python3.11 python3.10; do
    if command -v "$C" >/dev/null 2>&1 && "$C" -c "import numpy" >/dev/null 2>&1; then PY=$C; break; fi
  done
fi
[ -f "$V" ] || { echo "check.sh: no such file: $V" >&2; exit 1; }
FAILED=()
echo "== loudness (want I = -14 LUFS ±1, peak ≤ -1.5)"
LOUD="$(ffmpeg -hide_banner -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -E "^[[:space:]]+(I:|Peak:)" | tail -2 || true)"
echo "${LOUD:-no audio found}"
echo "$LOUD" | awk '/I:/{i=$2; a=1} /Peak:/{p=$2; b=1} END{exit !(a && b && i+0>=-15 && i+0<=-13 && (p=="-inf" || p+0<=-1.5))}' || FAILED+=("loudness")
echo "== attention (no still stretch over ${MAX}s)"
if [ -n "${PY:-}" ]; then "$PY" -I - "$V" "$MAX" <<'ATTENTION' || FAILED+=("attention")
import os, subprocess, sys
import numpy as np
F = sys.argv[1]; MAX = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0; FPS = 10; Wd, H = 96, 54
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", F, "-vf", f"fps={FPS},scale={Wd}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, Wd).astype(np.float32)
d = np.abs(np.diff(v, axis=0))
# an "event": at least 0.25% of the frame (EV) changes noticeably between two samples
ev = (d > 18).mean(axis=(1, 2)) > float(os.environ.get("EV", ".0025"))
t_ev = (np.where(ev)[0] + 1) / FPS
gaps, last, longest = [], 0.0, 0.0
for t in list(t_ev) + [len(v) / FPS]:
    longest = max(longest, t - last)
    if t - last > MAX: gaps.append((last, t))
    last = t
print(f"{len(v) / FPS:.1f} s · {len(t_ev)} change samples · longest still stretch {longest:.1f} s")
for a, b in gaps: print(f"  still {a:6.1f} – {b:6.1f}  ({b - a:.1f} s)")
sys.exit(1 if gaps else 0)
ATTENTION
else echo "SKIPPED: no python with numpy found. Re-run with PY=<venv python> (PIPELINE.md, Setup). This check has NOT passed."; FAILED+=("attention (skipped)"); fi
S="${V%.*}-sheet.png"
# at least 27 frames, and one every 1.6 s on longer videos
GRID="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V" | awk '{r=27/$1; if(r<0.625) r=0.625; n=int($1*r/9+0.999); if(n<1) n=1; printf "fps=%.4f,scale=270:-1,tile=9x%d", r, n}')"
if ffmpeg -v error -y -i "$V" -vf "$GRID" -frames:v 1 "$S"; then echo "== frame sheet: $S (look at it)"; else FAILED+=("frame sheet"); fi
SRT="${V%.*}.srt"
if [ -f "$SRT" ]; then
  echo "== banned words in $SRT:"
  if grep -n -i -E "$BAN" "$SRT"; then FAILED+=("banned words"); else echo "none"; fi
else echo "== no $SRT, so banned words were not checked here: grep the transcript yourself"; fi
if [ ${#FAILED[@]} -gt 0 ]; then
  printf '== FAILED:'; printf ' [%s]' "${FAILED[@]}"; printf '. Fix and re-run, or tell the founder which check failed and why.\n'; exit 1
fi
echo "== PASSED. Still to do by eye and ear: the frame sheet, the words on screen, and a transcript of the final mix."
