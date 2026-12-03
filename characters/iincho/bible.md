# 委員長（解説役A、仮の名前） 台帳

- 使うチャンネル：バズのワケ（解説役の候補。ユーザー未決定）
- 状態：SD・美少女ゲーム風の元の立ち絵（通常）を作成済み。参考画像の特徴を入れた指示文での描き直しと、口パク・まばたきの差分は未作成（Hugging Face の無料枠の上限のため保留）。未承認
- 更新日：2026-12-04

## 方針（ユーザー指示 2026-12-03）
- 使うのは SD キャラ（23:36）
- 塗りは萌えキャラ・美少女ゲーム風（グラデーションを使う）（23:32）
- いわゆるエロゲー（全年齢版もある美少女ゲーム）の SD キャラを参考にする（23:44）。参考画像 7 枚の特徴は `refs/sd-style.md`
- AI感を抜く指定（手順書 7-3）も使う（23:39）
- 実在のイラストレーター名を指示文に入れて作風をまねることはしない
- 黒髪と地味な眼鏡（細い四角の眼鏡）はやめる（2026-12-04 00:17）。代わりの髪色・眼鏡の有無は未決定

## 設定（短い版）
- 役割：解説役（しっかり者）
- 性格：まじめだが、褒められると照れる
- 声の候補：VOICEVOX 雨晴はう（やわらかく丁寧）

## 次に使う指示文（未生成。refs/sd-style.md ＋ 7-3 を反映。※黒髪・眼鏡の部分は 2026-12-04 の方針で差し替えが必要）
```text
Original chibi SD anime girl, about 2.5 heads tall, Japanese bishoujo game SD sprite style, full body standing, front view with slight head tilt, small closed-mouth smile. Class representative: long voluminous black hair split into large flowing pointed locks that spread wider than the body, hair color gradient from black at the top to warm dark brown at the tips, scattered soft pale oval highlight spots on the hair, neat blunt bangs, thin rectangular glasses, very large vertically long eyes placed low on the round face, crimson irises with vertical gradient from dark top to bright bottom, one big white catchlight and one small sparkle, thick upper lash line, light blush with small diagonal hatch lines on the cheeks, navy blazer, white shirt, big red ribbon bow, pleated skirt, small hands, tiny feet. Thin reddish-brown lineart with natural line-weight variation, flat base colors with one soft cel shadow tinted purple-pink and a few gentle gradients, thick white sticker outline around the whole character, no rim light, no bloom, pure white #FFFFFF background, no text, no logo, wholesome.
```
- 口パク・まばたきの差分を作るときは、顏が大きく写る「腰から上」の版も作る（全身だと口と目が小さく、合成の精度が落ちる）

## これまでの版
- SD・美少女ゲーム風（参考画像の前）：Hugging Face Z-Image-Turbo、seed 943333。Canva media MAHcrgh-LEg
- 美少女ゲーム風・普通の頭身：seed 613416（差分 4 枚も作成）
- SD・点の目：seed 342482

## 差分
- 作り方：手順書の 7-2。FLUX.1-Kontext-Dev（seed 1）に「口だけ開ける」「目だけ閉じる（まつ毛あり）」を指示 → `scripts/make_parts.py`
- 2026-12-03 23時台：Hugging Face の ZeroGPU の無料枠を使い切った。Canva の画像編集は絵全体を描き直し 200 [px] の縮小版しか返らないため差分には使えない
