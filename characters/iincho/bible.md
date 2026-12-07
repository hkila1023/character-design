# しるべ（委員長・解説役） 台帳

- 名前：白瀬しるべ（しらせ しるべ）（2026-12-06 21:58 決定）。動画の最初の画面には名前「しるべ」だけを出し、苗字は出さない
- 使うチャンネル：バズのワケ（解説役）
- 状態：（2026-12-06）案3に決定し、固定アンカーは 21:46 の回答まで反映済み。新しい固定アンカーでの画像は未生成。以下は 2026-12-03 時点の古い状態 → SD・美少女ゲーム風の元の立ち絵（通常）を作成済み。参考画像の特徴を入れた指示文での描き直しと、口パク・まばたきの差分は未作成（Hugging Face の無料枠の上限のため保留）。未承認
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
- 瞳に ✦ を入れない（2026-12-05 01:28）。→ 2026-12-06 21:46「瞳の光は違和感なく揃えて」：相方と同じく、両目に大きい楕円の光（瞳の左上）＋小さな丸い光（右下）
- 制服が地味。アニメ・ゲームのかわいい制服を調べて直す（2026-12-05 01:28。調査は refs/uniform-research.md）。→ 2026-12-05 01:30「相方とどちらにも合う制服を考える」。案は refs/uniform-shared.md（2026-12-06 14:41 承認）

## 設定（短い版）
- 役割：解説役（しっかり者）
- 性格：まじめだが、褒められると照れる
- 声：VOICEVOX 春日部つむぎ（2026-12-06 22:02 決定。バズのワケの解説役と同じ。以前の候補は雨晴はう）
- 動画のキットでの呼び名：shirube（trendnote の kit/chara.py。CHARA_CAST=shirube で note の役に入る）。表情の名前：通常 normal・笑顔 happy・困り trouble・怒り angry・照れ shy・驚き surprise・得意げ proud・考え中 think（話し中は talk）
- 表情（2026-12-06 21:58 採用。試作の後、本番の指示で制作）：通常・笑顔・困り・怒り・照れ・驚き・得意げ・考え中

## 固定アンカー（案3。2026-12-06 21:46 の回答を反映。未生成）
```text
Original chibi SD anime girl, exactly 2 heads tall (the head, including the hair, is as tall as the whole body below the chin, a 1:1 ratio), with exactly the same proportions in every image, Japanese bishoujo game SD sprite style, drawn exactly like the reference SD sprite style (refs/sd-style.md). Class representative: long, straight, smooth pale sky-blue hair (#A9CBE6) reaching her waist, fading to silver (#D8DEE6) at the tips, side and back hair falling straight down in smooth vertical locks with every end pointing straight down, neat straight bangs, one thin braid on her right side (viewer's left) that starts low from under and behind her right ear (the hair above the ear stays smooth), hangs in front of her right shoulder to about chest height and ends with a small pale gold star-shaped hair tie (#E3CF8F), which is her only hair accessory, bare clear face with fully visible eyes, one small tear mole, a dot in the same warm reddish-brown as the lineart (#6B3A2E), just below the outer corner of the eye on the viewer's left (the same side as the braid), the other cheek clear, very large vertically long eyes placed low on the round face, pink irises (#F4A9BE) with vertical gradient from deep rose (#D9667F) at the top to light pink at the bottom, in both eyes the same two bright pure-white highlights: one big oval highlight at the upper left of the iris and one small round highlight at the lower right, the same size and position in both eyes, only simple round and oval highlights, thick upper lash line, light blush with small diagonal hatch lines on the cheeks. White sailor school uniform worn on its own: white sailor blouse (#FAFAF7) with a large white sailor collar trimmed with two thin charcoal-gray stripes (#4A4A58), small gray star school emblem on the chest, pink scarf tied in a knot (#EE8FAA), light gray pleated skirt (#D8D8E0) with two charcoal stripes near the hem, black knee socks (#2A2A33), dark brown loafers (#5B3A29), plain white sleeves. Lineart in three weights, warm reddish-brown (#6B3A2E): the thickest line around the whole silhouette; medium lines for the outline of each part (face contour, bangs and each hair lock, collar, sleeves, scarf, skirt hem) and for the thick upper eyelids; the thinnest, lighter lines for hair strands, fabric wrinkles, lower eyelids, nose and mouth. Every line swells on the shadow side (lower right), where one form overlaps another and where lines meet, and becomes very thin on the lit side (upper left); hair tips and wrinkle lines taper to sharp points at both ends; the star emblem keeps an even width. Soft light from the upper left, with shadows on the lower right side of each form. soft lavender-gray cel shadows (#E4E0EC) on the white fabric, the thick outer contour is the final edge of the character, plain flat light gray background (#E6E6EA), small hands, tiny feet.
```
- 色の値は試作の見た目から Claude が仮に決めたもの（ユーザー未確認）
- 三つ編みと涙ボクロは本人の左側（向かって右）（2026-12-06 14:13 決定）→ 2026-12-06 22:33 に、試作の向き（本人の右側＝向かって左）を正式にした
- 2026-12-06 22:33 の決定：涙ボクロは今より薄く茶色っぽく（#B98A72）→ 22:48 に「線画の色くらいの濃さ」へ変更（#6B3A2E、外周線のスクリプトの線の色と同じ）／スカートの線は試作どおり2本／頭身は 2 頭身（頭と体が 1:1。試作の約 2.3 頭身は「バランスが非常に悪い」）／色はこのままで決定
- 2026-12-06 21:46 の回答：星の色は淡い金 #E3CF8F（黄色 #F2C744 から変更）／光は左上から／頭身は 2.5〜3 を許容し、どの絵でも同じ比率にする／線画全体（外周・パーツの輪郭・内側の線）に強弱を付ける（`refs/illustration-study.md` 12章）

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
- 2人の試作（2026-12-06 22時台。固定アンカー 21:46 版を肯定の形に直した指示文 `refs/prompt-two-2026-12-06.txt`）：Moda のキャンバス「しるべ・とい 2人の試作 2026-12-06」 https://moda.app/canvas/0ff8468e-98bb-42c2-85e8-d0f7ec6036d2 （非公開。nano-banana-pro・2K・4:3、1枚。生成前の残り 430 [クレジット]）
  - 合っていた点：左右の並び、髪と瞳とタイの色（取り違えなし）、瞳の光（2人とも大きい楕円が左上・小さな丸が右下で両目同じ）、星は淡い金で三つ編みの先だけ、委員長はジャケットなしのセーラー服とピンクのスカーフ、相方は黒縁の角ばった眼鏡・ジト目・下まつ毛2〜3本・短いジャケットの下に紺のシャツ、2人の頭身がそろった（目視で約 2.2〜2.3 頭身）、背景は無地の灰色
  - ずれた点：しるべの三つ編みと涙ボクロが本人の右側（向かって左）になった（指定は本人の左）／といの髪が肩より長く胸の上まである／しるべのスカートの線が2本（指定は1本）／頭身が 2.5 より少し低い
  - 線：外周線は太く、内側の線は細い（3段のうち太と細は出た）。外周線の太さを書き出し画像（3200×2400）で測ると、光の側（左・上）13〜14 [px]、影の側（右・下）13〜16 [px] で、ほぼ同じ。影の側を太くする指定は、生成ではほとんど効かなかった → `sticker_outline.py --vary` で付ける必要がある
- 2人の試作（2026-12-06 13時台）：Moda のキャンバス「委員長と相方 2人の試作 2026-12-06」 https://moda.app/canvas/8efa0dfa-73f2-4266-b55c-4f2e59e17744 （非公開。1回の生成で2人を1枚に描き、画風をそろえた）
  - 結果：2人の画風（顔の形・目の大きさ・線・塗り）はそろった。委員長の髪が肩より長くなった（→ 13:59 この長さで決定）、三つ編みの先にも星が付いた、リボンタイがスカーフ結びになった、白い短いジャケットとセーラー服の区別がつかない。相方のジト目は弱め（まぶたの下がり方が小さい）、ジャケットの丈が腰まであり短くない、結び目は向かって左（本人の右）に付いた。頭身は 2.5 より少し高い

## これまでの版
- SD・美少女ゲーム風（参考画像の前）：Hugging Face Z-Image-Turbo、seed 943333。Canva media MAHcrgh-LEg
- 美少女ゲーム風・普通の頭身：seed 613416（差分 4 枚も作成）
- SD・点の目：seed 342482

## 差分
- 作り方：手順書の 7-2。FLUX.1-Kontext-Dev（seed 1）に「口だけ開ける」「目だけ閉じる（まつ毛あり）」を指示 → `scripts/make_parts.py`
- 2026-12-03 23時台：Hugging Face の ZeroGPU の無料枠を使い切った。Canva の画像編集は絵全体を描き直し 200 [px] の縮小版しか返らないため差分には使えない

- 2026-12-06 22:54 簡単な試作（指示文 06b、Moda nano-banana-pro・1K・1枚、43 [クレジット]、残り 344）：https://moda.app/canvas/ed0082b0-e802-4360-9257-2c1d71de8376
  - 合った点：2頭身（頭と体がほぼ 1:1）、三つ編みは向かって左で星の髪留め、スカートの2本線、ほくろは線画に近い濃さ、といの眼鏡は縁・ブリッジ・つるだけでレンズの横の余計な線なし、ジト目、髪は肩より下、黒に近い紺のシャツと水色のネクタイ
  - ずれた点：しるべの涙ボクロが向かって右の目の下（本人の左。三つ編みと反対の側）に出た。といの下まつ毛は小さく目立たない。線の強弱（影の側で太く）は今回も生成では弱い
- 2026-12-06 23:06 ユーザー指示：三つ編みは 2.3 頭身の試作（22時台の1枚目）のように耳の下（裏側）から始める。髪型は 2.3 頭身のときの外ハネにせず、2頭身の試作（22:54）のようにまっすぐ下ろす → 固定アンカーと指示文 `refs/prompt-two-2026-12-06c.txt` に反映。涙ボクロの位置（三つ編みと同じ側）も書き方を強めた
- 2026-12-06 23:21 ユーザー確認：三つ編みの長さは胸の高さで決定
- 2026-12-06 23:23 指示文 06d（`refs/prompt-two-2026-12-06d.txt`）で詳細を追加。Claude が新しく決めた値（ユーザー未確認）：肌 #FFF0E6・肌の影 #F5D3C3、髪の影 しるべ #8EAFD6／とい #E58DA5、眉 しるべ #8FAFCB／とい #C9637A、頬 しるべ #F6B6BE／とい #F8C6C6、星の校章 #9A9AA8。形の追加：前髪の長さ、耳、眉、瞳孔、目の大きさと位置、首・肩・腕・脚の長さ、スカーフの結び目、校章の位置（左胸）、袖口、スカート丈（太ももの中ほど）、靴下（膝のすぐ下）、ネクタイの長さ、ジャケットの襟と袖、構図（全身・すき間・向き）
- 2026-12-06 23:28 試作（指示文 06d、nano-banana-pro・2K・1枚、43 [クレジット]、残り 301）：https://moda.app/canvas/d1074b0d-e298-4460-8511-ebaca88641b2
  - 合った点：2人のすき間・足元・腕の位置、といの髪は脇の高さ、しるべの涙ボクロは向かって左、しるべの瞳の光、三つ編みは耳の下から胸の高さ、スカート丈と靴下、ネクタイ・ジャケット
  - ずれた点：頭身が約 2.4（頭 245 : 体 340 [px]）／しるべの三つ編みが向かって右（ほくろと反対）／しるべの頭の横の髪が外に跳ねた（外ハネ）／といの眼鏡が上の縁のない形になり、レンズの上に白い反射の線、つるの根元が横に突き出た／といの瞳の白い光が消えた
  - 対策を入れた指示文 `refs/prompt-two-2026-12-06e.txt`：左右は「画像の左側・といから遠い側」で書く、頭の横の髪は頭に沿って平らに下ろす、眼鏡は四方を閉じた縁・レンズに光の筋を描かない、といの瞳の光はしるべと同じ大きさで瞳の上に描く、あごが全体の高さのちょうど半分
- 2026-12-06 23:43 ユーザー指摘（06d の試作）：全体が黄ばむ／線が細い／線の強弱がない／ほくろをもう少し外側に／三つ編みの出方が変／向きが正面すぎ／といをもっとウルフに → 指示文 `refs/prompt-two-2026-12-06f.txt`
  - 測定（画面の縮小画像、試作1＝22時台・試作2＝22:54・試作3＝06d）：肌の平均 RGB 253,227,218／252,226,215／254,229,214（試作3は青が下がり黄みが出た。06d で足した「温かい肌 #FFF0E6・桃色の影」が原因と判断）。肌の影 247,187,197（#F7BBC5）。線の太さの中央値 3／3／2 [px]（試作3が細い）。水色の髪 188,207,228（試作3は紫寄り。影の色 #8EAFD6 が原因と判断）
  - 色の正本（これまでの試作の見た目から）：肌 #FDE3DA・肌の影 #F7BBC5（ピンク寄りの白、黄色にしない）、白い布 #F9F9FC（青みの白。#FAFAF7 は黄みのため変更）、しるべの髪の影 #8FB6DA、といの髪の影 #E89AAE
- 2026-12-06 23:51 ユーザー：1人ずつ作れば指示の漏れが少ないのでは／といのシャツは出す（しまわない）／いちばん理想に近いのは試作1（22時台、https://moda.app/canvas/0ff8468e-98bb-42c2-85e8-d0f7ec6036d2）→ 1人ずつの指示文 `refs/prompt-shirube-2026-12-06g.txt`・`refs/prompt-toi-2026-12-06g.txt`（06f を分けたもの）。試作1を Moda に見本の画像として登録（file_2T79XTFBP38GT9XPPEZT5EGMEG。書き出し→upload で作成、0 クレジット）し、線・色・描き方を合わせる指定を入れた
- 2026-12-06 23:53 1人ずつの試作（指示文 06g、見本＝試作1、nano-banana-pro・2K・3:4、2枚で約 86 [クレジット]、残り約 215）：https://moda.app/canvas/104ad195-9348-4be3-b4f0-4b7a007ab18c
  - 測定（縮小画像）：肌 253,222,218（黄みが消え試作1に近い）、水色の髪 187,207,230（試作1と同じ）、線の太さの中央値 3 [px]（体が小さく写るため、相対的には試作1より太い）
  - しるべ：合った点＝三つ編みは向かって左・耳の下から胸の高さ・星、髪はまっすぐで外ハネなし、右向きの斜め、ほくろは三つ編みと同じ側の頬、太い外周線。ずれた点＝頭身 約 2.3、頬の斜線なし
  - とい：合った点＝四方を閉じた眼鏡、瞳の白い光2つ、ウルフの段、シャツは外に出た形、太い外周線。ずれた点＝髪の毛先が腰近くまで長い、向きが正面に近い、ジト目が弱い、頭身 約 2.3、つるが太く見える
- 2026-12-07 0:09 ユーザー決定：向きは試作1のまま。以後は試作1を部分修正していく（`refs/edit-from-proto1-2026-12-07.md`）
- 2026-12-07 0:11 試作1からの部分修正（`refs/edit-from-proto1-2026-12-07.md`。2回、約 86 [クレジット]、残り約 129）：https://moda.app/canvas/32aef9a3-87a4-43a1-a72d-784f06dcb173 （修正1の控え https://moda.app/canvas/a428c269-5e86-4bdf-a041-bf136cb54f22）
  - 修正1（しるべ）：外ハネが消えまっすぐに、ほくろは目尻の下の外寄りで線画の色、頬の斜線あり。試作1との差は色 ±4 以内・線の太さ -0.05 [px]（check_proto.py）
  - 修正2（とい）：ウルフの段がはっきりし頭頂がぼさっと短く、毛先の長さは胸まで、シャツは外に出た、下まつ毛あり。ずれ＝眼鏡の上の縁が消えレンズの上に白い反射の線（06d と同じ）。色の差は +6 以内、線の太さ -0.02 [px]
- 2026-12-07 0:53 ユーザー：ほくろをもっと小さく → 後処理 `scripts/touchup.py`（erase_circle で消し、dot で小さく描き直す）
- 2026-12-07 1:00 後処理（ユーザー添付の書き出し画像 3782×2400 [px]、土台＝修正1の控え）：touchup（ほくろを inpaint で消し半径 5 [px] で描き直し、といの眼鏡の上の縁を描き足して反射の線を覆う、上まつ毛2本ずつ、シャツの裾を外に出す。座標は `refs/touchup-ops-2026-12-07.json`）→ 1人ずつ切り出し → squash_body（しるべ 2.32→2.00、とい 2.30→2.00）→ flat_bg_to_alpha → sticker_outline --inset 2 --scale 2。出力は /mnt/project-files/character-design/（shirube・toi の 2head と transparent、postprocess-compare-2026-12-07.png）
- 2026-12-07 2:05 指示文を書き直し `refs/prompt-shirube-2026-12-07.txt`（向き＝試作1、ほくろ＝中くらいの線の太さほどの小さな点。ほかは 06g と同じ）
- 2026-12-07 19:20 パーツをレイヤーに分けた（scripts/split_layers.py、refs/layers-shirube-2026-12-07.json）：靴・髪留め・スカーフ・スカート・靴下・髪・肌・ブラウス・目・口・線画。眉は前髪に隠れているため層なし。出力 /mnt/project-files/character-design/layers-shirube-2026-12-07/ と .zip
- 2026-12-07 20:10 ユーザー：ほくろを小さく → 半径 5→3.5 [px]（書き出し 3782×2400 上。案A を採用として出力、案B 2.5 [px] も用意）。レイヤーも案A で作り直し
- 2026-12-07 20:16 ユーザー決定：ほくろは案B（半径 2.5 [px]、書き出し 3782×2400 上）。外周線をといに合わせる → sticker_outline --line 7（とい・しるべとも外周の暗い線の中央値 19 [px]、/tmp の edge 測定）。出力 shirube-2head-(transparent|nooutline)-final-2026-12-07.png、レイヤーも作り直し
- 2026-12-07 23:45 表情「笑顔」を1枚（Moda nano-banana-pro、約 42 [クレジット]、残り 21）。キャンバス https://moda.app/canvas/dd9ff0b3-9a87-4a05-b99a-984a48f958df 。AI は口を開けた笑顔にしたが、目は細めなかった → 口だけを完成版に重ねた。出力 /mnt/project-files/character-design/expressions/shirube-happy-*.png
- 2026-12-08 0:50 表情 6 枚をユーザーの PC の Claude Code で作成（Moda nano-banana-pro 2K、新しいアカウント。画像は PC の expressions/out/shirube_<表情>_*.png、一覧 out/summary.png。リポジトリには入れない）。共通：目・口に加え眉（--extra 450,455,650,545 790,455,935,545）を重ね、AI が大きく描き直すほくろは --keep 458,722,516,782 で完成版のまま残す
  - 困り trouble：困り眉・波線の口・頭の左に水色の汗（--extra 205,370,300,540）。目の変化は小さい
  - 怒り angry：眉が中央へ下がる・目を細める・口を小さく開ける。頬のふくらみは弱い
  - 照れ shy：頬から鼻まで強い赤み（--extra 400,665,970,805）・波線の口。目をそらす動きは弱い
  - 驚き surprise：目を大きく丸く・瞳が小さく・眉が上がる・丸い口
  - 得意げ proud：2回目を採用（1回目は半目にならず）。半目・眉を上げる・片側が上がった笑み
  - 考え中 think：目を上へ・眉を傾ける・口を横に寄せた一文字
