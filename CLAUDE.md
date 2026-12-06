# キャラクターデザイン（共通の決まり）

オリジナルキャラクターの設定と見た目の基準を管理するリポジトリ。チャンネルをまたいで使う。

- 手順：`.claude/skills/character-design/SKILL.md`（キャラデザの作業は必ずこれに従う）
- 台帳：`characters/<キャラ名>/bible.md`。生成の前に必ず読む。一覧は `characters/README.md`
- 画像生成の道具の優先順位とプロンプトの型：hkila1023/trendnote20261016 の `image-prompts/SKILL.md`・`image-prompts/templates.md`
- 保存は main へ直接 commit・push（ブランチ・PR は使わない）。commit メッセージに変更点を1行
- 画像ファイルそのものは commit しない（非公開素材の Artifact やドライブに置き、場所と Canva の media_id だけ書く）
- 既存の作品のキャラクター・実在の人物・ブランドに似せない
- fal は従量課金のため、ユーザーが明示的に頼んだときだけ使う
- クレジットの上限に達している道具や、使えない AI（拒否・エラーになるもの）は使わない（2026-12-06 ユーザー指示）。2026-12-06 時点で Canva はクレジット上限、Hugging Face は ZeroGPU の上限と安全フィルターの拒否のため使わず、Moda を使う
- 報告：日本語の書き言葉、箇条書き、結論を先に、単位は [] で書く。Claude 側とユーザー側のタスクを分ける
- 作業の区切りで HANDOVER.md を更新して commit する
