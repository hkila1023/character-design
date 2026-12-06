#!/usr/bin/env python3
"""透過 PNG のキャラに「太い外周線」と「白いフチ（ステッカー風）」を後から付ける。

生成 AI は外周線を太く描く指定を落としやすい（2026-12-06 の試作で確認）。
外周線と白フチはシルエット（不透明な部分）から機械的に作れるので、
生成後にこのスクリプトでそろえる。2人とも同じ値で処理すれば太さが必ずそろう。

考え方（CLIP STUDIO・MediBang の講座と同じ）：
  シルエットを選ぶ → 選択範囲を広げる → 線の色で塗る → さらに広げて白で塗る

使い方：
  python3 scripts/sticker_outline.py 入力.png 出力.png [--line 6] [--white 14] [--color 6b3a2e] [--scale 1]
  --line   外周線の太さ [px]（1024 [px] 四方の絵で 5〜8 が目安）
  --white  白フチの太さ [px]（外周線のさらに外側）
  --color  外周線の色（16進数。参考元に合わせて赤みのこげ茶が既定）
  --inset  シルエットを内側に削る幅 [px]（背景透過の後の白いにじみ対策。実画像で 2 を確認）
  --scale  太さの倍率（解像度が違う絵をそろえるとき。例：2048 [px] の絵なら 2）
入力は背景が透過していること（Moda の remove_background や make_parts.py で透過にしてから使う）。
"""
import argparse

import numpy as np
from PIL import Image
from scipy import ndimage


def disk(r: int) -> np.ndarray:
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


def grow(mask: np.ndarray, r: int) -> np.ndarray:
    if r <= 0:
        return mask.copy()
    return ndimage.binary_dilation(mask, structure=disk(r))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--line", type=float, default=6)
    ap.add_argument("--white", type=float, default=14)
    ap.add_argument("--color", default="6b3a2e")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--alpha-threshold", type=int, default=128)
    ap.add_argument("--inset", type=float, default=0,
                    help="シルエットを内側に削る幅 [px]。背景透過のあとに残る白っぽいにじみ（ハロー）を消す。実画像では 2 が目安")
    a = ap.parse_args()

    img = Image.open(a.src).convert("RGBA")
    arr = np.asarray(img).astype(np.float32) / 255.0
    alpha = arr[..., 3]
    sil = alpha * 255 >= a.alpha_threshold
    # 小さな穴（腕と体のすき間など）は外周線の対象にしない：穴を埋めたシルエットを使う
    sil_filled = ndimage.binary_fill_holes(sil)
    inset_r = max(0, round(a.inset * a.scale))
    if inset_r:
        # 縁のにじみを削る：削ったシルエットの外は透明にし、外周線がその位置から始まるようにする
        sil_filled = ndimage.binary_erosion(sil_filled, structure=disk(inset_r))
        arr[..., 3] = np.where(sil_filled, arr[..., 3], 0)

    line_r = max(0, round(a.line * a.scale))
    white_r = max(0, round(a.white * a.scale))
    pad = line_r + white_r + 4
    h, w = sil.shape
    big = lambda m: np.pad(m, pad)  # noqa: E731

    s = big(sil_filled)
    # シルエットの外側の距離 [px]（距離変換。縁がなめらかになる）
    d = ndimage.distance_transform_edt(~s)
    H, W = s.shape
    line_a = np.clip(line_r + 0.5 - d, 0, 1)[..., None]
    white_a = np.clip(line_r + white_r + 0.5 - d, 0, 1)[..., None]
    c = np.array([int(a.color[i:i + 2], 16) / 255 for i in (0, 2, 4)], dtype=np.float32)
    # 下から：白フチ → 外周線 → 元の絵
    rgb = np.ones((H, W, 3), dtype=np.float32)
    rgb = c * line_a + rgb * (1 - line_a)
    al = white_a.copy()
    src = np.zeros((H, W, 4), dtype=np.float32)
    src[pad:pad + h, pad:pad + w] = arr
    sa = src[..., 3:4]
    rgb = src[..., :3] * sa + rgb * (1 - sa)
    al = sa + al * (1 - sa)
    out = np.concatenate([rgb, al], axis=-1)

    Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA").save(a.dst)
    print(f"saved {a.dst}  line={line_r}px white={white_r}px size={W}x{H}")


if __name__ == "__main__":
    main()
