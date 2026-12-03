"""立ち絵の差分（口パク・まばたき）を、元の絵に部分だけ合成して作る。

使い方: python3 make_parts.py base.webp mouth_open.webp eyes_closed.webp outdir
- AI の編集は絵全体の位置や大きさが少しずれるため、差分の絵を元の絵に合わせてから、
  口の周り・目の周りだけを切り取って元の絵に重ねる（差分レイヤーの考え方）。
- 背景は四隅からの塗りつぶしで透明にする（白い無地の背景が前提）。
- 口・目を探す範囲は環境変数 MOUTH_WIN・EYES_WIN（x0,y0,x1,y1。1024 px 四方の座標）で変えられる。
"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage


def gray(im):
    return np.asarray(im.convert("L"), dtype=np.float32) / 255.0


def align(base, var):
    """差分の絵を拡大縮小と平行移動で元の絵に合わせる（黒い線の重なりが最大になる値を探す）。"""
    b = gray(base) < 0.35
    best = None
    for s in np.arange(0.94, 1.065, 0.01):
        size = int(round(1024 * s))
        v = var.resize((size, size), Image.LANCZOS)
        vb = gray(v) < 0.35
        # 元の絵の大きさに切り出す位置を探す（中心からのずれ）
        off = (size - 1024) // 2
        for dy in range(-24, 25, 3):
            for dx in range(-24, 25, 3):
                y0, x0 = off + dy, off + dx
                crop = np.zeros_like(b)
                ys, xs = max(0, -y0), max(0, -x0)
                ye = min(1024, size - y0); xe = min(1024, size - x0)
                if ye <= ys or xe <= xs:
                    continue
                crop[ys:ye, xs:xe] = vb[ys + y0:ye + y0, xs + x0:xe + x0]
                score = (b & crop).sum() / (b | crop).sum()
                if best is None or score > best[0]:
                    best = (score, s, dx, dy)
    score, s, dx, dy = best
    # 細かく詰める
    for s2 in np.arange(s - 0.01, s + 0.011, 0.0025):
        size = int(round(1024 * s2)); off = (size - 1024) // 2
        vb = gray(var.resize((size, size), Image.LANCZOS)) < 0.35
        for dy2 in range(dy - 3, dy + 4):
            for dx2 in range(dx - 3, dx + 4):
                y0, x0 = off + dy2, off + dx2
                crop = np.zeros_like(b)
                ys, xs = max(0, -y0), max(0, -x0)
                ye = min(1024, size - y0); xe = min(1024, size - x0)
                crop[ys:ye, xs:xe] = vb[ys + y0:ye + y0, xs + x0:xe + x0]
                sc = (b & crop).sum() / (b | crop).sum()
                if sc > score:
                    score, s, dx, dy = sc, s2, dx2, dy2
    size = int(round(1024 * s)); off = (size - 1024) // 2
    v = var.convert("RGB").resize((size, size), Image.LANCZOS)
    out = Image.new("RGB", (1024, 1024), (255, 255, 255))
    out.paste(v, (-(off + dx), -(off + dy)))
    return out, (round(float(score), 3), round(float(s), 4), dx, dy)


def diff_box(base, aligned, window, pad=14):
    """探す範囲（window）の中で、2枚の差が大きい場所の外枠（口や目だけが変わった範囲）を求める。"""
    d = np.abs(gray(base) - gray(aligned)) > 0.35
    x0, y0, x1, y1 = window
    m = np.zeros_like(d); m[y0:y1, x0:x1] = True
    d = d & m
    d = ndimage.binary_opening(d, iterations=2)
    lab, n = ndimage.label(d)
    if n == 0:
        return None
    sizes = ndimage.sum(d, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, sz in enumerate(sizes) if sz > 60])
    ys, xs = np.where(keep)
    return (max(0, xs.min() - pad), max(0, ys.min() - pad), min(1024, xs.max() + pad), min(1024, ys.max() + pad))


def paste_region(base, aligned, box, feather=8):
    mask = Image.new("L", base.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius=20, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(aligned, base, mask)


def to_transparent(im, thr=245):
    """四隅とつながった白い背景だけを透明にする（服や目の白は残す）。"""
    a = np.asarray(im.convert("RGB")).astype(int)
    white = (a > thr).all(axis=2)
    lab, _ = ndimage.label(white)
    corners = {lab[0, 0], lab[0, -1], lab[-1, 0], lab[-1, -1]} - {0}
    bg = np.isin(lab, list(corners))
    bg = ndimage.binary_dilation(bg, iterations=1) & (a > 200).all(axis=2)
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    alpha = np.asarray(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.8)))
    rgba = np.dstack([a.astype(np.uint8), alpha])
    return Image.fromarray(rgba, "RGBA")


def main():
    base_p, mouth_p, eyes_p, outdir = sys.argv[1:5]
    os.makedirs(outdir, exist_ok=True)
    base = Image.open(base_p).convert("RGB").resize((1024, 1024))
    report = {}
    parts = {}
    win = {"mouth_open": tuple(map(int, os.environ.get("MOUTH_WIN", "400,520,640,640").split(","))),
           "eyes_closed": tuple(map(int, os.environ.get("EYES_WIN", "300,380,740,560").split(",")))}
    for key, p in (("mouth_open", mouth_p), ("eyes_closed", eyes_p)):
        al, info = align(base, Image.open(p).convert("RGB").resize((1024, 1024)))
        box = diff_box(base, al, win[key])
        report[key] = {"align(score,scale,dx,dy)": info, "box": box}
        parts[key] = (al, box)
    # 4通り：目(開/閉) × 口(閉/開)
    combos = {
        "normal": base,
        "normal_talk": paste_region(base, *parts["mouth_open"]),
        "blink": paste_region(base, *parts["eyes_closed"]),
    }
    combos["blink_talk"] = paste_region(combos["blink"], *parts["mouth_open"])
    for name, im in combos.items():
        t = to_transparent(im)
        t.resize((600, 600), Image.LANCZOS).save(os.path.join(outdir, f"{name}.png"))
    print(report)


if __name__ == "__main__":
    main()
