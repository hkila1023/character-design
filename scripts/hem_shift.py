# シャツの裾を、元の形のまま dy [px] 下へ出す（元の裾の帯を下へ写し、間は y=ROW の行を縦に伸ばして埋める）
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, base, dst, dy = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
o = np.asarray(Image.open(src).convert('RGB')).astype(int)   # 元の絵（形の手本）
im = Image.open(base).convert('RGB'); a = np.asarray(im).copy()
X0, X1, ROW, TOP = 2188, 2585, 1416, 1418
lum = o.mean(axis=2)
# 裾の帯（TOP〜1512）の、紺と線の画素
poly = [(2196, 1414), (2193, 1444), (2300, 1508), (2338, 1452), (2380, 1512), (2574, 1446), (2568, 1414)]
m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255)
band = (np.asarray(m) > 0) & (lum < 120)
band[:TOP] = False
# 裾の下の影（スラックスに落ちる薄い影）
sh = Image.fromarray((band * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))
sh = np.roll(np.asarray(sh), dy + 9, axis=0) / 255.0 * 0.35
slack = (lum > 150)
col = np.array([150, 140, 170])
for c in range(3):
    a[..., c] = np.where(slack, a[..., c] * (1 - sh) + col[c] * sh, a[..., c])
# 間を埋める：行 ROW の紺・線を縦に伸ばす
rowmask = lum[ROW, X0:X1] < 120
for y in range(TOP, TOP + dy + 30):
    a[y, X0:X1][rowmask] = o[ROW, X0:X1][rowmask]
# 裾の帯を dy 下へ
ys, xs = np.nonzero(band)
a[ys + dy, xs] = o[ys, xs]
Image.fromarray(a.astype('uint8')).save(dst)
print('saved', dst)
