# 委員長（解説役A、仮の名前） 台帳

- 使うチャンネル：バズのワケ（解説役の候補。ユーザー未決定）
- 状態：立ち絵の試作（通常・口開き・目閉じ・目閉じ＋口開きの4枚）済み。未承認
- 更新日：2026-12-03

## 設定（短い版）
- 役割：解説役（しっかり者）
- 性格：まじめだが、褒められると照れる
- 声の候補：VOICEVOX 雨晴はう（やわらかく丁寧）

## 見た目
- SD（2.5頭身）、一般的な二次元アニメ風。黒髪のロング、ぱっつん前髪、細い四角の黒メガネ、紺のブレザー、赤いリボン（差し色 #E2412E）
- 試作で出た絵では、目が黒い点に近い（光の点なし）。よりアニメらしい目にするかはユーザーの判断待ち

## 固定アンカー（生成に使った文。Hugging Face Z-Image-Turbo、seed 342482）
```text
Original chibi SD anime girl character standing portrait for a commentary video, 2.5 heads tall, oversized head, upper body from chest up, front view, centered. Class representative: long straight black hair with blunt bangs, thin rectangular black glasses, sharp calm eyes with two highlights, small closed mouth gentle smile, navy school blazer, white shirt, red ribbon bow #E2412E at the collar, mitten-like simple hands, one hand raised with index finger up as if explaining. Flat cel shading, clean thick black outlines, simple and cute Japanese anime illustration, plain pure white background, no text, no logo.
```

## 差分の作り方（2026-12-03）
- 口開き・目閉じ：FLUX.1-Kontext-Dev（seed 1）に「口だけ開ける」「目だけ閉じる」を指示 → `scripts/make_parts.py` で位置を合わせて口・目の周りだけ合成（位置合わせの一致度 0.97・0.94）
- 出力：normal / normal_talk / blink / blink_talk（600×600 [px]、背景透過 PNG）。画像ファイルはリポジトリに置かない（2026-12-03 にチャットでユーザーに渡した zip）

## 変更履歴
- 2026-12-03：作成（立ち絵の試作）
