#!/usr/bin/env python3
"""生成した絵に、小さな描き足し・消しを座標で加える（クレジットなしの後処理）。

使い方:
  python3 scripts/touchup.py in.png out.png ops.json
ops.json は操作の配列。座標は元の画像の px。色は "#RRGGBB"（省略時は線画の色 #6B3A2E）。
  {"op":"erase_circle","c":[x,y],"r":6}                 周り（半径 r+3〜r+6 の輪）の色の中央値で塗りつぶす（ほくろ・余計な点を消す）
  {"op":"dot","c":[x,y],"r":3,"color":"#6B3A2E"}       丸い点（ほくろ）
  {"op":"stroke","pts":[[x,y],...],"w":4,"taper":true} 線。taper=true で両端を細くする（まつ毛・髪の線）
  {"op":"fill","pts":[[x,y],...],"color":"#1C2333","outline":3}  多角形を塗り、外周を線画の色で縁取る（シャツの裾など）。"open_top":true で最初の辺（pts[0]→pts[1]）は縁取らない
  {"op":"erase_poly","pts":[[x,y],...]}                 多角形の中を周りの色の中央値で塗る（反射の線など細い線を消す）
  {"op":"inpaint","circles":[[x,y,r],...],"polys":[[[x,y],...],...],"lines":[[[x,y],...,w],...]}
        指定した範囲を周りの絵から埋める（OpenCV の inpaint。肌のグラデーションの上の点や線を、輪の跡を残さず消す）
  どの描画にも "soft":px を付けると、描いた部分のふちを px だけぼかしてなじませる
描画は 4 倍の大きさで描いてから縮めて、線のふちをなめらかにする。
"""
import json
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

LINE = '#6B3A2E'
SS = 4


def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ring_median(a, cx, cy, r0, r1):
    h, w = a.shape[:2]
    yy, xx = np.ogrid[:h, :w]
    d = np.hypot(xx - cx, yy - cy)
    m = (d >= r0) & (d <= r1)
    return tuple(int(v) for v in np.median(a[m][:, :3], axis=0))


def poly_ring_median(a, pts, pad=4):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1 = max(min(xs) - pad, 0), min(max(xs) + pad, a.shape[1] - 1)
    y0, y1 = max(min(ys) - pad, 0), min(max(ys) + pad, a.shape[0] - 1)
    mask = Image.new('L', (a.shape[1], a.shape[0]), 0)
    ImageDraw.Draw(mask).polygon([tuple(p) for p in pts], fill=255)
    mk = np.asarray(mask) > 0
    box = np.zeros_like(mk); box[y0:y1 + 1, x0:x1 + 1] = True
    ring = box & ~mk
    return tuple(int(v) for v in np.median(a[ring][:, :3], axis=0))


def main():
    src, dst, opsf = sys.argv[1:4]
    im = Image.open(src).convert('RGBA')
    ops = json.load(open(opsf))
    for o in ops:
        a = np.asarray(im)
        layer = Image.new('RGBA', (im.width * SS, im.height * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        k = o['op']
        if k == 'inpaint':
            import cv2
            m = Image.new('L', im.size, 0); md = ImageDraw.Draw(m)
            for x, y, r in o.get('circles', []):
                md.ellipse([x - r, y - r, x + r, y + r], fill=255)
            for poly in o.get('polys', []):
                md.polygon([tuple(p) for p in poly], fill=255)
            for ln in o.get('lines', []):
                *pts, w = ln
                md.line([tuple(p) for p in pts], fill=255, width=int(w))
            rgb = cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2BGR)
            out = cv2.inpaint(rgb, np.asarray(m), o.get('radius', 5), cv2.INPAINT_TELEA)
            alpha = im.getchannel('A')
            im = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)).convert('RGBA')
            im.putalpha(alpha)
            continue
        if k == 'erase_circle':
            (cx, cy), r = o['c'], o['r']
            col = ring_median(a, cx, cy, r + 3, r + 6)
            d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=col + (255,))
        elif k == 'dot':
            (cx, cy), r = o['c'], o['r']
            d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=hexrgb(o.get('color', LINE)) + (255,))
        elif k == 'stroke':
            pts = o['pts']; w = o.get('w', 3); col = hexrgb(o.get('color', LINE)) + (255,)
            n = len(pts) - 1
            for i in range(n):
                t0, t1 = i / n, (i + 1) / n
                f = (lambda t: max(0.25, 1 - abs(2 * t - 1))) if o.get('taper', True) else (lambda t: 1)
                ww = max(1, int(round(w * SS * (f(t0) + f(t1)) / 2)))
                p0 = (pts[i][0] * SS, pts[i][1] * SS); p1 = (pts[i + 1][0] * SS, pts[i + 1][1] * SS)
                d.line([p0, p1], fill=col, width=ww)
                d.ellipse([p1[0] - ww / 2, p1[1] - ww / 2, p1[0] + ww / 2, p1[1] + ww / 2], fill=col)
        elif k == 'fill':
            pts = [(x * SS, y * SS) for x, y in o['pts']]
            d.polygon(pts, fill=hexrgb(o['color']) + (255,))
            if o.get('outline', 0):
                ring = pts[1:] + [pts[0]] if o.get('open_top') else pts + [pts[0]]
                d.line(ring, fill=hexrgb(o.get('line_color', LINE)) + (255,), width=int(o['outline'] * SS), joint='curve')
        elif k == 'wedge':
            # まつ毛など：根元が太く先が尖る、曲がった三角形（2次ベジェの中心線 base→ctrl→tip、根元の半幅 hw）
            (bx, by), (cx, cy), (tx, ty) = o['base'], o['ctrl'], o['tip']; hw = o['hw']
            N = 24; L = []; R = []
            for i in range(N + 1):
                t = i / N
                x = (1 - t) ** 2 * bx + 2 * (1 - t) * t * cx + t * t * tx
                y = (1 - t) ** 2 * by + 2 * (1 - t) * t * cy + t * t * ty
                dx = 2 * (1 - t) * (cx - bx) + 2 * t * (tx - cx); dy = 2 * (1 - t) * (cy - by) + 2 * t * (ty - cy)
                n = (dx * dx + dy * dy) ** 0.5 or 1; nx, ny = -dy / n, dx / n
                w = hw * (1 - t) ** o.get('power', 1.3)
                L.append(((x + nx * w) * SS, (y + ny * w) * SS)); R.append(((x - nx * w) * SS, (y - ny * w) * SS))
            d.polygon(L + R[::-1], fill=hexrgb(o.get('color', LINE)) + (255,))
        elif k == 'erase_poly':
            col = poly_ring_median(a, o['pts'])
            d.polygon([(x * SS, y * SS) for x, y in o['pts']], fill=col + (255,))
        else:
            raise SystemExit('unknown op ' + k)
        layer = layer.resize(im.size, Image.LANCZOS)
        if o.get('soft'):
            al = layer.getchannel('A').filter(ImageFilter.GaussianBlur(o['soft']))
            # 透明部分の黒が混ざって縁に暗い線が出ないよう、色は一色で埋めてから透明度だけぼかす
            layer = Image.new('RGBA', im.size, hexrgb(o.get('color', LINE)) + (0,))
            layer.putalpha(al)
        im = Image.alpha_composite(im, layer)
    im.save(dst)
    print('saved', dst, len(ops), 'ops')


if __name__ == '__main__':
    main()
