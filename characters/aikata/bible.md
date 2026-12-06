# 相方（ピンク髪、仮の名前） 台帳

- 使うチャンネル：バズのワケ（委員長の相方。聞き役を想定、役割の細部は未決定）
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
  - 中性寄りの解釈（Claude）：まつ毛を細く短くし、頬の斜線をなくし、目を縦長から少し横長に寄せる。
- 髪型：肩くらいの長さのウルフカット＋小さな結び目を1つ（2026-12-06 12:35。→ 13:59 に結び目なしへ変更）。性別：女性（同）。服装は試作で決める（同）
- 服装：スラックス（試作 B）＋シャツ（13:20 に黒に近い紺に決定）＋ネクタイ（委員長の髪の色）＋白い短いジャケット（2026-12-06 12:57）。詳細は `refs/uniform-shared.md` の「相方の服装」（2026-12-06 14:41 承認）
- 2026-12-06 13:59 の修正：ジト目は2人の試作の程度でよい／上下に少しまつ毛を足す／瞳の光は両目に入れる／結び目（ハーフツイン）なし／髪は肩に付くくらい／瞳の色は委員長の髪の色（水色）／線は参考元のように外周を太く、強弱を付ける
- シャツは黒に近い紺 #1C2333。眼鏡は黒縁にし、丸眼鏡はやめる。セーラー襟とカーディガンは外す（2026-12-06 13:20）
- ジャケットの丈をもう少し短くする：腰より少し上で終わり、下に紺のシャツが見える（2026-12-06 14:47）

## 見た目（試作の案2から。制服は共通の制服に差し替え）
- 髪：淡いピンク #F4A9BE、毛先はローズ #D9667F。肩に付くくらいのウルフカット。結び目はなし（2026-12-06 13:59）
- 眼鏡：黒縁 #1E1E24、丸ではない少し角ばった形（2026-12-06 13:20 に赤い丸縁から変更）
- 目：水色 #A9CBE6（委員長の髪の色。2026-12-06 13:59 に緑から変更）
- 色の値は試作の見た目から Claude が仮に決めたもの（ユーザー未確認）

## 固定アンカー（2026-12-06 14:47 の修正を反映。未生成）
```text
Original chibi SD anime girl, about 2.5 heads tall, Japanese bishoujo game SD sprite style, drawn exactly like the reference SD sprite style (refs/sd-style.md). Partner character, female, slightly androgynous look: soft pastel pink hair (#F4A9BE) fading to rose (#D9667F) at the tips, short layered wolf cut whose ends just touch the shoulders and are not longer, choppy pointed ends, no tied tufts, no pigtails, airy uneven bangs, hair built from large simple pointed locks, black-framed glasses with slightly squared non-round lenses (#1E1E24), large wide-open eyes with a flat, slightly lowered upper eyelid (big calm half-lidded jito-me), eyes slightly wider than tall, sky-blue irises (#A9CBE6) with vertical gradient from deeper blue (#5E8FC0) at the top to light blue at the bottom, one big white highlight plus one small round white highlight in BOTH eyes, no star-shaped or sparkle highlights, a few short upper lashes and only two or three tiny lower lashes (keep the androgynous look), no blush hatch lines. White-based school outfit: short cropped white jacket (#FAFAF7) worn open, hem ending a little above the waist so the dark navy shirt shows below it, very dark navy collared shirt (#1C2333, almost black), sky-blue necktie (#7FB2DE), small gray star school emblem on the jacket, straight light gray slacks (#D8D8E0), dark brown loafers (#5B3A29). Lineart: thick outer contour line around the silhouette, bold lines around each part (hair, face, clothes), very thin and lighter lines for hair strands and fabric wrinkles, clear line-weight variation (thicker on the shadow side and at overlaps, thinner on the lit side, tapering at the ends), warm reddish-brown line color, soft lavender-gray cel shadows (#E4E0EC) on the white fabric, no white sticker outline, plain flat light background, small hands, tiny feet.
```
- 頬の斜線なし（2026-12-06 14:13 決定）。瞳のハイライトは大きい光＋小さな丸い光（同）。タイと瞳が同じ色でよい（同）

## 試作
- 2人の試作（2026-12-06 13時台）：Moda のキャンバス「委員長と相方 2人の試作 2026-12-06」 https://moda.app/canvas/8efa0dfa-73f2-4266-b55c-4f2e59e17744 （非公開。1回の生成で2人を1枚に描き、画風をそろえた）
  - 結果：2人の画風（顔の形・目の大きさ・線・塗り）はそろった。委員長の髪が肩より長くなった、三つ編みの先にも星が付いた、リボンタイがスカーフ結びになった、白い短いジャケットとセーラー服の区別がつかない。相方のジト目は弱め（まぶたの下がり方が小さい）、ジャケットの丈が腰まであり短くない、結び目は向かって左（本人の右）に付いた。頭身は 2.5 より少し高い
- 服装の試作（2026-12-06 12時台。ユーザー指示「服装：簡単に試作をしてみて」）：Moda のキャンバス「相方 服装の試作 2026-12-06」 https://moda.app/canvas/6575a2d5-1c98-47e3-b9fe-88214d771561 （非公開）。A＝プリーツスカート、B＝スラックス。道具は Moda（Canva はクレジット上限、Hugging Face は安全フィルターで拒否）
  - 結果：ジト目・ウルフカット・赤い丸眼鏡は指定どおり。白い短いジャケットは描かれず、セーラー服の上にカーディガンを着た形になった。リボンタイは水色のスカーフ結びになった。結び目の位置が A は向かって右、B は向かって左でそろっていない。B は襟が灰色になった
- 委員長の台帳の「試作」案2（Moda のキャンバス 2ページ目）
