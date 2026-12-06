#!/usr/bin/env python3
"""無地の背景（四隅の色）を、外側からつながっている部分だけ透明にする。
使い方: python3 scripts/flat_bg_to_alpha.py in.png out.png [--tol 14]
キャラの中の背景に似た色（白い服など）は、外側とつながっていなければ残る。
"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage

ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--tol', type=int, default=14)
o = ap.parse_args()
im = Image.open(o.src).convert('RGB'); a = np.asarray(im).astype(int)
h, w = a.shape[:2]
bg = np.median(np.array([a[2, 2], a[2, w - 3], a[h - 3, 2], a[h - 3, w - 3]]), axis=0)
near = np.abs(a - bg).max(axis=2) <= o.tol
lab, _ = ndimage.label(near)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bgmask = np.isin(lab, list(edge))
alpha = np.where(bgmask, 0, 255).astype(np.uint8)
out = im.convert('RGBA'); out.putalpha(Image.fromarray(alpha)); out.save(o.dst)
print('saved', o.dst, 'bg', bg.astype(int).tolist(), 'transparent %.1f%%' % (100 * bgmask.mean()))
