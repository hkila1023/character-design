#!/usr/bin/env python3
"""透過 PNG のキャラに「太い外周線（強弱つき）」と、必要なときだけ「白いフチ（ステッカー風）」を後から付ける。

生成 AI は外周線を太く描く指定を落としやすい（2026-12-06 の試作で確認）。
外周線と白フチはシルエット（不透明な部分）から機械的に作れるので、
生成後にこのスクリプトでそろえる。2人とも同じ値で処理すれば太さが必ずそろう。

考え方（CLIP STUDIO・MediBang の講座と同じ）：
  シルエットを選ぶ → 選択範囲を広げる → 線の色で塗る → さらに広げて白で塗る

使い方：
  python3 scripts/sticker_outline.py 入力.png 出力.png [--line 6] [--white 14] [--color 6b3a2e] [--scale 1]
  --line   外周線の基準の太さ [px]（高さ約 870 [px] の立ち絵で 6。MediBang の「太い線」の段に相当）
  --white  白フチの太さ [px]（外周線のさらに外側）。既定は 0＝付けない（2026-12-06 ユーザー決定：
           生成は白フチなし、必要なときだけ付ける。付けるときは 14 が目安）
  --vary   外周線の強弱の強さ（0＝一定の太さ、既定 0.5）。影の側を太く、光の側を細くする。
           太さ＝基準×(1＋vary×cosθ)。θは「外向きの向き」と「影の向き」の角度。0.5 なら 0.5〜1.5 倍
  --light  光の来る向き [度]（画像の上を 90、左を 180。既定 135＝左上から光）。影の側は反対の右下
  --taper  毛先などの細く飛び出た所で線を細くする（入り抜きの代わり）。値は「線を細くし始める
           シルエットの幅 [px]」。既定 24。0 で無効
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
    ap.add_argument("--white", type=float, default=0)
    ap.add_argument("--vary", type=float, default=0.5)
    ap.add_argument("--light", type=float, default=135)
    ap.add_argument("--taper", type=float, default=24)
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
    pad = int(line_r * (1 + max(0.0, a.vary))) + white_r + 4
    h, w = sil.shape
    big = lambda m: np.pad(m, pad)  # noqa: E731

    s = big(sil_filled)
    H, W = s.shape
    # シルエットの外側の距離 [px] と、いちばん近いシルエットの画素の位置
    d, (iy, ix) = ndimage.distance_transform_edt(~s, return_indices=True)

    # ① シルエットの縁の各点での線の太さ（倍率）を作る
    yy, xx = np.mgrid[0:H, 0:W]
    # 外向きの向き：外の各点から、いちばん近い縁の点を引いた向き。縁の点ごとに平均してなめらかにする
    ny = (yy - iy).astype(np.float32); nx = (xx - ix).astype(np.float32)
    ln = np.hypot(ny, nx) + 1e-6
    ny /= ln; nx /= ln
    band = (d > 0) & (d <= line_r + 2)
    acc_y = np.zeros((H, W), np.float32); acc_x = np.zeros((H, W), np.float32); cnt = np.zeros((H, W), np.float32)
    np.add.at(acc_y, (iy[band], ix[band]), ny[band]); np.add.at(acc_x, (iy[band], ix[band]), nx[band])
    np.add.at(cnt, (iy[band], ix[band]), 1)
    sig = max(1.0, line_r * 0.8)
    acc_y = ndimage.gaussian_filter(acc_y, sig); acc_x = ndimage.gaussian_filter(acc_x, sig)
    th = np.deg2rad(a.light)
    light = np.array([-np.sin(th), np.cos(th)])  # 画像座標（y は下向き）での光の来る向き
    shadow_y, shadow_x = -light  # 影の向き＝光の反対
    nl = np.hypot(acc_y, acc_x) + 1e-6
    cos = (acc_y * shadow_y + acc_x * shadow_x) / nl
    factor = 1 + a.vary * cos
    if a.taper > 0:
        # 縁の点の近くでのシルエットの幅（内側の距離の局所最大×2）。細い所ほど線を細くする
        inner = ndimage.distance_transform_edt(s)
        r = max(2, int(round(a.taper * a.scale / 2)))
        local_w = 2 * ndimage.maximum_filter(inner, size=2 * r + 1)
        factor = factor * np.clip(local_w / (a.taper * a.scale), 0.35, 1.0)
    # ② 外の各点は、いちばん近い縁の点の太さを使う
    width = line_r * factor[iy, ix]
    line_a = np.clip(width + 0.5 - d, 0, 1)[..., None]
    white_a = np.clip(width + white_r + 0.5 - d, 0, 1)[..., None]
    if white_r == 0:
        white_a = line_a.copy()
    c = np.array([int(a.color[i:i + 2], 16) / 255 for i in (0, 2, 4)], dtype=np.float32)
    # 下から：白フチ → 外周線 → 元の絵
    rgb = np.ones((H, W, 3), dtype=np.float32)
    rgb = c * line_a + rgb * (1 - line_a)
    if white_r == 0:
        rgb[:] = c  # 白フチなし：線の縁のにじみに白を混ぜない
    al = white_a.copy()
    src = np.zeros((H, W, 4), dtype=np.float32)
    src[pad:pad + h, pad:pad + w] = arr
    sa = src[..., 3:4]
    rgb = src[..., :3] * sa + rgb * (1 - sa)
    al = sa + al * (1 - sa)
    out = np.concatenate([rgb, al], axis=-1)

    Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA").save(a.dst)
    print(f"saved {a.dst}  line={line_r}px vary={a.vary} light={a.light}deg taper={a.taper} white={white_r}px size={W}x{H}")


if __name__ == "__main__":
    main()
