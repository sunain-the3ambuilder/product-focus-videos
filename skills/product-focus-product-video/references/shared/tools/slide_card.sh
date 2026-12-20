#!/usr/bin/env bash
# Fit a real screenshot into a slideshow picture card without cutting anything off.
# open-slideshow crops a card to about 5:3 (3:2 on the cover), so a wide or tall capture loses its edges.
# This pads the picture to the right shape with your slide's background colour instead.
# Usage: slide_card.sh IN OUT.png [BG_HEX=FFFFFF] [tip|cover] [CROP=w:h:x:y]
set -euo pipefail
[ $# -ge 2 ] || { sed -n '2,5p' "$0" | sed 's/^# //'; exit 2; }
IN=$1; OUT=$2; BG=${3:-FFFFFF}; BG=${BG#\#}; SHAPE=${4:-tip}; CROP=${5:-}
[ -f "$IN" ] || { echo "no such file: $IN" >&2; exit 1; }
[[ $BG =~ ^[0-9A-Fa-f]{6}$ ]] || { echo "the background must be 6 hex digits, like F8F1E4" >&2; exit 1; }
case $SHAPE in tip) W=1500 H=900 ;; cover) W=1500 H=1000 ;; *) echo "the shape is tip or cover" >&2; exit 1 ;; esac
# The right 13% of a 4:5 card sits under TikTok's like and share buttons, so the picture stays left of it
IW=$((W * 84 / 100)); IH=$((H * 92 / 100)); X=$((W * 3 / 100))
ffmpeg -nostdin -v error -y -i "$IN" -vf "${CROP:+crop=$CROP,}scale=$IW:$IH:force_original_aspect_ratio=decrease,pad=$W:$H:$X+($IW-iw)/2:(oh-ih)/2:color=0x$BG" -frames:v 1 "$OUT"
echo "$OUT (${W}x${H}, nothing cut off)"
