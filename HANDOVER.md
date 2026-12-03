# 引き継ぎメモ（キャラクターデザイン。2026-12-03 22時台 更新）

新しいチャットでは、このファイルと CLAUDE.md を読み、`characters/README.md` の一覧と合わせて、現状とタスクを短く報告して指示を待つ。

## いまの状態（2026-12-03 22時台：バズのワケ解説役のラフ）
- ユーザー依頼「バズのワケの一人のラフ」→ 解説役（話し手）1人について、形の言語を変えた3案を作った。条件：円の枠 230／90 [px] で読めること、紙面風の3色（生成り #F3EFE6・黒 #161616・赤 #E2412E）、太い黒の主線・フラット塗り。
  - 案1 ふみ（丸＋四角）：黒髪のボブ・大きな丸メガネ・右耳の赤ペン・赤ネクタイ・角ばった黒カーディガン。新聞を持つ。Canva media MAHcrf68AzE。90 [px] でも髪型とメガネで判別できる。赤ペンは耳ではなく髪留めのように描かれた（採用なら直す）。
  - 案2 ハヤミ（三角）：とがった黒髪に赤メッシュ・三角の襟のトレンチコート・赤い三角のピン。指差し。Canva media MAHcrYM0o6w。90 [px] で赤メッシュが目印として効く。
  - 案3 ルーペ（丸）：耳のような出っ張り付きの生成りのフード・赤い大きな虫眼鏡・丸い体形。Canva の上限のため **Moda で生成**（canvas cvs_1WVNTXMJNA8VX9WGSM40N1MVF9、https://moda.app/canvas/3cdd75da-4aaa-46fa-9e43-34202a1a6de9 。モデル nano-banana-lite）。説明つきのラフシートの中に配置。アンカーどおり（耳付きフード・赤い虫眼鏡・虫眼鏡越しの大きな目）。
- 固定アンカーの全文は各案の生成時のもの（このファイルの末尾）。採用案が決まったら `characters/<名前>/bible.md` に移す。
- 画像生成の道具：Canva が上限のときは Moda の `canvas_edit_image` を使う（trendnote の `image-prompts/SKILL.md` に手順を記載。2026-12-03 時点で Moda の残りクレジット 500 から1回使用）。
- 2026-12-03：手順書 `.claude/skills/character-design/SKILL.md` を作成（GitHub の公開スキル3件を日本語で再構成）。アカウントのスキルとしても保存済み。trendnote 側の手順書と台帳は削除し、`image-prompts/SKILL.md` の案内をこのリポジトリに向けた。
- 経緯：バズのワケの2人の以前の案（A 新聞部コンビ／B バズ研究所／C 編集部）は trendnote の `HANDOVER.md`（2026-12-03 18〜19時台）と `docs/chara-design/`。

## 次にやること・保留
- ユーザー：解説役の案（1・2・3）を選ぶ。
- Claude：選ばれた案の台帳を作り、設定画（三面図）→ 承認 → 表情集 → 口・目の差分へ進む。聞き役のラフも同じ手順で作る（解説役と形の言語を変えて並べたときに見分けやすくする）。
- 未確認：Canva の `separate-image-layers` が目・口の差分作りに使えるか。Clipwave・Blueprint Studio の無料枠とログイン。

## 付録：ラフの固定アンカー（2026-12-03）
```text
案1 CHARACTER ANCHOR:
Fumi, original character, teen newspaper-club leader, round face, large round black eyeglasses, calm half-lidded dark eyes #161616, small confident smile, short straight black bob haircut #161616 with blunt-cut ends and heavy straight bangs, a red pen #E2412E tucked behind the right ear, white collared shirt, red necktie #E2412E, black cardigan with squared shoulders, flat anime cel style, thick uniform black outlines, flat colors only, palette: cream #F3EFE6, black #161616, red #E2412E

案2 CHARACTER ANCHOR:
Hayami, original character, quick-witted young breaking-news reporter, sharp angular face, narrow focused eyes #161616 with thin straight brows, short spiky asymmetrical black hair #161616 swept to one side with two sharp pointed tufts sticking up and a single red streak #E2412E, a red triangular press pennant pin on the collar, beige trench coat with sharp pointed lapels and popped triangular collar, black turtleneck underneath, flat anime cel style, thick uniform black outlines, flat colors only, palette: cream #F3EFE6, black #161616, red #E2412E

案3 CHARACTER ANCHOR:
Loupe, original character, cheerful trend researcher, very round soft face, big round sparkling eyes #161616, rosy cheeks, fluffy round black hair #161616 under an oversized cream hoodie #F3EFE6 whose hood has two small rounded ear-like bumps on top, red drawstrings #E2412E, holding a big red magnifying glass #E2412E with a thick round rim, chubby round proportions, flat anime cel style, thick uniform black outlines, flat colors only, palette: cream #F3EFE6, black #161616, red #E2412E

共通 FORBIDDEN: no gradients, no realistic shading, no text, no logos, no extra characters, no resemblance to existing anime characters
```
