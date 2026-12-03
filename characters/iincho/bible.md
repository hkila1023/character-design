# 委員長（解説役A、仮の名前） 台帳

- 使うチャンネル：バズのワケ（解説役の候補。ユーザー未決定）
- 状態：美少女ゲーム風の立ち絵の試作（通常・口開き・目閉じ・目閉じ＋口開きの4枚）済み。未承認
- 更新日：2026-12-03

## 方針（ユーザー指示 2026-12-03 23:32）
- もっと萌えキャラっぽく、美少女ゲームのように。色の塗りはグラデーションも使う
- ユーザーは雰囲気の例として実在のイラストレーター名を挙げたが、名前を指示文に入れて作風をまねることはしない。美少女ゲームの立ち絵に共通する特徴（大きく光る目、グラデーションの塗り、つやのある髪、柔らかい影）を言葉で指定する

## 設定（短い版）
- 役割：解説役（しっかり者）
- 性格：まじめだが、褒められると照れる
- 声の候補：VOICEVOX 雨晴はう（やわらかく丁寧）

## 見た目
- 胸から上の立ち絵、美少女ゲーム風。黒髪のロング（青紫のつや）、ぱっつん前髪、細い黒のメガネ、赤から琥珀色のグラデーションの大きな目、紺のブレザー、赤いリボン
- 気になる点：メガネのつるの形が少し不自然。立てた指の手が2本指に見える

## 固定アンカー（2026-12-03 美少女ゲーム風。Hugging Face Z-Image-Turbo、seed 613416）
```text
Original Japanese visual novel (bishoujo game) style character sprite, cute moe anime girl, bust-up from chest up, front view, centered, slight head tilt, gentle smile with closed mouth. Class representative: long glossy straight black hair with soft blue-violet gradient highlights and shiny hair sheen, neat blunt bangs, thin rectangular black glasses, large sparkling eyes with deep crimson-to-amber gradient irises, multiple layered catchlights and soft lower-lid shine, light blush on cheeks, navy school blazer with soft gradient shading, white shirt, red ribbon bow at the collar, one hand raised with index finger up as if explaining. Polished anime coloring with smooth gradients, soft cel shading with airbrushed blending, rim light, clean thin lineart, high quality galge character art, wholesome and non-sexual, plain pure white background, no text, no logo.
```

## 差分の作り方（2026-12-03）
- 口開き・目閉じ：FLUX.1-Kontext-Dev（seed 1）に「口だけ開ける」「目だけ閉じる（まつ毛あり）」を指示 → `scripts/make_parts.py`（MOUTH_WIN=420,470,620,580、EYES_WIN=310,330,720,470）で口・目の周りだけ合成。位置合わせの一致度 0.99・0.98
- 出力：normal / normal_talk / blink / blink_talk（600×600 [px]、背景透過 PNG）。画像ファイルはリポジトリに置かない（2026-12-03 にチャットで zip を渡した）

## 履歴
- 2026-12-03：SD（2.5頭身）・点の目の版を試作（seed 342482）→ 同日、美少女ゲーム風に作り直し
