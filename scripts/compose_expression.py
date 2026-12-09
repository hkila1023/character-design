"""表情差分の合成：AI が描いた表情の絵から、目・口（と指定した範囲）だけを完成版の絵に重ねる。

使い方:
  python3 compose_expression.py BASE AI OUT_PREFIX --regions refs/expr-<キャラ>.json
      [--parts eyes,mouth] [--extra x0,y0,x1,y1 ...] [--mouth-dy 0] [--chin 887] [--line 7]
  BASE : 完成版の絵（2頭身にする前の1人の切り出し。背景は無地の灰色）
  AI   : AI が表情を変えた絵（Moda の書き出し 3782×2400 [px] でも、顔の拡大スクリーンショットでもよい）
  出力 : OUT_PREFIX_full.png（2頭身前）、_nooutline.png（2頭身・透過）、_outline.png（外周線つき）、_check.png（前後の比較）

しくみ:
  1. BASE の顔の上半分（目と前髪）を手本に、AI の絵の倍率と位置を探す（倍率を変えて cv2.matchTemplate）
  2. AI の絵を BASE に合わせて置き、parts の範囲（ぼかした楕円）だけを BASE に重ねる
     AI は髪・輪郭・ほくろも少し描き変えるため、全体は重ねない
  3. squash_body.py → flat_bg_to_alpha.py → sticker_outline.py で仕上げる
"""
import argparse, json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('base'); ap.add_argument('ai'); ap.add_argument('out')
ap.add_argument('--regions', required=True)
ap.add_argument('--parts', default='eyes,mouth')
ap.add_argument('--extra', nargs='*', default=[], help='追加で重ねる範囲 x0,y0,x1,y1（汗・赤みなど）')
ap.add_argument('--keep', nargs='*', default=[], help='BASE のまま残す範囲 x0,y0,x1,y1（ほくろなど。AI が大きく描き直すとき）')
ap.add_argument('--mouth-dy', type=int, default=0, help='AI の口を上下にずらす [px]（口の位置が高すぎる・低すぎるとき）')
ap.add_argument('--chin', type=int, default=None)
ap.add_argument('--line', type=float, default=None)
ap.add_argument('--no-jaw', action='store_true', help='顎の線を BASE に戻す処理をしない')
a = ap.parse_args()
R = json.load(open(a.regions))

base = cv2.imread(a.base); ai = cv2.imread(a.ai)
bg = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY); ag = cv2.cvtColor(ai, cv2.COLOR_BGR2GRAY)
x0, y0, x1, y1 = R['match_box']                       # 手本：頭の上と前髪（目・口は表情で変わるので入れない）
tmpl = bg[y0:y1, x0:x1]

def search(scales, img, step_img=1.0):
    best = None
    for s in scales:
        t = cv2.resize(tmpl, None, fx=s * step_img, fy=s * step_img, interpolation=cv2.INTER_AREA)
        if t.shape[0] >= img.shape[0] or t.shape[1] >= img.shape[1]:
            continue
        r = cv2.matchTemplate(img, t, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
        if best is None or mv > best[0]:
            best = (mv, s, ml)
    return best

# 粗く（1/4）探してから細かく。s は「BASE 1 [px] が AI の何 [px] か」
small = cv2.resize(ag, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
coarse = search(np.geomspace(0.4, 4.0, 60), small, 0.25)
s0 = coarse[1]
fine = search(np.linspace(s0 * 0.96, s0 * 1.04, 17), ag)
score, s, (mx, my) = fine
print(f'位置合わせ：倍率 {s:.4f}、一致度 {score:.3f}（0.5 未満なら結果を目で確認する）')
# AI を BASE の座標に写す
inv = 1.0 / s
ai_b = cv2.resize(ai, None, fx=inv, fy=inv, interpolation=cv2.INTER_AREA if inv < 1 else cv2.INTER_CUBIC)
ox = int(round(mx * inv)) - x0; oy = int(round(my * inv)) - y0     # AI 上の BASE 原点
H, W = base.shape[:2]
layer = base.copy()
ys, xs = max(0, -oy), max(0, -ox)
ye, xe = min(H, ai_b.shape[0] - oy), min(W, ai_b.shape[1] - ox)
layer[ys:ye, xs:xe] = ai_b[ys + oy:ye + oy, xs + ox:xe + ox]

mask = Image.new('L', (W, H), 0); d = ImageDraw.Draw(mask)
mouth_mask = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(mouth_mask)
for p in a.parts.split(','):
    for bx in R['parts'][p]:
        (dm if p == 'mouth' else d).ellipse(bx, fill=255)
for e in a.extra:
    d.rectangle([int(v) for v in e.split(',')], fill=255)
feather = R.get('feather', 5)
mask = mask.filter(ImageFilter.GaussianBlur(feather)); mouth_mask = mouth_mask.filter(ImageFilter.GaussianBlur(3))
if a.keep:
    k = Image.new('L', (W, H), 255); dk = ImageDraw.Draw(k)
    for e in a.keep:
        dk.ellipse([int(v) for v in e.split(',')], fill=0)
    k = k.filter(ImageFilter.GaussianBlur(2))
    mask = ImageChops.multiply(mask, k); mouth_mask = ImageChops.multiply(mouth_mask, k)
out = Image.fromarray(cv2.cvtColor(base, cv2.COLOR_BGR2RGB))
lay = Image.fromarray(cv2.cvtColor(layer, cv2.COLOR_BGR2RGB))
out = Image.composite(lay, out, mask)
if 'mouth' in a.parts.split(','):
    if a.mouth_dy:
        # 元の口の線を消してから、AI の口を上下にずらして重ねる
        arr = np.asarray(out).copy(); g = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
        m = np.zeros(g.shape, np.uint8)
        for bx in R['parts']['mouth']:
            X0, Y0, X1, Y1 = bx; sub = g[Y0:Y1, X0:X1]; m[Y0:Y1, X0:X1] = (sub < 200).astype(np.uint8) * 255
        m = cv2.dilate(m, np.ones((7, 7), np.uint8)); arr = cv2.inpaint(arr, m, 6, cv2.INPAINT_TELEA)
        out = Image.fromarray(arr)
        sh = Image.new('RGB', (W, H)); sh.paste(lay, (0, a.mouth_dy))
        mm = Image.new('L', (W, H), 0); mm.paste(mouth_mask, (0, a.mouth_dy))
        out = Image.composite(sh, out, mm)
    else:
        out = Image.composite(lay, out, mouth_mask)
if 'jaw' in R and not a.no_jaw:
    # 顎の線は BASE のまま残す（口の範囲や --extra が顎にかかると、AI の少しずれた顎の線が混ざって歪むため。2026-12-09）
    jx0, jx1, jy0, jy1 = R['jaw']
    g = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY).astype(int)
    xs = np.arange(jx0, jx1); t = np.full(len(xs), np.nan)
    for i, x in enumerate(xs):
        dk = np.nonzero(g[jy0:jy1, x] < 120)[0]
        if len(dk): t[i] = jy0 + dk[0]
    ok = ~np.isnan(t)
    for _ in range(3):  # 2 次曲線に合わせ、口などで外れた列を除く
        c = np.polyfit(xs[ok], t[ok], 2); ok &= np.abs(np.polyval(c, xs) - np.nan_to_num(t)) <= 6
    t = np.where(ok, t, np.polyval(c, xs)).astype(int)
    jm = np.zeros((H, W), np.float32)
    for x, ty in zip(xs, t):
        jm[ty - 8:ty + 14, x] = 1
    r = 16; ramp = np.ones(W, np.float32); ramp[jx0:jx0 + r] = np.linspace(0, 1, r); ramp[jx1 - r:jx1] = np.linspace(1, 0, r)
    jm = cv2.GaussianBlur(jm * ramp[None, :], (1, 7), 0)[..., None]
    o = np.asarray(out).astype(np.float32); b = cv2.cvtColor(base, cv2.COLOR_BGR2RGB).astype(np.float32)
    out = Image.fromarray(np.clip(o * (1 - jm) + b * jm + 0.5, 0, 255).astype(np.uint8))
full = a.out + '_full.png'; out.save(full)

chin = a.chin or R['chin']; line = a.line or R.get('line', 6)
sq = a.out + '_sq.png'; al = a.out + '_nooutline.png'; ol = a.out + '_outline.png'
run = lambda *c: subprocess.run([sys.executable, *c], check=True, stdout=subprocess.DEVNULL)
run(os.path.join(HERE, 'squash_body.py'), full, sq, '--chin', str(chin))
run(os.path.join(HERE, 'flat_bg_to_alpha.py'), sq, al, '--tol', '14')
run(os.path.join(HERE, 'sticker_outline.py'), al, ol, '--inset', '2', '--scale', '2', '--line', str(line))
os.remove(sq)
# 比較（顔の範囲：元 / 結果）
fx0, fy0, fx1, fy1 = R['face_box']
b0 = Image.fromarray(cv2.cvtColor(base, cv2.COLOR_BGR2RGB)).crop((fx0, fy0, fx1, fy1))
b1 = out.crop((fx0, fy0, fx1, fy1))
c = Image.new('RGB', (b0.width * 2 + 10, b0.height), 'white'); c.paste(b0, (0, 0)); c.paste(b1, (b0.width + 10, 0))
c.save(a.out + '_check.png')
print('saved', full, al, ol, a.out + '_check.png')
