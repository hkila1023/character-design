# 委員長（解説役A、仮の名前） 台帳

- 使うチャンネル：バズのワケ（解説役の候補。ユーザー未決定）
- 状態：SD（2.5頭身）・美少女ゲーム風の元の立ち絵（通常）を作成。口パク・まばたきの差分は未作成（無料枠の上限のため保留）。未承認
- 更新日：2026-12-03

## 方針（ユーザー指示 2026-12-03）
- 使うのは SD キャラ（頭身が低いデフォルメ）。23:36 の指示
- 塗りは萌えキャラ・美少女ゲーム風（グラデーションを使う）。23:32 の指示
- ユーザーは雰囲気の例として実在のイラストレーター名を挙げたが、名前を指示文に入れて作風をまねることはしない。美少女ゲームの立ち絵に共通する特徴（大きく光る目、グラデーションの塗り、つやのある髪、柔らかい影）を言葉で指定する

## 設定（短い版）
- 役割：解説役（しっかり者）
- 性格：まじめだが、褒められると照れる
- 声の候補：VOICEVOX 雨晴はう（やわらかく丁寧）

## 見た目
- SD（2.5頭身）、腰から上。黒髪のロング（青紫のつや）、ぱっつん前髪、黒の四角いメガネ、赤から琥珀色のグラデーションの大きな目、紺のブレザー、赤いリボン、指を1本立てて説明するポーズ

## 固定アンカー（採用候補。Hugging Face Z-Image-Turbo、seed 943333、1024×1024）
```text
Original chibi SD anime girl, super deformed 2.5 heads tall, oversized head and small body, cute moe Japanese bishoujo game style coloring, upper body from waist up, front view, centered, slight head tilt, gentle smile with closed mouth. Class representative: long glossy straight black hair with soft blue-violet gradient highlights and shiny hair sheen, neat blunt bangs, thin rectangular black glasses, very large sparkling eyes with crimson-to-amber gradient irises and multiple layered catchlights, light blush on cheeks, navy school blazer with soft gradient shading, white shirt, red ribbon bow at the collar, small round hand raised with index finger up as if explaining. Polished anime coloring with smooth gradients, soft cel shading with airbrushed blending, rim light, clean lineart, wholesome and cute, plain pure white background, no text, no logo.
```
- 元の絵は Canva にも取り込み済み（media MAHcrgh-LEg）。Hugging Face の画像の URL は一時的なので、再利用はこちらを使う

## 差分（未作成）
- 作り方：手順書の 7-2。FLUX.1-Kontext-Dev に「口だけ開ける」「目だけ閉じる（まつ毛あり）」を seed 1 で指示 → `scripts/make_parts.py`
- 2026-12-03 23時台：Hugging Face の ZeroGPU の無料枠（1日の上限）を使い切り、Kontext が動かなかった。Canva の画像編集は、絵全体を描き直してしまい（顔の大きさが変わる）、返ってくる画像も 200 [px] の縮小版だけだったため差分には使えない。Canva のクレジットも上限
- 次：Hugging Face の無料枠が戻ったら（1日ごと）、上の手順で差分を作る

## 履歴
- 2026-12-03：SD・点の目の版（seed 342482）→ 美少女ゲーム風の普通の頭身（seed 613416。差分4枚も作成）→ SD・美少女ゲーム風（seed 943333）に決定
