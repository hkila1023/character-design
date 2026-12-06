# SD キャラの画風の特徴（美少女ゲーム系。2026-12-03）

ユーザーが「いわゆるエロゲー（全年齢版もある美少女ゲーム）の SD キャラを参考にすること」と指示し、参考画像を7枚送った（pixiv の作品。美少女ゲームの SD 設定画集のページを含む）。画像そのものは他人の作品なのでリポジトリに置かず、Claude が読み取った「画風の共通点」だけを言葉にする。

## 使い方の決まり
- 特定の作品・キャラ・絵師の絵をそっくり写さない。下の特徴を組み合わせたオリジナルにする
- 参考画像には露出の多い衣装や性的な台詞もあるが、取り入れるのは画風（頭身・目・髪・塗り・線）だけ。キャラは制服など、性的でないものにする

## 特徴（7枚の共通点）
- 頭身：約 2.5〜3 頭身（参考元）。ただし、しるべ・といは 2 頭身にする（2026-12-06 22:33 ユーザー決定）。頭が大きく、体は細く小さい。足は小さく先が細い。全身で立つ
- 髪：量が多く、体より幅が広がる。太い束が先で尖って分かれる。アホ毛が多い。髪の先に向かって色が変わるグラデーション（例：黒 → 暖かい茶色、ピンク → 淡い色）。つやは細い線ではなく、淡い楕円の斑点をいくつも散らす
- 目：とても大きく縦長（2人とも。2026-12-06 21:46 に相方も縦長に戻した）。丸い顔の低めの位置にあり、左右の間隔が広い。瞳は上が濃く下が明るい縦のグラデーション。大きな白い光（1つ）＋小さな光。上まぶたの線が太い
- 頬：薄い赤みに、斜めの短い線（ハッチング）を数本
- 鼻・口：鼻はほぼ描かない。口は小さく単純
- 線：色は黒ではなく、こげ茶・赤みの茶色など。外周（シルエットの縁）の線は太め、内側の線は細め。強弱がはっきりある（2026-12-06 ユーザー指摘で修正。以前は「細い」と書いていた）
- 外周：キャラ全体を太い白の縁取り（ステッカーのような白フチ）で囲む。ただし生成では白フチを描かせず、必要なときだけ `scripts/sticker_outline.py --white 14` で付ける（2026-12-06 14:47 ユーザー決定）
- 塗り：平らな下塗り＋影 1〜2 段のアニメ塗り＋やわらかいグラデーション。影は紫やピンク寄りの色。服のしわは少ない
- 手：小さいが指は描かれることが多い。口元や胸元に手を寄せるポーズが多い
- 表情：漫画の記号を多く使う（ぐるぐる目、汗、ハート、Zzz、花、まるで細く閉じた目など）
- 設定画の形：衣装ごとに 4 色の色見本（ひし形）を並べる

## 指示文の部品（英語。Claude の要約）
```text
chibi SD anime girl, about 2.5 heads tall, Japanese bishoujo game SD sprite style, full body standing, voluminous hair split into large flowing pointed locks wider than the body, hair color gradient toward the tips, scattered soft pale oval highlight spots on the hair, very large vertically long eyes placed low on a round face, irises with vertical gradient from dark top to bright bottom, in both eyes one big oval white highlight at the upper left of the iris and one small round white highlight at the lower right (same for both characters), thick upper lash line, light blush with small diagonal hatch lines, tiny nose, small simple mouth, small hands, tiny feet, thick outer contour line and thinner inner lines in warm reddish-brown, clear line-weight variation, flat base colors with one or two soft cel shadows tinted purple-pink and a few gentle gradients, no white sticker outline (added later by script only when needed)
```
- 7-3（AI感を抜く指定）と組み合わせるときは、「no rim light, no bloom, no metallic shine」を足す。参考画像は髪のつやも目の光もあるので、「つやを無くす」ではなく「大きく単純な形にする」

## 弱い点
- 7枚のうち6枚は同じ画集（同じ絵師）のもの。「美少女ゲームの SD 全般」の特徴というより、この人の画風に寄っている可能性がある
