"""表情差分の土台（完成版の絵。2頭身にする前の1人ずつの切り出し）を、元の書き出し画像から作り直す。
使い方: python3 make_expression_bases.py base-two-2026-12-07.png 出力フォルダ
- 元の画像：Moda の修正1の控え（https://moda.app/canvas/a428c269-5e86-4bdf-a041-bf136cb54f22）の書き出し 3782×2400 [px]
- しるべ：ほくろを inpaint で消し、半径 2.5 [px] で描き直す（2026-12-07 ユーザー決定 案B）
- とい：シャツの裾を元の形のまま 30 [px] 下へ（同 案A）。まつ毛・眼鏡の上の縁は描き足さない
出力：shirube_base.png・toi_base.png
"""
import sys, os, json, subprocess, tempfile
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); refs = os.path.join(here, '..', 'refs')
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
im = Image.open(src)
assert im.size == (3782, 2400), f'元の画像の大きさが違う：{im.size}（3782×2400 の書き出しを使う）'
tmp = tempfile.mkdtemp()
ops = json.load(open(os.path.join(refs, 'touchup-ops-2026-12-07c.json')))[:2]   # ほくろの消去と描き直し
ops[1]['r'] = 2.5
opsf = os.path.join(tmp, 'ops.json'); json.dump(ops, open(opsf, 'w'))
py = sys.executable
t1 = os.path.join(tmp, 't1.png'); t2 = os.path.join(tmp, 't2.png')
subprocess.run([py, os.path.join(here, 'touchup.py'), src, t1, opsf], check=True)
subprocess.run([py, os.path.join(here, 'hem_shift.py'), src, t1, t2, '30'], check=True)
Image.open(t1).convert('RGB').crop((471, 94, 1696, 2120)).save(os.path.join(out, 'shirube_base.png'))
Image.open(t2).convert('RGB').crop((1821, 94, 3015, 2120)).save(os.path.join(out, 'toi_base.png'))
print('saved', out)
