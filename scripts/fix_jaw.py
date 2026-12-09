"""口パク差分の顎の線を基本の絵（normal）の線に戻す。

口の差し替えで重ねた範囲が顎の線にかかり、AI が描いた顎の線（少しずれた・ぼけた線）が
混ざった差分を直す。体・外周線は全差分で同じなので、顎の線から下は normal の画素に戻す。

使い方:
  python3 fix_jaw.py IN_DIR OUT_DIR [--ref-name {ch}_normal.png] [--up 6] [--down 10] [--bust]
  IN_DIR  : kit_chara（<キャラ>_<表情>.png、1024 [px] 正方形・同じ位置の透過 PNG）。kit_chara_bust は --bust
  OUT_DIR : 直した絵の書き出し先。変わらない絵もそのまま写す
しくみ:
  1. normal の絵で、JAW の範囲を列ごとに上から見て、最初の暗い画素＝顎の線の上端とする
     （口に当たった列は 2 次曲線に合わせて外し、曲線の値を使う）
  2. 列ごとに「顎の線の上端 - up」から「+ down」までを normal の画素に置き換える
     （口は顎の線より上にあるので触らない。境目は縦に 3 [px] ぼかす）
  3. 置き換えの前に、その範囲で normal と違う画素の数を表示する（直した量の確認）
"""
import argparse, glob, os, shutil
import numpy as np, cv2
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--up', type=int, default=6)
ap.add_argument('--down', type=int, default=10)
ap.add_argument('--bust', action='store_true', help='kit_chara_bust 用の範囲を使う')
a = ap.parse_args()
# 顎の線を探す範囲（kit の 1024 [px] 正方形での x0, x1, y0, y1。normal の絵で目で確かめた値）
JAW = {'shirube': (430, 646, 478, 540), 'toi': (366, 584, 478, 540)}
if a.bust:  # kit_chara_bust（胸から上を 1024 [px] に拡大した版。kit の約 1.6 倍）
    JAW = {'shirube': (393, 753, 730, 830), 'toi': (285, 645, 708, 800)}
    a.up = round(a.up * 1.6); a.down = round(a.down * 1.6)
os.makedirs(a.dst, exist_ok=True)

def jaw_mask(ref, ch):
    """normal の絵から顎の線の上端を列ごとに求め、置き換える範囲（0〜1）を返す"""
    g = ref[..., :3].astype(int).mean(2); H, W = g.shape
    x0, x1, ys, ye = JAW[ch]
    top = np.full(W, -1)
    for x in range(x0, x1):
        dk = np.nonzero(g[ys:ye, x] < 120)[0]
        if len(dk): top[x] = ys + dk[0]
    xs = np.arange(x0, x1); t = top[x0:x1]
    ok = t >= 0
    t = np.interp(xs, xs[ok], t[ok])
    # 顎の線はなめらかな曲線なので 2 次式に合わせ、口などで外れた列（5 [px] 超）を除いてもう一度合わせる
    keep = np.ones(len(t), bool)
    for _ in range(3):
        c = np.polyfit(xs[keep], t[keep], 2); keep = np.abs(np.polyval(c, xs) - t) <= 5
    fit = np.polyval(c, xs)
    t = np.where(keep, t, fit)  # 合う列は実測、外れた列は曲線の値
    m = np.zeros((H, W), np.float32)
    for x, ty in zip(xs, t.astype(int)):
        m[ty - a.up:ty + a.down, x] = 1
    # 左右の端は横に 12 [px] かけて 0 へ、上下の端は 3 [px] ぼかす
    ramp = np.ones(W, np.float32); r = 12
    ramp[x0:x0 + r] = np.linspace(0, 1, r); ramp[x1 - r:x1] = np.linspace(1, 0, r)
    m *= ramp[None, :]
    m = cv2.GaussianBlur(m, (1, 7), 0)
    return m, (x0, x1, int(t.min()), int(t.max()))

refs = {}
for f in sorted(glob.glob(os.path.join(a.src, '*.png'))):
    name = os.path.basename(f)
    if '_' not in name or name == 'sheet.png':
        continue
    ch = name.split('_')[0]
    if ch not in refs:
        r = np.asarray(Image.open(os.path.join(a.src, f'{ch}_normal.png')).convert('RGBA'))
        refs[ch] = (r, *jaw_mask(r, ch))
        print(ch, '顎の線 x', refs[ch][2][:2], '上端 y', refs[ch][2][2:])
    ref, m, _ = refs[ch]
    im = np.asarray(Image.open(f).convert('RGBA'))
    diff = (np.abs(im.astype(int) - ref.astype(int)).sum(2) > 30) & (m > 0.5)
    if diff.sum() == 0:
        shutil.copy2(f, os.path.join(a.dst, name)); continue
    out = im.astype(np.float32) * (1 - m[..., None]) + ref.astype(np.float32) * m[..., None]
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), 'RGBA').save(os.path.join(a.dst, name), optimize=False)
    print(f'{name}: 顎の範囲で違う画素 {int(diff.sum())} [px] → normal に戻した')
