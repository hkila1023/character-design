# 表情差分の指示文（2026-12-07）

## 考え方（なぜこの形にするか）
- 新しく描かせず、**承認済みの絵を「編集」する**（Moda canvas_edit_image の kind=edit、nano-banana-pro）。新しく描かせると髪・服・頭身まで変わる（12-06〜12-07 の試作で毎回起きた）
- **1回に1表情**。1回に複数の項目を頼むと絵全体が描き直され、悪くなった（12-07 の修正2）
- **顔だけを大きく切り出した画像**を渡す（目・口が大きく写るほど細部が崩れにくい）。戻すときは `scripts/make_parts.py` と同じ方法で、目・眉・口の周りだけを元の絵に重ねる → 髪・服・体は1 [px] も動かない
- 変えるのは **目・眉・口と、頬の赤み・汗などの記号だけ**。ポーズ・顔の向き・髪・眼鏡・服は変えない（refs/illustration-study.md 11-4）
- 否定形（〜しない）より肯定形（〜のまま）で書く（Gemini 系の指示文の要点。refs/illustration-study.md）
- 使う量：1表情 約 43 [クレジット]。2人で 16 表情 → 約 688 [クレジット]。口パク・まばたき（_c・_h・_b1・_b2）は、生成せずレイヤー（`scripts/split_layers.py`）の目・口を描き替える方が安い

## 共通の型（{EXPRESSION} の所だけ入れ替える）

```
Edit this image: change only her facial expression. Keep everything else exactly the same as in this image: the same art style, line thickness and line color, the same face shape and face angle, the same head position and size, the same hair and bangs, the same glasses, the same eye shape, eye size and eye colors, the same white highlights in the eyes, the same skin color, the same outfit, pose and background.

New expression: {EXPRESSION}

Change only the eyes, eyebrows and mouth, and add only the small marks named above. Every other pixel stays as it is now.
```

## しるべ（解説役・落ち着いた委員長。基本は穏やかな笑顔）

| 表情 | キットの名前 | {EXPRESSION} に入れる文 |
|---|---|---|
| 通常 | normal | a calm, gentle expression: eyes open as they are now, eyebrows relaxed, a small calm closed-mouth smile. |
| 笑顔 | happy | a warm happy smile: eyes gently narrowed into soft curved smiling shapes with the irises still visible, eyebrows relaxed and slightly raised, mouth open in a small happy smile showing a little of the inside of the mouth. |
| 困り | trouble | a troubled, slightly awkward look: eyebrows tilted up at their inner ends, eyes open and looking at the viewer, a small wavy closed mouth, and one small light-blue sweat drop beside her head. |
| 怒り | angry | a mildly scolding look like a strict class representative: eyebrows slanted down toward the center, eyes slightly narrowed, mouth open a little as if saying a short word, cheeks a little puffed. |
| 照れ | shy | an embarrassed, shy look: stronger pink blush across both cheeks with the same three small diagonal hatch lines, eyes looking slightly away to the side, eyebrows tilted up at their inner ends, a small wavy closed mouth. |
| 驚き | surprise | a surprised look: eyes opened wide and round, irises a little smaller inside the eyes with the same white highlights, eyebrows raised high, a small round open mouth. |
| 得意げ | proud | a proud, confident look: eyes half-closed in a relaxed, self-satisfied way, eyebrows raised a little, a closed-mouth smile with one corner lifted slightly higher. |
| 考え中 | think | a thinking look: eyes looking up and to the side, eyebrows slightly tilted, mouth a small straight line pushed a little to one side. |

## とい（聞き役・ジト目。表情は控えめ。眉は前髪に隠れるので、目と口で表情を作る）

| 表情 | キットの名前 | {EXPRESSION} に入れる文 |
|---|---|---|
| 通常 | normal | her usual calm half-lidded look (jito-me): the flat upper eyelids cover the top third of the irises, a small neutral closed mouth. |
| 笑顔（控えめ） | happy | a small, reserved smile: the half-lidded eyes stay half-lidded, the lower eyelids lift slightly so the eyes look softly smiling, a small closed-mouth smile with the corners turned up a little. |
| 困り | trouble | a troubled look: the half-lidded eyes look slightly to the side, the upper eyelids tilt a little upward toward the center, a small wavy closed mouth, and one small light-blue sweat drop beside her head. |
| 怒り（ツッコミ） | angry | a sharp comeback (tsukkomi) look: the upper eyelids slant down toward the nose so the eyes look narrow and sharp, mouth wide open as if shouting a short retort, the top edge of the open mouth nearly straight. |
| 照れ | shy | a shy look: a clearly stronger pink blush across both cheeks, the half-lidded eyes looking away to the side, a small wavy closed mouth. |
| 驚き | surprise | a surprised look: her usually half-lidded eyes now open fully and round, the whole iris visible with the same white highlights, a small round open mouth. |
| 呆れ | fedup | an exasperated, deadpan look: the upper eyelids lowered further so the eyes are flat and half closed, looking straight at the viewer, mouth a flat straight line pulled slightly to one side. |
| 納得 | nod | a satisfied, understanding look: eyes closed in gentle downward-curved lines, a small calm closed-mouth smile. |

## 口パク・まばたきの差分（キットの _c・_h・_b1・_b2。1表情ずつ、上の結果を土台にする）

| 差分 | {EXPRESSION} に入れる文 |
|---|---|
| 口を閉じる（_c） | the same expression as now, with the mouth closed. |
| 口の半開き（_h） | the same expression as now, with the mouth only slightly open, about half as open as when speaking. |
| 話し中（talk） | the same expression as now, with the mouth open as if saying "a". |
| 半目（_b1） | the same expression as now, with both eyes half closed, the upper eyelids lowered to the middle of the irises. |
| 目を閉じる（_b2） | the same expression as now, with both eyes fully closed, drawn as gently curved lines in the eyelid color. |

## 確認すること（各表情の後）
- 髪・眼鏡・服・頭の大きさが変わっていないか（`scripts/check_proto.py` で色と線の太さの差を測る）
- 瞳の白い光（左上の大きい楕円・右下の小さい丸）が残っているか
- といはジト目（通常・笑顔・困り・照れ）が保たれているか、しるべのほくろと頬の斜線が残っているか
