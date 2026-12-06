# 委員長（解説役A、仮の名前） 台帳

- 使うチャンネル：バズのワケ（解説役の候補。ユーザー未決定）
- 状態：（2026-12-06）案3に決定し、固定アンカーは 14:47 の修正まで反映済み。新しい固定アンカーでの画像は未生成。以下は 2026-12-03 時点の古い状態 → SD・美少女ゲーム風の元の立ち絵（通常）を作成済み。参考画像の特徴を入れた指示文での描き直しと、口パク・まばたきの差分は未作成（Hugging Face の無料枠の上限のため保留）。未承認
- 更新日：2026-12-06

## 方針（ユーザー指示 2026-12-03）
- 使うのは SD キャラ（23:36）
- 塗りは萌えキャラ・美少女ゲーム風（グラデーションを使う）（23:32）
- いわゆるエロゲー（全年齢版もある美少女ゲーム）の SD キャラを参考にする（23:44）。参考画像 7 枚の特徴は `refs/sd-style.md`
- AI感を抜く指定（手順書 7-3）も使う（23:39）
- 実在のイラストレーター名を指示文に入れて作風をまねることはしない
- 黒髪と地味な眼鏡（細い四角の眼鏡）はやめる（2026-12-04 00:17）
- 試作3案から案3（水色〜銀の髪・片側の三つ編み＋星のヘアピン・眼鏡なし・すみれ色の目）に決定（2026-12-05 00:20）。→ 2026-12-06 13:59 に、頭のヘアピンはなくし三つ編みの先の星だけ、目はピンク（相方の髪の色）に変更
- 試作は不要。画像の生成はユーザーが指示するまで行わない（2026-12-05 00:20）
- 生成する絵は白フチなし。白フチは必要なときだけスクリプトで付ける（2026-12-06 14:47。相方も同じ）
- 瞳に ✦ を入れない（2026-12-05 01:28）。各目に大きな白い光を1つだけ入れる
- 制服が地味。アニメ・ゲームのかわいい制服を調べて直す（2026-12-05 01:28。調査は refs/uniform-research.md）。→ 2026-12-05 01:30「相方とどちらにも合う制服を考える」。案は refs/uniform-shared.md（2026-12-06 14:41 承認）

## 設定（短い版）
- 役割：解説役（しっかり者）
- 性格：まじめだが、褒められると照れる
- 声の候補：VOICEVOX 雨晴はう（やわらかく丁寧）

## 固定アンカー（案3。2026-12-06 14:47 の修正を反映。未生成）
```text
Original chibi SD anime girl, about 2.5 heads tall, Japanese bishoujo game SD sprite style, drawn exactly like the reference SD sprite style (refs/sd-style.md). Class representative: long pale sky-blue hair (#A9CBE6) reaching her waist, fading to silver (#D8DEE6) at the tips, one braid on her left side (viewer's right) ending with a small yellow star-shaped hair tie (#F2C744) at the braid tip, no other hair accessories, neat bangs, hair built from large flowing pointed locks, no glasses, a small tear mole under her left eye (same side as the braid), very large vertically long eyes placed low on the round face, pink irises (#F4A9BE) with vertical gradient from deep rose (#D9667F) at the top to light pink at the bottom, one big white catchlight in each eye and no star-shaped or sparkle highlights, thick upper lash line, light blush with small diagonal hatch lines on the cheeks. White sailor school uniform with no jacket: white sailor blouse (#FAFAF7) with a large white sailor collar trimmed with two thin charcoal-gray stripes (#4A4A58), small gray star school emblem on the chest, pink scarf tied in a knot (#EE8FAA), light gray pleated skirt (#D8D8E0) with one charcoal stripe near the hem, black knee socks (#2A2A33), dark brown loafers (#5B3A29), no armband. Lineart: thick outer contour line around the silhouette, bold lines around each part (hair, face, clothes), very thin and lighter lines for hair strands and fabric wrinkles, clear line-weight variation (thicker on the shadow side and at overlaps, thinner on the lit side, tapering at the ends), warm reddish-brown line color, soft lavender-gray cel shadows (#E4E0EC) on the white fabric, no white sticker outline, plain flat light background, small hands, tiny feet.
```
- 色の値は試作の見た目から Claude が仮に決めたもの（ユーザー未確認）
- 三つ編みと涙ボクロは本人の左側（向かって右）（2026-12-06 14:13 決定）

## 旧・黒髪案の指示文（使わない。refs/sd-style.md ＋ 7-3 を反映。※黒髪・眼鏡の部分は 2026-12-04 の方針で差し替えが必要）
```text
Original chibi SD anime girl, about 2.5 heads tall, Japanese bishoujo game SD sprite style, full body standing, front view with slight head tilt, small closed-mouth smile. Class representative: long voluminous black hair split into large flowing pointed locks that spread wider than the body, hair color gradient from black at the top to warm dark brown at the tips, scattered soft pale oval highlight spots on the hair, neat blunt bangs, thin rectangular glasses, very large vertically long eyes placed low on the round face, crimson irises with vertical gradient from dark top to bright bottom, one big white catchlight and one small sparkle, thick upper lash line, light blush with small diagonal hatch lines on the cheeks, navy blazer, white shirt, big red ribbon bow, pleated skirt, small hands, tiny feet. Thin reddish-brown lineart with natural line-weight variation, flat base colors with one soft cel shadow tinted purple-pink and a few gentle gradients, thick white sticker outline around the whole character, no rim light, no bloom, pure white #FFFFFF background, no text, no logo, wholesome.
```
- 口パク・まばたきの差分を作るときは、顏が大きく写る「腰から上」の版も作る（全身だと口と目が小さく、合成の精度が落ちる）

## 試作（2026-12-04 00時台。黒髪・地味な眼鏡をやめた3案。2026-12-05 に案3を選択）
- 置き場所：Moda のキャンバス「委員長 試作（黒髪・眼鏡なし案）2026-12-04」 https://moda.app/canvas/c80a1b49-62e4-43b3-aeb7-a50ae5ca827e （非公開。1案につき1ページ）
- 道具：Moda canvas_edit_image（nano-banana-lite）。Canva はクレジット上限、Hugging Face は ZeroGPU の無料枠の上限のため使えなかった
- 指示文：上の「次に使う指示文」をもとに、髪・眼鏡・目の色だけを差し替え、7-3 の AI感を抜く部品を足した
  - 案1：ミルクティー色の髪（毛先はキャラメル色）のハーフアップ＋赤いリボン、眼鏡なし、琥珀色の目
  - 案2：淡いピンクの髪のツーサイドアップ＋紺のリボン、赤い丸眼鏡、緑の目
  - 案3：水色〜銀の髪、片側の三つ編み＋星のヘアピン、眼鏡なし、すみれ色の目
- 結果：3案とも光の点のある目になった。頭身は約 3 で、指定の 2.5 より少し高い。案3はブレザーがほぼ黒になった（紺の指定とずれた）

## 2人の試作
- 2人の試作（2026-12-06 13時台）：Moda のキャンバス「委員長と相方 2人の試作 2026-12-06」 https://moda.app/canvas/8efa0dfa-73f2-4266-b55c-4f2e59e17744 （非公開。1回の生成で2人を1枚に描き、画風をそろえた）
  - 結果：2人の画風（顔の形・目の大きさ・線・塗り）はそろった。委員長の髪が肩より長くなった（→ 13:59 この長さで決定）、三つ編みの先にも星が付いた、リボンタイがスカーフ結びになった、白い短いジャケットとセーラー服の区別がつかない。相方のジト目は弱め（まぶたの下がり方が小さい）、ジャケットの丈が腰まであり短くない、結び目は向かって左（本人の右）に付いた。頭身は 2.5 より少し高い

## これまでの版
- SD・美少女ゲーム風（参考画像の前）：Hugging Face Z-Image-Turbo、seed 943333。Canva media MAHcrgh-LEg
- 美少女ゲーム風・普通の頭身：seed 613416（差分 4 枚も作成）
- SD・点の目：seed 342482

## 差分
- 作り方：手順書の 7-2。FLUX.1-Kontext-Dev（seed 1）に「口だけ開ける」「目だけ閉じる（まつ毛あり）」を指示 → `scripts/make_parts.py`
- 2026-12-03 23時台：Hugging Face の ZeroGPU の無料枠を使い切った。Canva の画像編集は絵全体を描き直し 200 [px] の縮小版しか返らないため差分には使えない
