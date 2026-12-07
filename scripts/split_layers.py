"""1枚の立ち絵を、色と位置でパーツごとのレイヤーに分ける（重なりのない分割。全部重ねると元に戻る）。
使い方: python3 split_layers.py src.png out_dir regions.json
regions.json: 目・口・眉・眼鏡の帯・スラックス・靴の範囲（px。キャラごとに決める）
出力: out_dir/layers.psd（レイヤー付き）、out_dir/NN_名前.png、out_dir/preview.png
"""
import sys, json, os, colorsys
import numpy as np
from PIL import Image
from scipy import ndimage

src, out, regf = sys.argv[1:4]
R = json.load(open(regf))
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float)
H, W = a.shape[:2]
rgb = a[..., :3] / 255; al = a[..., 3]
mx = rgb.max(2); mn = rgb.min(2); v = mx; s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
d = np.maximum(mx - mn, 1e-6)
h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
yy, xx = np.mgrid[0:H, 0:W]
def box(k):
    m = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in R.get(k, []): m[y0:y1, x0:x1] = True
    return m
eye, mouth, brow, glasses_band, slacks, shoes, face = (box(k) for k in ('eyes', 'mouth', 'brows', 'glasses', 'slacks', 'shoes', 'face'))
cheek = box('cheeks')
op = al > 8
reddish = (h < 0.06) | (h > 0.92)
line = op & (v < 0.62) & (s > 0.3) & reddish
dark_neutral = op & (v < 0.42) & ~line
hl, hh = R.get('hair_h', [0.88, 0.02])   # 髪の色相の範囲（0〜1。lo>hi なら赤をまたぐ）。とい＝ピンク、しるべ＝水色 [0.5, 0.68]
hue_in = ((h >= hl) | (h <= hh)) if hl > hh else ((h >= hl) & (h <= hh))
pink = op & hue_in & (s > R.get('hair_s', 0.16)) & ~line   # pink＝髪の色
# 顔の中の薄いピンク（肌の影・頬の赤み）は肌にする
face_pink = pink & cheek   # 頬の赤みだけ肌に入れる（前髪のピンクを肌にしないため）
pink &= ~face_pink
skin = face_pink | op & ~line & ~pink & (((h < 0.13) | (h > 0.95)) & (s > 0.05) & (v > 0.75))
whiteish = op & (s < 0.16) & (v > 0.62) & ~skin & ~pink
blue = op & (h > 0.5) & (h < 0.72) & (s >= 0.16) & (v > 0.55)
navy = op & (h > 0.5) & (h < 0.8) & (v <= 0.55) & ~line

def box_m(bs):
    m = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in bs: m[y0:y1, x0:x1] = True
    return m

def inside(mask, boxmask, frac=0.75):
    """mask の連結したかたまりのうち、frac 以上が boxmask の中にあるものだけ残す（髪の線などを拾わないため）"""
    lab, n = ndimage.label(mask, np.ones((3, 3)))
    if n == 0: return np.zeros_like(mask)
    tot = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    ins = ndimage.sum(boxmask, lab, range(1, n + 1))
    keep = np.nonzero(ins / np.maximum(tot, 1) >= frac)[0] + 1
    return np.isin(lab, keep)

def fill(mask):
    return ndimage.binary_fill_holes(mask)

L = {}
L['靴'] = op & shoes
rest = op & ~L['靴']
# 眼鏡：黒い枠（目の範囲の外も含め、枠の帯の中の暗い中性色のかたまり）
L['眼鏡'] = inside(rest & dark_neutral & (s < 0.35), glasses_band, 0.9)
rest &= ~L['眼鏡']
# 目：目の範囲の中で、肌でも髪でもない部分のかたまり（まぶた・白目・虹彩・まつ毛）
eye_cand = rest & eye & ~skin & ~pink
L['目'] = fill(inside(eye_cand, eye, 0.7)) & rest
rest &= ~L['目']
L['口'] = fill(inside(rest & mouth & (line | (v < 0.8)), mouth, 0.8)) & rest
rest &= ~L['口']
L['眉'] = inside(rest & brow & reddish & (v < 0.9), brow, 0.95) if R.get('brows') else np.zeros((H, W), bool)
rest &= ~L['眉']
L['線画'] = rest & line
rest &= ~L['線画']
for name, spec in R.get('box_layers', {}).items():   # 範囲で決めるパーツ（スカーフ・スカート・靴下・髪留めなど）
    m = rest & box_m(spec['boxes'])
    if 'hue' in spec:   # 色相の範囲（スカーフのピンク・髪留めの金など）
        lo, hi = spec['hue']; m &= ((h >= lo) | (h <= hi)) if lo > hi else ((h >= lo) & (h <= hi))
    if 's_min' in spec: m &= s >= spec['s_min']
    if 'v_max' in spec: m &= (v <= spec['v_max']) | line
    for ex in spec.get('exclude', []):
        m &= ~{'skin': skin, 'hair': pink, 'line': line}[ex]
    L[name] = m; rest &= ~m
L['髪'] = rest & pink & ~box_m(R.get('not_hair', []))   # not_hair：髪と同じ色の小物（胸の星など）
rest &= ~L['髪']
L['肌'] = rest & skin
rest &= ~L['肌']
L['スラックス'] = rest & slacks
rest &= ~L['スラックス']
if R.get('toi_outfit', True):
    L['ネクタイ'] = rest & blue & (yy > R['tie_y'])
    rest &= ~L['ネクタイ']
    L['シャツ'] = rest & (navy | dark_neutral) & (yy > R['tie_y'])
    rest &= ~L['シャツ']
L[R.get('top_name', 'ジャケット')] = rest & (yy > R['tie_y']) & (box_m(R['top_boxes']) if 'top_boxes' in R else True)   # top_boxes の外の残り（髪の白い毛先など）は近いレイヤーへ
rest &= ~L[R.get('top_name', 'ジャケット')]
L['肌'] |= rest & (yy <= R['tie_y'])   # 首など、顔より上の残り
rest &= ~L['肌']
# 残り（境目の中間色や、範囲の外の毛先など）：最も近いレイヤーへ（目・口には足さない）
if rest.any():
    cand = [n for n in L if L[n].any() and n not in ('目', '眉', '口', '眼鏡')]
    dist = np.stack([ndimage.distance_transform_edt(~L[n]) for n in cand])
    near = np.argmin(dist, 0)
    for i, n in enumerate(cand):
        L[n] = L[n] | (rest & (near == i))
    rest[:] = False
top = ['目', '眉', '口', '線画', '眼鏡']
order = [n for n in L if n not in top] + top
os.makedirs(out, exist_ok=True)
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer
from psd_tools.constants import Tag
EN = {'髪': 'hair', '肌': 'skin', 'スラックス': 'slacks', '靴': 'shoes', 'シャツ': 'shirt', 'ネクタイ': 'tie', 'ジャケット': 'jacket', '目': 'eyes', '眉': 'brows', '口': 'mouth', '線画': 'lineart', '眼鏡': 'glasses'}
psd = PSDImage.new('RGBA', (W, H))
tot = np.zeros((H, W), int)
pngs = []
order = [n for n in order if L[n].any()]   # 中身の無いレイヤーは作らない
for i, n in enumerate(order):
    m = L[n]; tot += m
    lay = a.copy(); lay[..., 3] = np.where(m, al, 0)
    lay[~m] = 0   # 透明な所は色も 0 にする（ファイルを小さくするため）
    li = Image.fromarray(lay.astype('uint8'), 'RGBA')
    p = f'{out}/{i+1:02d}_{n}.png'; li.save(p); pngs.append((n, li))
    ly = PixelLayer.frompil(li, psd, EN.get(n, f'layer{i+1}'), 0, 0)
    ly._record.tagged_blocks.set_data(Tag.UNICODE_LAYER_NAME, n)   # 日本語の名前（ソフトはこちらを表示）
    psd.append(ly)
    print(n, int(m.sum()))
assert (tot[op] == 1).all(), '重なり・漏れあり'
psd.save(f'{out}/layers.psd')
# 一覧の画像
th = 360; tw = int(W * th / H); cols = 6
sheet = Image.new('RGB', (tw * cols, (th + 30) * 2), 'white')
from PIL import ImageDraw, ImageFont
f = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 22)
dr = ImageDraw.Draw(sheet)
for i, (n, li) in enumerate(pngs):
    c = Image.new('RGBA', li.size, (200, 230, 200, 255)); c.alpha_composite(li)
    x, y = (i % cols) * tw, (i // cols) * (th + 30)
    sheet.paste(c.convert('RGB').resize((tw, th)), (x, y + 30)); dr.text((x + 6, y + 4), f'{i+1:02d} {n}', fill='black', font=f)
sheet.save(f'{out}/preview.png')
print('saved', out)
