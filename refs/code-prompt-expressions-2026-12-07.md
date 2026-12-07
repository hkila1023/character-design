# Claude Code に渡す指示文（表情差分 13 枚。2026-12-07）

## 事前にユーザーが行うこと
1. PC に作業フォルダを作り、次の4つのファイルを入れる（claude.ai のスレッドからダウンロード）
   - `base-two-2026-12-07.png`（2人が並んだ元の絵。3782×2400 [px]）
   - `shirube_base.png`（しるべの完成版。2頭身にする前の切り出し）
   - `toi_base.png`（といの完成版。同上）
   - （任意）`shirube-happy-*.png`（作成済みの笑顔。比較用）
2. そのフォルダで Claude Code を開き、下の「指示文」を貼る

## 指示文（ここから下をそのまま貼る）

```
あなたはキャラクター「しるべ」「とい」の表情差分を作る。日本語の書き言葉で、箇条書き・結論を先に報告する。単位は [] で書く。

## 準備
1. GitHub の hkila1023/character-design を、このフォルダの中に clone する（既にあれば git pull）。CLAUDE.md、.claude/skills/character-design/SKILL.md の「表情差分の作り方」、refs/prompt-expressions-paste-2026-12-07.md、refs/expr-shirube.json、refs/expr-toi.json だけを読む。決まり：画像ファイルはリポジトリに commit しない。
2. 元の画像（3782×2400 [px] の PNG。2026-12-07 にユーザーが Moda から書き出した「png-r2-f0-w1-all.png」など）を、ダウンロード フォルダなどから探して base-two-2026-12-07.png としてこのフォルダに写す。大きさが 3782×2400 [px] で、左に水色の髪の子、右にピンクの髪で眼鏡の子が並んでいる画像が正しい。見つからなければ止めて、ユーザーに置き場所を聞く。
   続けて `python character-design/scripts/make_expression_bases.py base-two-2026-12-07.png .` で shirube_base.png・toi_base.png を作る（完成版のほくろ・シャツの丈を入れた土台）。
3. Python の numpy・opencv-python・Pillow・scipy が無ければ pip で入れる。
4. Moda の MCP（https://docs.moda.app/agents/mcp-connector の手順）が、ユーザーの新しいアカウントで接続されているか確かめる。moda_bootstrap の後、canvas_edit_image を quote=true で呼んで credits_remaining を表示する。未接続なら、接続の手順をユーザーに示して待つ（ログインはユーザーが行う）。

## 土台のキャンバスを作る
5. upload で base-two-2026-12-07.png を Moda に入れる（url が無いので filename で upload リンクを作り、PUT でファイルを送り、storage_key で確定する。PUT できなければリンクをユーザーに渡してアップロードしてもらう）。
6. canvas_create で 1891×1200 の白紙のキャンバスを1つ作り（brand は使わない：skip_brand_kit=true）、canvas_apply_markup でその画像を x=0, y=0, 幅 1891, 高さ 1200 の画像（rectangle の画像の塗り、または image 要素）として置く。canvas_screenshot で、2人が切れずに写っているか確かめる。これを「土台のキャンバス」とする。

## 表情を1つずつ作る（refs/prompt-expressions-paste-2026-12-07.md の 13 個）
各表情で次を行う。1回に1表情だけ。前の結果の上に重ねない。
7. canvas_create(template_canvas_id=土台のキャンバス) で複製し、canvas_read で画像のノードの id を得る。
8. canvas_edit_image：kind=edit、model=nano-banana-pro、resolution=2K、prompt=その表情の指示文（```の中をそのまま）。
9. export（format=png、pixel_ratio=2）で 3782×2400 [px] の PNG を得て、work/<キャラ>_<表情>_ai.png に保存する。canvas_screenshot でも結果を見て、髪・服・もう1人が大きく変わっていないかを確かめる。
10. 合成する：
    python3 character-design/scripts/compose_expression.py <キャラ>_base.png work/<キャラ>_<表情>_ai.png out/<キャラ>_<表情> --regions character-design/refs/expr-<キャラ>.json --parts eyes,mouth
    - 出力：_full.png（2頭身前）、_nooutline.png、_outline.png、_check.png（左＝元、右＝結果）
    - 「一致度」が 0.5 未満なら、_check.png を見て位置が合っているか確かめる
    - _check.png を見て直す：口が高すぎる・低すぎる → --mouth-dy で上下にずらす（例 28）。目が元より悪くなった・変わっていない → --parts mouth。汗・涙などの記号が範囲の外にある → --extra x0,y0,x1,y1 でその範囲も重ねる。
11. 表情の文と合わない結果（例：驚きなのに目が開いていない）は、同じ指示文でもう1回だけ作り直してよい。2回目もだめなら、その表情は保留にして次へ進む。

## 終わったら
12. out/ の _check.png を全部並べた一覧画像（out/summary.png）を作る。
13. 報告：作った表情・保留にした表情とその理由・使ったクレジット（最初と最後の credits_remaining の差）・弱い点。Claude 側とユーザー側のタスクを分けて書く。
14. character-design の characters/iincho/bible.md・characters/aikata/bible.md に、表情ごとの結果を1行ずつ追記し、HANDOVER.md を更新して、main に commit・push する（画像は commit しない）。

## 守ること
- 生成は 13 表情 × 最大2回まで。それを超える生成、ほかの AI（fal など）の使用は、ユーザーに聞いてから。
- しるべの通常・笑顔、といの通常は作り直さない。
```
