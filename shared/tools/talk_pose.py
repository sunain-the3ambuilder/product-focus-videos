# One command per pose: turn a talking strip (the same pose drawn 3 times, only the mouth changing: closed, open, oh,
# side by side on flat magenta) into a ready talking pose for talking-avatar.js:
#   1 cuts the strip (avatar_cut.py, 3 x 1)            2 finds the mouth from where the copies differ
#   3 makes the base + feathered mouth patches (talk_strip.py, generous box, colour-match off)
#   4 finds the eyes and samples the lid skin colour for blinks      5 writes check.png (closed | open | oh, close up)
# Look at check.png before using it: the patch edge must be invisible and nothing but the mouth may change.
# Needs ffmpeg, numpy, scipy.
# Usage: python talk_pose.py <strip.png|webp|jpg> <out-dir> [box-w box-h]   (box defaults scale with the image: 250x200 at 667 px wide)
import json, os, shutil, subprocess, sys, tempfile
import numpy as np
from scipy import ndimage

# The two steps below are avatar_cut.py and talk_strip.py, kept in this file so it runs on its own.
def step_cut():
    import json, os, subprocess, sys
    import numpy as np

    src, out = sys.argv[1], sys.argv[2]
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    rows = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    names = (sys.argv[5] if len(sys.argv) > 5 else 'one,point,think,shock,wave,phone,thumb,wink').split(',')
    key = sys.argv[6] if len(sys.argv) > 6 else 'FF00FF'
    kr, kg, kb = (int(key[i:i + 2], 16) for i in (0, 2, 4))
    os.makedirs(out, exist_ok=True)

    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0', src], capture_output=True, text=True, check=True).stdout.strip().split(','))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    img = np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)

    def save_png(a, path):
        hh, ww = a.shape[:2]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{ww}x{hh}', '-i', '-',
                        '-frames:v', '1', path], input=a.astype(np.uint8).tobytes(), check=True)

    meta = {}
    cw, ch = w / cols, h / rows
    for i, name in enumerate(names[:cols * rows]):
        x0, y0 = int(round((i % cols) * cw)), int(round((i // cols) * ch))
        cell = img[y0:int(round(y0 + ch)), x0:int(round(x0 + cw))].copy()
        r, g, b = cell[..., 0], cell[..., 1], cell[..., 2]
        # distance from the key colour; magenta-ness = how much r and b exceed g
        dist = np.sqrt((r - kr) ** 2 + (g - kg) ** 2 + (b - kb) ** 2)
        spill = np.clip((np.minimum(r, b) - g) / 255.0, 0, 1)                     # >0 where the pixel leans magenta
        alpha = np.clip((dist - 60) / 90, 0, 1)                                   # hard key with a soft 60–150 edge
        alpha = np.minimum(alpha, 1 - np.clip((spill - 0.35) / 0.25, 0, 1) * (dist < 200))
        # despill: pull the magenta cast out of the edge pixels
        m = np.minimum(r, b); over = np.clip(m - g, 0, None) * (alpha < 1)
        cell[..., 0] -= over; cell[..., 2] -= over
        cell[..., 3] = alpha * 255
        ys, xs = np.where(alpha > 0.5)
        if len(ys) == 0:
            print('empty cell', name); continue
        pad = 6
        t, l = max(0, ys.min() - pad), max(0, xs.min() - pad)
        btm, rgt = min(cell.shape[0], ys.max() + pad + 1), min(cell.shape[1], xs.max() + pad + 1)
        crop = np.clip(cell[t:btm, l:rgt], 0, 255)
        save_png(crop, os.path.join(out, f'{name}.png'))
        meta[name] = {'w': int(rgt - l), 'h': int(btm - t), 'cell_offset': [int(x0 + l), int(y0 + t)]}
        print(f'{name}: {rgt - l}x{btm - t}')

    json.dump(meta, open(os.path.join(out, 'poses.json'), 'w'), indent=1)
    # check sheet: every pose composited on light and dark, to spot magenta fringes
    crops = []
    for name in meta:
        t, l = meta[name]['cell_offset'][1], meta[name]['cell_offset'][0]
        crops.append(name)
    H = 300
    for bg, tag in (((244, 241, 234), 'light'), ((17, 17, 17), 'dark')):
        row = []
        for name in crops:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(out, name + '.png'), '-vf', f'scale=-1:{H}',
                                  '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
            ww = len(raw) // (H * 4); a = np.frombuffer(raw, np.uint8).reshape(H, ww, 4).astype(np.float32)
            al = a[..., 3:4] / 255; comp = a[..., :3] * al + np.array(bg, np.float32) * (1 - al)
            tile = np.ones((H, 300, 3), np.float32) * np.array(bg, np.float32); x = max(0, (300 - ww) // 2)
            tile[:, x:x + min(ww, 300)] = comp[:, :min(ww, 300)]; row.append(tile)
        sheet = np.concatenate(row, 1); sheet = np.concatenate([sheet, np.full(sheet.shape[:2] + (1,), 255, np.float32)], 2)
        save_png(sheet, os.path.join(out, f'check-{tag}.png'))
    print('wrote', out, '(look at check-light.png and check-dark.png for magenta fringes)')


def step_patches():
    import json, os, subprocess, sys
    import numpy as np

    cut, out = sys.argv[1], sys.argv[2]
    cx, cy, bw, bh = (int(v) for v in sys.argv[3:7])
    names = (sys.argv[7] if len(sys.argv) > 7 else 'closed,open,oh').split(',')
    match = len(sys.argv) > 8 and sys.argv[8] == '1'
    os.makedirs(out, exist_ok=True)

    def load(p):
        w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p],
                                       capture_output=True, text=True, check=True).stdout.strip().split(','))
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)

    def save(a, p):
        h, w = a.shape[:2]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-i', '-', '-frames:v', '1', p],
                       input=np.clip(a, 0, 255).astype(np.uint8).tobytes(), check=True)

    base = load(os.path.join(cut, names[0] + '.png'))
    H, W = base.shape[:2]
    save(base, os.path.join(out, names[0] + '.png'))
    x0, y0 = cx - bw // 2, cy - bh // 2
    yy, xx = np.mgrid[0:bh, 0:bw]
    # feathered ellipse: solid in the middle 60 %, fading to 0 at the box edge
    r = np.sqrt(((xx - bw / 2) / (bw / 2)) ** 2 + ((yy - bh / 2) / (bh / 2)) ** 2)
    feather = np.clip((1 - r) / 0.4, 0, 1)
    ring = (r > 0.75) & (r < 1.0)
    meta = {'base': names[0], 'w': W, 'h': H, 'box': [x0, y0, bw, bh], 'patches': {}}
    gray = lambda a: a[..., :3].mean(2)
    for n in names[1:]:
        o = load(os.path.join(cut, n + '.png'))
        pad = np.zeros((H + 40, W + 40, 4), np.float32); hh, ww = min(H, o.shape[0]), min(W, o.shape[1])
        pad[20:20 + hh, 20:20 + ww] = o[:hh, :ww]
        # align on the face around the mouth box (bigger window, mouth itself excluded) within ±12 px
        wy0, wy1, wx0, wx1 = max(0, y0 - bh), min(H, y0 + 2 * bh), max(0, x0 - bw // 2), min(W, x0 + bw + bw // 2)
        ref = gray(base[wy0:wy1, wx0:wx1]); m = np.ones_like(ref); m[y0 - wy0:y0 - wy0 + bh, x0 - wx0:x0 - wx0 + bw] = 0
        best = None
        for dy in range(-12, 13):
            for dx in range(-12, 13):
                c = gray(pad[20 + wy0 + dy:20 + wy1 + dy, 20 + wx0 + dx:20 + wx1 + dx])
                e = (np.abs(c - ref) * m).sum() / m.sum()
                if best is None or e < best[0]: best = (e, dx, dy)
        e, dx, dy = best
        patch = pad[20 + y0 + dy:20 + y0 + dy + bh, 20 + x0 + dx:20 + x0 + dx + bw].copy()
        under = base[y0:y0 + bh, x0:x0 + bw]
        # colour-match the patch to the base on the outer ring so the edge disappears
        if match:
            for ch in range(3): patch[..., ch] += under[..., ch][ring].mean() - patch[..., ch][ring].mean()
        patch[..., 3] = feather * np.minimum(patch[..., 3], under[..., 3])
        save(patch, os.path.join(out, n + '.png'))
        meta['patches'][n] = {'x': x0, 'y': y0, 'w': bw, 'h': bh, 'shift': [dx, dy], 'err': round(float(e), 2)}
        print(f'{n}: aligned by ({dx},{dy}), face error {e:.1f}')
    json.dump(meta, open(os.path.join(out, 'talk.json'), 'w'), indent=1)
    print('wrote', out)


if sys.argv[1:2] == ['--step']:
    step = sys.argv[2]; sys.argv = sys.argv[2:]
    {'cut': step_cut, 'patches': step_patches}[step](); sys.exit()

PY, ME = sys.executable, os.path.abspath(__file__)
strip, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp(); cut = os.path.join(tmp, 'cut')
subprocess.run([PY, ME, '--step', 'cut', strip, cut, '3', '1', 'closed,open,oh'], check=True, capture_output=True)

def load(p):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p],
                                   capture_output=True, text=True, check=True).stdout.strip().split(','))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32)

# 2 · mouth centre: the densest area where open / oh differ from closed, in the middle of the face
base = load(os.path.join(cut, 'closed.png')); g = base[..., :3].mean(2); H, W = g.shape; pts = []
for n in ('open', 'oh'):
    o = load(os.path.join(cut, n + '.png')); hh, ww = min(H, o.shape[0]), min(W, o.shape[1])
    d = np.zeros((H, W)); d[:hh, :ww] = np.abs(o[:hh, :ww, :3].mean(2) - g[:hh, :ww])
    y0, y1, x0, x1 = int(H * .3), int(H * .75), int(W * .2), int(W * .8)
    acc = (d[y0:y1, x0:x1] > 90).astype(float); wy, wx = int(90 * W / 667), int(120 * W / 667)
    cs = np.pad(acc.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    win = cs[wy:, wx:] - cs[:-wy, wx:] - cs[wy:, :-wx] + cs[:-wy, :-wx]
    iy, ix = np.unravel_index(win.argmax(), win.shape); pts.append((x0 + ix + wx // 2, y0 + iy + wy // 2))
cx, cy = (int(np.mean([p[0] for p in pts])), int(np.mean([p[1] for p in pts])))
k = W / 667; bw = int(sys.argv[3]) if len(sys.argv) > 4 else int(250 * k); bh = int(sys.argv[4]) if len(sys.argv) > 4 else int(200 * k)
bcy = cy + int(15 * k)   # a little below the lips: the box reaches the chin, stays under the nose
# 3 · base + patches
r = subprocess.run([PY, ME, '--step', 'patches', cut, out, str(cx), str(bcy), str(bw), str(bh)], capture_output=True, text=True, check=True)
print(r.stdout.strip())
# 4 · eyes: the whites, then the whole eye opening (not orange skin), then the lid colour from the skin around it
rgb = load(os.path.join(out, 'closed.png'))[..., :3]; eyes = []
for side in (-1, 1):
    ex0, ex1 = (cx - int(130 * k), cx - int(15 * k)) if side < 0 else (cx + int(15 * k), cx + int(130 * k))
    ey0, ey1 = cy - int(200 * k), cy - int(90 * k); sub = rgb[ey0:ey1, ex0:ex1]
    wh = (sub.mean(2) > 170) & (sub.max(2) - sub.min(2) < 60); lab, n = ndimage.label(wh)
    if n == 0: continue
    sz = ndimage.sum(wh, lab, range(1, n + 1)); kk = int(np.argmax(sz)) + 1
    if sz[kk - 1] < 6: continue      # a closed (winking) eye has no white: no blink lid for it
    ys, xs = np.where(lab == kk); x, y = int(ex0 + xs.mean()), int(ey0 + ys.mean())
    e = rgb[y - 16:y + 16, x - 45:x + 45]; m = (e[..., 0] - e[..., 2] < 70); lab2, _ = ndimage.label(m)
    kk2 = lab2[16, 45] or 1; ys, xs = np.where(lab2 == kk2)
    ecx, ecy, ew, eh = int(x - 45 + (xs.min() + xs.max()) / 2), int(y - 16 + ys.mean()), int(xs.max() - xs.min()), int(ys.max() - ys.min())
    ring = rgb[ecy - eh // 2 - 12:ecy + eh // 2 + 12, ecx - ew // 2 - 8:ecx + ew // 2 + 8].reshape(-1, 3)
    ok = ring[(ring[:, 0] - ring[:, 2] > 70) & (ring.mean(1) > 110)]
    col = '#%02X%02X%02X' % tuple(int(v) for v in np.median(ok, 0)) if len(ok) else '#C8784A'
    eyes.append([ecx, ecy, ew, eh, col])
meta = json.load(open(os.path.join(out, 'talk.json'))); meta['eyes'] = eyes; json.dump(meta, open(os.path.join(out, 'talk.json'), 'w'), indent=1)
# 5 · close-up check
x0, y0 = meta['box'][0], meta['box'][1]; crop = f'crop={int(300 * k)}:{int(260 * k)}:{cx - int(150 * k)}:{cy - int(135 * k)}'; cells = []
for n in ('closed', 'open', 'oh'):
    c = os.path.join(tmp, n + '_ck.png'); cells.append(c)
    if n == 'closed': subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(out, 'closed.png'), '-vf', crop, c], check=True)
    else: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(out, 'closed.png'), '-i', os.path.join(out, n + '.png'),
                          '-filter_complex', f'[0][1]overlay={x0}:{y0},{crop}', c], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', *sum([['-i', c] for c in cells], []), '-filter_complex', 'hstack=3', os.path.join(out, 'check.png')], check=True)
shutil.rmtree(tmp)
print(f'mouth at ({cx},{cy}), box {bw}x{bh}, {len(eyes)} eye(s) for blinks; look at {out}/check.png')
