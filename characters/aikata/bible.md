# とい（相方・聞き役） 台帳

- 名前：桃瀬とい（ももせ とい）（2026-12-06 21:58 決定。「問い」＝ジト目で「なんで？」と聞く役）。動画の最初の画面には名前「とい」だけを出し、苗字は出さない
- 使うチャンネル：バズのワケ（しるべの相方。聞き役）
- 表情（2026-12-06 21:58 採用。試作の後、本番の指示で制作）：通常（ジト目）・笑顔（控えめ）・困り・怒り（ツッコミ）・照れ・驚き（ジト目が大きく開く）・呆れ・納得
- 声：VOICEVOX 雨晴はう（2026-12-06 22:02 決定。バズのワケの聞き役と同じ）
- 動画のキットでの呼び名：toi（CHARA_CAST=shirube で phone の役に入る）。表情の名前：通常 normal・笑顔 happy・困り trouble・怒り angry・照れ shy・驚き surprise・呆れ fedup・納得 nod（話し中は talk）
- 状態：委員長の試作の案2を相方の見た目に決定（2026-12-05 01:30）。固定アンカー作成済み・画像は未生成
- 更新日：2026-12-06

## 方針（ユーザー指示）
- 委員長の試作3案のうち、ピンク髪の案2を相方にする（2026-12-05 01:30）
- 制服は委員長と相方のどちらにも合うものにする（同 01:30）。白を基調にし、相手の髪の色をワンポイント（リボンタイ）に入れる（同 01:35）。設計は `refs/uniform-shared.md`
- 画風・塗り・頭身は委員長と同じ（委員長の台帳の「方針」、`refs/sd-style.md`、手順書 7-3）
- 試作は不要。画像の生成はユーザーが指示するまで行わない（2026-12-05 00:20）
- 瞳に ✦ を入れない（委員長と同じ。2026-12-05 01:28）。ただし相方だけ、大きい光＋小さな丸い光を両目に入れる（2026-12-06 14:13）
- 生成する絵は白フチなし。白フチは必要なときだけスクリプトで付ける（2026-12-06 14:47）
- 目はぱっちりしたジト目、見た目は中性寄りにする（2026-12-06 12:29）
  - 解釈（Claude）：目は大きいまま、上まぶたを水平に下ろして瞳の上 1/3 ほどを隠す。普段の顔をこの目にする（表情集の「通常」もジト目）
  - 中性寄りの解釈（Claude）：まつ毛を細く短くし、頬の斜線をなくす。→ 2026-12-06 21:46：目は参考元どおり縦長に戻し、中性的な印象は指示したまつ毛（上は少し、下は2〜3本）とジト目で出す
- 髪型：肩くらいの長さのウルフカット＋小さな結び目を1つ（2026-12-06 12:35。→ 13:59 に結び目なしへ変更）。性別：女性（同）。服装は試作で決める（同）
- 服装：スラックス（試作 B）＋シャツ（13:20 に黒に近い紺に決定）＋ネクタイ（委員長の髪の色）＋白い短いジャケット（2026-12-06 12:57）。詳細は `refs/uniform-shared.md` の「相方の服装」（2026-12-06 14:41 承認）
- 2026-12-06 13:59 の修正：ジト目は2人の試作の程度でよい／上下に少しまつ毛を足す／瞳の光は両目に入れる／結び目（ハーフツイン）なし／髪は肩に付くくらい／瞳の色は委員長の髪の色（水色）／線は参考元のように外周を太く、強弱を付ける
- シャツは黒に近い紺 #1C2333。眼鏡は黒縁にし、丸眼鏡はやめる。セーラー襟とカーディガンは外す（2026-12-06 13:20）
- ジャケットの丈をもう少し短くする：腰より少し上で終わり、下に紺のシャツが見える（2026-12-06 14:47）

## 見た目（試作の案2から。制服は共通の制服に差し替え）
- 髪：淡いピンク #F4A9BE、毛先はローズ #D9667F。ウルフカットで、いちばん長い毛先は胸の上・脇の高さ（2026-12-06 22:33 に 22時台の試作1枚目の長さで決定。23:06 に「また長くなっている」ため脇の高さ・肘より上と書いた）。結び目はなし
- 眼鏡：黒縁 #1E1E24、丸ではない少し角ばった形（2026-12-06 13:20 に赤い丸縁から変更）
- 目：水色 #A9CBE6（委員長の髪の色。2026-12-06 13:59 に緑から変更）
- 色の値は試作の見た目から Claude が仮に決めたもの（ユーザー未確認）

## 固定アンカー（2026-12-06 21:46 の回答を反映。未生成）
```text
Original chibi SD anime girl, exactly 2 heads tall (the head, including the hair, is as tall as the whole body below the chin, a 1:1 ratio), with exactly the same proportions in every image, Japanese bishoujo game SD sprite style, drawn exactly like the reference SD sprite style (refs/sd-style.md). Partner character, female, slightly androgynous look: soft pastel pink hair (#F4A9BE) fading to rose (#D9667F) at the tips, short-to-medium layered wolf cut whose longest locks end at the upper chest at armpit height, well above the elbows, clearly much shorter than the class representative's hair, choppy pointed ends, all hair falling loose and untied, airy uneven bangs, hair built from large simple pointed locks, black-framed glasses with slightly squared rectangular lenses (#1E1E24), a simple frame made only of the two rims, one plain straight bridge between the lenses, and thin temple arms that run straight back into the hair, the area beside each lens clean with only hair and skin, completely clear transparent lenses with both eyes fully visible through them, very large vertically long eyes placed low on the round face, with a flat, slightly lowered upper eyelid (big calm half-lidded jito-me), sky-blue irises (#A9CBE6) with vertical gradient from deeper blue (#5E8FC0) at the top to light blue at the bottom, in both eyes the same two bright pure-white highlights clearly visible through the lenses: one big oval highlight at the upper left of the iris and one small round highlight at the lower right, the same size and position in both eyes, only simple round and oval highlights, clearly drawn individual eyelashes on both lids: two clearly defined, bold upper lashes flicking outward at the outer corner of each eye above the lid line, and two small, smaller lower lashes at the outer corner of each lower lid (short and few, to keep the androgynous look), cheeks with only a faint smooth blush. White-based school outfit: short cropped white jacket (#FAFAF7) worn open, hem ending a little above the waist so the dark navy shirt shows below it, very dark navy collared shirt (#1C2333, almost black) worn untucked, its loose hem hanging below the jacket over the top of the slacks, sky-blue necktie (#7FB2DE), small gray star school emblem on the jacket, straight light gray slacks (#D8D8E0), dark brown loafers (#5B3A29). Lineart in three weights, warm reddish-brown (#6B3A2E): the thickest line around the whole silhouette; medium lines for the outline of each part (face contour, bangs and each hair lock, jacket, collar, sleeves, necktie, slacks) and for the thick upper eyelids; the thinnest, lighter lines for hair strands, fabric wrinkles, lower eyelids, nose and mouth. Every line swells on the shadow side (lower right), where one form overlaps another and where lines meet, and becomes very thin on the lit side (upper left); hair tips and wrinkle lines taper to sharp points at both ends; the glasses frame and the star emblem keep an even width. Soft light from the upper left, with shadows on the lower right side of each form. soft lavender-gray cel shadows (#E4E0EC) on the white fabric, the thick outer contour is the final edge of the character, plain flat light gray background (#E6E6EA), small hands, tiny feet.
```
- 2026-12-06 21:46 の回答：目は縦長／瞳の光は委員長とそろえる（大きい楕円＋小さな丸、位置も同じ）／光は左上から／頭身は 2.5〜3 を許容し同じ比率／線画全体に強弱
- 2026-12-06 22:33 の決定：髪の長さは試作どおり（肩より少し長く胸の上まで）でよい／頭身は 2 頭身／色はこのままで決定／まつ毛の指示が通っていない（試作では上は太いまぶたの線だけ、下はほぼ見えない）→ 上は目尻に短いまつ毛3本、下は目尻に小さなまつ毛2本を、はっきり1本ずつ描くよう指示を強めた
- 2026-12-06 22:48：試作で眼鏡の向かって右のレンズの横に余計な線（鼻あてや金具のような線）が出た → 不要。縁・ブリッジ・つるだけの単純な枠と書き、レンズの横は髪と肌だけにする
- 頬の斜線なし（2026-12-06 14:13 決定）。瞳のハイライトは大きい光＋小さな丸い光（同）。タイと瞳が同じ色でよい（同）

## 試作
- 2人の試作（2026-12-06 22時台。固定アンカー 21:46 版を肯定の形に直した指示文 `refs/prompt-two-2026-12-06.txt`）：Moda のキャンバス「しるべ・とい 2人の試作 2026-12-06」 https://moda.app/canvas/0ff8468e-98bb-42c2-85e8-d0f7ec6036d2 （非公開。nano-banana-pro・2K・4:3、1枚。生成前の残り 430 [クレジット]）
  - 合っていた点：左右の並び、髪と瞳とタイの色（取り違えなし）、瞳の光（2人とも大きい楕円が左上・小さな丸が右下で両目同じ）、星は淡い金で三つ編みの先だけ、委員長はジャケットなしのセーラー服とピンクのスカーフ、相方は黒縁の角ばった眼鏡・ジト目・下まつ毛2〜3本・短いジャケットの下に紺のシャツ、2人の頭身がそろった（目視で約 2.2〜2.3 頭身）、背景は無地の灰色
  - ずれた点：しるべの三つ編みと涙ボクロが本人の右側（向かって左）になった（指定は本人の左）／といの髪が肩より長く胸の上まである／しるべのスカートの線が2本（指定は1本）／頭身が 2.5 より少し低い
  - 線：外周線は太く、内側の線は細い（3段のうち太と細は出た）。外周線の太さを書き出し画像（3200×2400）で測ると、光の側（左・上）13〜14 [px]、影の側（右・下）13〜16 [px] で、ほぼ同じ。影の側を太くする指定は、生成ではほとんど効かなかった → `sticker_outline.py --vary` で付ける必要がある
- 2人の試作（2026-12-06 13時台）：Moda のキャンバス「委員長と相方 2人の試作 2026-12-06」 https://moda.app/canvas/8efa0dfa-73f2-4266-b55c-4f2e59e17744 （非公開。1回の生成で2人を1枚に描き、画風をそろえた）
  - 結果：2人の画風（顔の形・目の大きさ・線・塗り）はそろった。委員長の髪が肩より長くなった、三つ編みの先にも星が付いた、リボンタイがスカーフ結びになった、白い短いジャケットとセーラー服の区別がつかない。相方のジト目は弱め（まぶたの下がり方が小さい）、ジャケットの丈が腰まであり短くない、結び目は向かって左（本人の右）に付いた。頭身は 2.5 より少し高い
- 服装の試作（2026-12-06 12時台。ユーザー指示「服装：簡単に試作をしてみて」）：Moda のキャンバス「相方 服装の試作 2026-12-06」 https://moda.app/canvas/6575a2d5-1c98-47e3-b9fe-88214d771561 （非公開）。A＝プリーツスカート、B＝スラックス。道具は Moda（Canva はクレジット上限、Hugging Face は安全フィルターで拒否）
  - 結果：ジト目・ウルフカット・赤い丸眼鏡は指定どおり。白い短いジャケットは描かれず、セーラー服の上にカーディガンを着た形になった。リボンタイは水色のスカーフ結びになった。結び目の位置が A は向かって右、B は向かって左でそろっていない。B は襟が灰色になった
- 委員長の台帳の「試作」案2（Moda のキャンバス 2ページ目）

- 2026-12-06 22:54 簡単な試作（指示文 06b、Moda nano-banana-pro・1K・1枚、43 [クレジット]、残り 344）：https://moda.app/canvas/ed0082b0-e802-4360-9257-2c1d71de8376
  - 合った点：2頭身（頭と体がほぼ 1:1）、三つ編みは向かって左で星の髪留め、スカートの2本線、ほくろは線画に近い濃さ、といの眼鏡は縁・ブリッジ・つるだけでレンズの横の余計な線なし、ジト目、髪は肩より下、黒に近い紺のシャツと水色のネクタイ
  - ずれた点：しるべの涙ボクロが向かって右の目の下（本人の左。三つ編みと反対の側）に出た。といの下まつ毛は小さく目立たない。線の強弱（影の側で太く）は今回も生成では弱い
- 2026-12-06 23:06 ユーザー指示：まつ毛は 22:54 の試作のとおりでよく、指示を強める／髪がまた長くなった（22:54 の試作は腰近くまで）→ 脇の高さで止める指定に強化／瞳のハイライトが消えた（眼鏡越しの目に白い光がない）→ レンズは透明で目が見え、白い光2つがはっきり見える指定を追加。指示文 `refs/prompt-two-2026-12-06c.txt`
- 2026-12-06 23:21 ユーザー確認：まつ毛は 22:54 の試作どおり＝上は目尻にはっきりした2本、下は小さめの2本で決定（指示文 06c と固定アンカーを3本→2本に修正）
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
- 2026-12-07 0:09 ユーザー決定：向きは試作1のまま。髪の長さは試作1のままでよく、上の段の髪をもう少し短くしてウルフカットにする。画像の受け渡しは使用量の少ない方（書き出し画像の添付）
- 2026-12-07 0:11 試作1からの部分修正（`refs/edit-from-proto1-2026-12-07.md`。2回、約 86 [クレジット]、残り約 129）：https://moda.app/canvas/32aef9a3-87a4-43a1-a72d-784f06dcb173 （修正1の控え https://moda.app/canvas/a428c269-5e86-4bdf-a041-bf136cb54f22）
  - 修正1（しるべ）：外ハネが消えまっすぐに、ほくろは目尻の下の外寄りで線画の色、頬の斜線あり。試作1との差は色 ±4 以内・線の太さ -0.05 [px]（check_proto.py）
  - 修正2（とい）：ウルフの段がはっきりし頭頂がぼさっと短く、毛先の長さは胸まで、シャツは外に出た、下まつ毛あり。ずれ＝眼鏡の上の縁が消えレンズの上に白い反射の線（06d と同じ）。色の差は +6 以内、線の太さ -0.02 [px]
- 2026-12-07 0:17 ユーザー「悪化した」→ 修正2（とい）は使わず、修正1の控え https://moda.app/canvas/a428c269-5e86-4bdf-a041-bf136cb54f22 を今の土台にする（しるべは修正済み、といは試作1のまま）
- 2026-12-07 0:40 Moda gpt-image-2 で といの髪（上の段を短くしたウルフ）だけを部分修正（土台は修正1の控え）：https://moda.app/canvas/fb8cfeec-2ed6-4553-87b2-4818d8a5069a
  - 費用：1回 67 [クレジット]（nano-banana-pro の約 1.6 倍。130 → 63）。1回目の呼び出しが 60 秒で時間切れになり、同じ指示で呼び直すと同じ処理につながった（二重の請求なし）
  - 結果：ウルフの段は出た（頭頂は頬の高さまでの短い段、毛先は胸の高さ）。画像全体が描き直され、やや柔らかく（線の太さ -0.19 [px]、白い布の影が少し暗い）、枠の位置もずれた。眼鏡の上の縁が細く白い反射の線が出た（nano-banana-pro と同じ傾向）
- 2026-12-07 0:46 ユーザー「といの髪型は元に戻して」→ 髪型は試作1のまま（0:09 の「上の段を短くしてウルフに」は取り消し）。土台は修正1の控え a428c269（しるべは修正1、といは試作1のまま）
- 2026-12-07 0:53 ユーザー：まつ毛（上2本・下2本）とシャツを出す件は後処理で描き足す → `scripts/touchup.py`（stroke・fill）。眼鏡の余計な線も erase_poly で消す
- 2026-12-07 1:00 後処理（ユーザー添付の書き出し画像 3782×2400 [px]、土台＝修正1の控え）：touchup（ほくろを inpaint で消し半径 5 [px] で描き直し、といの眼鏡の上の縁を描き足して反射の線を覆う、上まつ毛2本ずつ、シャツの裾を外に出す。座標は `refs/touchup-ops-2026-12-07.json`）→ 1人ずつ切り出し → squash_body（しるべ 2.32→2.00、とい 2.30→2.00）→ flat_bg_to_alpha → sticker_outline --inset 2 --scale 2。出力は /mnt/project-files/character-design/（shirube・toi の 2head と transparent、postprocess-compare-2026-12-07.png）
- 2026-12-07 1:12 ユーザー：ほくろの大きさ OK／まつ毛 NG（気持ち悪い）／シャツがしまわれて見える → 1:30 描き直し（`refs/touchup-ops-2026-12-07b.json`）：まつ毛はまぶたの塊の目尻から生える先細りの曲がった三角 2本ずつ（上）、下まつ毛は元の絵の小さな2本をそのまま。シャツは裾をスラックスの上 約 120 [px]（書き出し 3782×2400 上）まで下ろし、脇が上がり中央が下がるシャツテールの裾、前立てとボタン、しわ2本、右側の影、裾の下のスラックスへの影。出力 `/mnt/project-files/character-design/toi-2head-transparent-2026-12-07b.png`、比較 `postprocess-compare-2026-12-07b.png`
- 2026-12-07 2:05 ユーザー：シャツは出たが形が変わった／まつ毛の位置が変 → 2:10 描き直し：シャツは元の裾の形（前の2つの尖りと中央の切れ込み）をそのまま 95 [px] 下へ写す `scripts/hem_shift.py`、まつ毛は目尻の端からまぶたの高さで外へ（`refs/touchup-ops-2026-12-07c.json`）。出力 `toi-2head-transparent-2026-12-07c.png`
- 2026-12-07 2:05 ユーザー：全てを読み直し修正した指示文を書き出す → `refs/prompt-toi-2026-12-07.txt`（向き＝試作1、髪＝試作1のまま、まつ毛＝まぶたの線の端から生える先細り2本をまぶたの高さで、眼鏡の上の縁に白い線なし、シャツ＝試作1の裾の形のまま長く外へ）
- 2026-12-07 2:09 ユーザー：シャツの長さを戻して → 1:30 版の長さに合わせ、2:10 の形のまま 118 [px] 下へ（hem_shift.py の dy=118）。出力 toi-2head-transparent-2026-12-07d.png
- 2026-12-07 2:13 ユーザー決定：シャツの丈は A（元の裾の形のまま 30 [px] 下へ。hem_shift.py の dy=30）。出力 toi-2head-transparent-2026-12-07-final.png。指示文の丈も「わずかに長く、ウエストを隠す程度」に更新
- 2026-12-07 14:22 ユーザー：まつ毛はユーザーが自分で描く → 足したまつ毛なし（ほくろ・眼鏡の上の縁・シャツ丈A は反映）を出力：toi-nolash-2head-outline-2026-12-07.png（白フチ・外周線つき）／toi-nolash-2head-nooutline-2026-12-07.png（透過のみ）。手順 refs/touchup-ops-2026-12-07-nolash.json → hem_shift.py dy=30
- 2026-12-07 14:26 ユーザー：眼鏡の上の白い線は覆わなくて良い → 上の縁の描き足しをやめ、試作1の眼鏡のまま。出力 toi-nolash-norim-2head-(outline|nooutline)-2026-12-07.png（refs/touchup-ops-2026-12-07-norim.json → hem_shift dy=30）。指示文の眼鏡も「見本どおり、レンズの上に細い白い反射の線」に変更
- 2026-12-07 16:20 パーツをレイヤーに分けた（色で分ける方法）：scripts/split_layers.py・refs/layers-toi-2026-12-07.json。出力 /mnt/project-files/character-design/layers-toi-2026-12-07/ と .zip。眉は前髪に隠れているため層なし
- 2026-12-07 19:14 ユーザー：といはこれで OK
- 2026-12-08 0:50 表情 7 枚をユーザーの PC の Claude Code で作成（Moda nano-banana-pro 2K、新しいアカウント。画像は PC の expressions/out/toi_<表情>_*.png、一覧 out/summary.png。リポジトリには入れない）。すべて1回目を採用
  - 笑顔 happy：ジト目のまま下まぶたが上がる・小さく閉じた笑み
  - 困り trouble：目を横へ・波線の口・頭の右に水色の汗（--extra 830,480,915,630）。AI は頬にも小さな汗を描いたが重ねていない
  - 怒り angry：目が鋭く細い・大きく開けた口（--extra 435,765,620,885）。頬のふくらみの記号は重ねていない
  - 照れ shy：レンズの中から頬まで強い赤み（--extra 260,630,790,840）・波線の口。口の右下に小さな汗が入った
  - 驚き surprise：ジト目が大きく丸く開く・丸い口
  - 呆れ fedup：上まぶたが平らに下がる・横に寄せた一文字の口
  - 納得 nod：閉じた目（下向きの弧）・小さな笑み。眼鏡の上の縁が少し薄い
