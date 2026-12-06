#!/usr/bin/env python3
"""体を縦に縮めて頭身を直す（例：約 2.3 頭身 → 2 頭身）。

1枚に1人が立っている、背景が無地の画像を前提にする。
- 頭の上端・足の下端は背景との差から自動で求める
- あごの高さ（--chin）だけは人が見て与える（px。元の画像の座標）
- 靴（下から --keep-bottom の割合）はそのまま残し、あご〜靴の上の帯だけを縦に縮める
- 頭の高さ : あごより下の高さ = 1 : --ratio（既定 1.0 ＝ 2 頭身）になるよう縮める率を決める

使い方:
  python3 scripts/squash_body.py in.png out.png --chin 820
  python3 scripts/squash_body.py in.png out.png --chin 820 --start 900 --keep-bottom 0.12
    --start    縮める帯の上端（既定はあご。首・襟の形を保ちたいときは少し下げる）
    --dry-run  計算だけ表示して書き出さない

弱い点：縦だけ縮めるため、丸い物（星・ボタン・靴以外）が少し横長になる。
長い髪は体と一緒に縮むので、毛先の位置も上がる。
"""
import argparse
from PIL import Image
import numpy as np


def bbox_rows(a, bg, tol):
    d = np.abs(a[..., :3].astype(int) - np.array(bg)).max(axis=2)
    m = d > tol
    if a.shape[2] == 4:
        m &= a[..., 3] > 16
    rows = np.where(m.any(axis=1))[0]
    return int(rows[0]), int(rows[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('--chin', type=int, required=True)
    ap.add_argument('--start', type=int, default=None)
    ap.add_argument('--ratio', type=float, default=1.0)
    ap.add_argument('--keep-bottom', type=float, default=0.10)
    ap.add_argument('--tol', type=int, default=18)
    ap.add_argument('--dry-run', action='store_true')
    o = ap.parse_args()

    im = Image.open(o.src)
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    a = np.asarray(im)
    h, w = a.shape[:2]
    corners = [a[2, 2, :3], a[2, w - 3, :3], a[h - 3, 2, :3], a[h - 3, w - 3, :3]]
    bg = tuple(int(v) for v in np.median(np.array(corners), axis=0))
    top, bottom = bbox_rows(a, bg, o.tol)
    chin = o.chin
    start = o.start if o.start is not None else chin
    head = chin - top
    body = bottom - chin
    keep = int(round(body * o.keep_bottom))
    band_end = bottom - keep
    band = band_end - start
    target_body = head * o.ratio
    new_band = int(round(band - (body - target_body)))
    print(f'size {w}x{h} bg {bg} top {top} chin {chin} bottom {bottom}')
    print(f'head {head} body {body} -> heads {(bottom - top) / head:.2f}')
    print(f'squash rows {start}-{band_end} ({band}px) -> {new_band}px, factor {new_band / band:.3f}')
    if new_band <= 0 or new_band >= band:
        raise SystemExit('縮める必要がない、または縮める帯が足りない（--start・--keep-bottom を見直す）')
    if o.dry_run:
        return
    upper = im.crop((0, 0, w, start))
    mid = im.crop((0, start, w, band_end)).resize((w, new_band), Image.LANCZOS)
    lower = im.crop((0, band_end, w, h))
    out = Image.new(im.mode, (w, h - (band - new_band)), bg + ((255,) if im.mode == 'RGBA' else ()))
    out.paste(upper, (0, 0)); out.paste(mid, (0, start)); out.paste(lower, (0, start + new_band))
    out.save(o.dst)
    nb = bottom - (band - new_band)
    print(f'saved {o.dst} {out.size[0]}x{out.size[1]} heads {(nb - top) / head:.2f}')


if __name__ == '__main__':
    main()
