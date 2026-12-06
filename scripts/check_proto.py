#!/usr/bin/env python3
"""試作の画像どうしを同じ基準で比べる（色・線の太さ）。

使い方:
  python3 scripts/check_proto.py 基準.png 比較1.png [比較2.png ...] [--crop x0,y0,x1,y1]
    --crop  比べる範囲（タイトルや色見本を除くため。全画像に同じ範囲を使う）
出力：肌・白い布・水色の髪・ピンクの髪・白い布の影・肌の影の平均 RGB、
      線（暗い画素の横の連なり）の太さの平均・中央値・90% 点、線の色。基準との差も出す。
注意：画像の大きさ（人物が写る大きさ）が違うと線の太さは比べられない。同じ大きさの画像どうしで比べる。
"""
import sys
import numpy as np
from PIL import Image

MASKS = {
    'skin': lambda r, g, b: (r > 235) & (g > 200) & (g < 238) & (b > 175) & (b < 225) & (r - b > 25) & (r - b < 60),
    'white': lambda r, g, b: (r > 238) & (g > 238) & (b > 238),
    'blue_hair': lambda r, g, b: (b > r + 15) & (b > 200) & (r > 140),
    'pink_hair': lambda r, g, b: (r > 220) & (r - g > 40) & (r - b > 15),
    'white_shadow': lambda r, g, b: (r > 200) & (g > 200) & (b > 200) & (b - g > 4) & (r + g + b < 700),
    'skin_shadow': lambda r, g, b: (r > 235) & (g > 180) & (g < 215) & (b > 160) & (b < 210) & (r - b > 30),
}


def stats(path, crop):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    if crop:
        x0, y0, x1, y1 = crop
        a = a[y0:y1, x0:x1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    out = {}
    for k, f in MASKS.items():
        m = f(r, g, b)
        out[k] = a[m].mean(0).round().astype(int).tolist() if m.sum() > 50 else None
    dark = (r + g + b) < 330
    runs = []
    for y in range(0, a.shape[0], 3):
        row = dark[y]
        x = 0
        while x < len(row):
            if row[x]:
                s = x
                while x < len(row) and row[x]:
                    x += 1
                if x - s < 15:
                    runs.append(x - s)
            x += 1
    runs = np.array(runs) if runs else np.array([0])
    out['line'] = [round(float(runs.mean()), 2), int(np.median(runs)), int(np.percentile(runs, 90))]
    out['line_color'] = a[dark].mean(0).round().astype(int).tolist() if dark.any() else None
    return out


def main():
    args = sys.argv[1:]
    crop = None
    if '--crop' in args:
        i = args.index('--crop')
        crop = [int(v) for v in args[i + 1].split(',')]
        del args[i:i + 2]
    if len(args) < 1:
        raise SystemExit(__doc__)
    base = stats(args[0], crop)
    print('基準', args[0])
    for k, v in base.items():
        print(f'  {k:13s} {v}')
    for p in args[1:]:
        s = stats(p, crop)
        print('比較', p)
        for k, v in s.items():
            d = ''
            if v and base.get(k) and k != 'line':
                d = '  差 ' + str([x - y for x, y in zip(v, base[k])])
            elif k == 'line':
                d = f'  差（平均） {round(v[0] - base[k][0], 2)}'
            print(f'  {k:13s} {v}{d}')


if __name__ == '__main__':
    main()
