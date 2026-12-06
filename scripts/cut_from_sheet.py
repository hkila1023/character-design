#!/usr/bin/env python3
"""灰色などの単色背景に並んだキャラ（既存の白フチ付きでも可）を、1人ずつ透過 PNG に切り出す。

2026-12-06：Moda の試作（2人を1枚に描いた絵）で sticker_outline.py を試すために作成。
  1. 画像の外周につながる「明るく彩度の低い画素」（背景の灰色と既存の白フチ）を背景とみなす
  2. 残った大きな塊を1人ずつ切り出す（小さな塊＝透かし文字などは捨てる）
  3. それでも外側に残る白っぽい画素（白フチの残り）をはがす
使い方：python3 scripts/cut_from_sheet.py 入力.png 出力の頭 [--min-area 20000]
  → 出力の頭0.png、出力の頭1.png …（左から順）
弱い点：背景が柄や濃い色のとき、キャラの外周に線がない絵では使えない。
"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("prefix")
    ap.add_argument("--min-area", type=int, default=20000)
    ap.add_argument("--pad", type=int, default=40)
    a = ap.parse_args()
    img = np.asarray(Image.open(a.src).convert("RGB"))
    c = img.astype(int); lum = c.mean(2); sat = c.max(2) - c.min(2)
    light = (lum >= 200) & (sat <= 18)
    lab, _ = ndimage.label(light)
    edge = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    fg = ndimage.binary_opening(~np.isin(lab, list(edge)), iterations=1)
    lab2, n = ndimage.label(fg)
    sizes = ndimage.sum(fg, lab2, range(1, n + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s > a.min_area]
    keep.sort(key=lambda i: np.where(lab2 == i)[1].min())
    for k, i in enumerate(keep):
        m = ndimage.binary_fill_holes(lab2 == i)
        # 外側に残る白っぽい画素（白フチの残り）をはがす
        whiteish = m & (lum >= 190) & (sat <= 30)
        reach = ndimage.binary_dilation(~m)
        wl, _ = ndimage.label(whiteish)
        t = np.unique(wl[reach & whiteish]); t = t[t > 0]
        m = ndimage.binary_opening(m & ~np.isin(wl, t), iterations=2)
        l3, n3 = ndimage.label(m); s3 = ndimage.sum(m, l3, range(1, n3 + 1))
        m = ndimage.binary_fill_holes(l3 == (np.argmax(s3) + 1))
        ys, xs = np.where(m)
        y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        rgba = np.dstack([img, (m * 255).astype(np.uint8)])[y0:y1 + 1, x0:x1 + 1]
        p = a.pad
        out = np.zeros((rgba.shape[0] + 2 * p, rgba.shape[1] + 2 * p, 4), np.uint8)
        out[p:-p, p:-p] = rgba
        Image.fromarray(out).save(f"{a.prefix}{k}.png")
        print(f"saved {a.prefix}{k}.png {out.shape[1]}x{out.shape[0]}")


if __name__ == "__main__":
    main()
