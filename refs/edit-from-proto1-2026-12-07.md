# 試作1からの部分修正（2026-12-07）

- 土台：試作1の複製 https://moda.app/canvas/32aef9a3-87a4-43a1-a72d-784f06dcb173 の画像（元の試作1 0ff8468e は残す）
- 道具：Moda canvas_edit_image（kind=edit、nano-banana-pro、2K）。1回 約 43 [クレジット]
- 決まり：1回に1人・1〜3項目だけ。最初と最後に「ほかは一切変えない」を書く（長い指示文は全体の描き直しになり、試作1の良さが崩れる）
- 生成で直らないもの（4回とも）は後処理：2頭身 `scripts/squash_body.py`、外周線 `scripts/sticker_outline.py`
- 向きは試作1のまま（2026-12-07 0:09 ユーザー決定）。といの髪の長さは試作1のまま、上の段だけ短くしてウルフにする（同）
- 確認：`scripts/check_proto.py`（試作1との色・線の太さの差、顔の拡大）

## 修正1：しるべ（左の水色の髪の子）

```
Edit only the girl on the left with sky-blue hair. Keep everything else in the image exactly the same: the girl on the right, the background, the art style, line thickness, colors, pose, face, braid, uniform and proportions.

Changes for the girl on the left:
1. Her hair at the sides of the head: make it fall straight down smoothly. The locks that currently flare outward at ear level become straight vertical locks lying close to the head and shoulders, with every hair end pointing straight down.
2. Her tear mole: move it slightly outward on the same cheek, below and a little outside the outer corner of her eye on the left side of the image, close to the side edge of her face, and make it a small round dot in the same dark reddish-brown as the lineart (#6B3A2E).

Everything not listed above stays exactly as it is now.
```

## 修正2：とい（右のピンクの髪の子）

```
Edit only the girl on the right with pink hair and glasses. Keep everything else in the image exactly the same: the girl on the left, the background, the art style, line thickness, colors, pose, face shape, eyes, uniform colors and proportions.

Changes for the girl on the right:
1. Wolf cut: make the upper layer of her hair shorter and shaggier, a short choppy crown of spiky layers that ends around the ears and cheeks, with a clear step down to the longer thin wispy locks below. Keep the length of the longest locks exactly as it is now.
2. Eyelashes: at the outer corner of each eye, two clearly defined bold upper lashes flicking outward above the lid line, and two small lower lashes at the outer corner of each lower lid.
3. Glasses: a simple black frame made only of the two rectangular rims, one straight bridge and thin temple arms going straight into the hair; the area beside each lens is clean, only hair and skin, with no extra lines.
4. Shirt: her very dark navy shirt is worn untucked, its loose hem hanging below the white jacket over the top of the light gray slacks.

Everything not listed above stays exactly as it is now.
```

## 手順
1. 修正1 → `canvas_screenshot` → `check_proto.py` で試作1と比べる（ずれたらその項目だけ書き直す。修正は画像を上書きするため、各修正の前にキャンバスの複製を作っておく）
2. 修正2 → 同じ確認
3. ユーザーが書き出し画像（PNG）を添付 → 1人ずつ切り分け → `squash_body.py` で2頭身 → `sticker_outline.py` → 前後の比較を報告
