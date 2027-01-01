# Cookbook by Pengusto

プロジェクト名：**Cookbook by Pengusto** · GitHub リポジトリ：[`pengusto/cookbook`](https://github.com/pengusto/cookbook)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/readme/cookbook-banner-storybook-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../assets/readme/cookbook-banner-storybook-v3.png">
  <img alt="AI生成イラスト：開いた料理本から広がるクリーム色とワインレッドのキッチンで、ワークフローカードの隣で料理するCookbookのペンギン。" src="../../assets/readme/cookbook-banner-storybook-v3.png">
</picture>

[![MIT](https://img.shields.io/badge/license-MIT-blue)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](../../README.md#build-and-verify) [![Beta](https://img.shields.io/badge/status-experimental_Beta-orange)](../../docs/public-release-review.md) [![CI](https://img.shields.io/badge/CI-launch_checks-grey)](https://github.com/pengusto/cookbook/actions/workflows/check.yml)

[English](../../README.md) · [Deutsch](README.de.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Español](README.es.md) · [한국어](README.ko.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md)

> Machine-translated documentation; no independent fluent-speaker review. Commands, identifiers and paths match the English source.

**コーディングの会話で、次の一歩に合うレシピを。**

Cookbook は Codex や Claude Code を使う開発者向けに、31 のワークフローを提供します。プロジェクトの計画、進捗確認、休止後の状況把握、共有前のレビュー、引き継ぎの整理に使えます。必要なときにレシピを選び、ホストとモデルが作業を行います。

**わかりやすい質問**か**料理の名前**を選んでください。両方とも同じ管理された指示から生成されます。ホストごとに一方の命名スタイルをインストールします。

**実験的な公開ベータ · 0.14.1.** [レシピを見る](https://pengusto.github.io/cookbook/cookbook.html) · [Plain](https://pengusto.github.io/cookbook/cookbook-plain.html)

## クイックスタート：命名スタイルを選ぶ

先に Codex や Claude Code をインストールしてログインしてください。例では Kitchen を使います。Codex で Plain を使う場合は `--ref plain` を指定します。両方とも同じプラグイン識別子を使うため、一度に一方だけをインストールします。パッケージのビルドはホストのインストールを変更しません。

Codex — ローカルビルドは不要：

```sh
codex plugin marketplace add pengusto/cookbook --ref kitchen
codex plugin add cookbook-by-pengusto@cookbook-by-pengusto-local
```

インストール後、新しい Codex セッションで試してください：

```text
$ask-the-chef Cookbook を説明し、長い休止の後でプロジェクトに戻るためのワークフローを勧めてください。
```

ガイドは説明と推薦を行い、推薦したワークフローを実行しません。Plain ではインストール時に `--ref plain`、会話では `$how-would-you-handle-this` を使います。

Claude Code — 先に下記のビルドと検証コマンドを実行してください：

```sh
claude plugin marketplace add ./dist/kitchen/claude --scope user
claude plugin install cookbook-by-pengusto@cookbook-by-pengusto-local --scope user
```

切り替える前にインストール済みパッケージをバックアップし、ホストの標準操作で Cookbook プラグインだけをアンインストールし、その marketplace 登録を削除してから別のスタイルを登録します。単独のコピーや旧版 vibe-coding-cookbook を併用しないでください。

スキルの個別インストールも可能です。保存先に同じワークフローが存在してはいけません。例では close-the-kitchen、plain では can-we-finish が作成されます。

```sh
python3 scripts/cookbook.py install kill-the-todos --variant kitchen --dest /empty/local/skills
```

Codex: `$close-the-kitchen` · Claude Code: `/cookbook-by-pengusto:close-the-kitchen`

`skills/<stable-id>/` → `catalog.json` → `dist/{plain,kitchen}/{codex,claude}` · `site/downloads/`: 4 plugin ZIPs + 62 individual ZIPs + `SHA256SUMS`.

## ビルドと検証

Git と Python 3.10+ が必要です。追加の Python パッケージは不要です。Codex または Claude Code は別途インストールしてログインしてください。コマンドはリポジトリのルートで実行します。

```sh
git clone https://github.com/pengusto/cookbook.git
cd cookbook
python3 scripts/launch_check.py
```

## レシピメニュー

すべての料理と材料の一覧は [RECIPES.md](../../RECIPES.md) にあります。

| Plain | Kitchen | 内容 | 役立つ場面 |
|---|---|---|---|
| How Would You Handle This? | Ask the Chef | 助言、適したスキル、Cookbook の紹介 | 使い始めるときや行き詰まったとき |
| Find Our Work | Find the Recipe | 以前の正しいチャット、リポジトリや成果物を探す | 以前の作業の場所や適切な版が分からない |
| Where Does This Chat Belong? | Find the Kitchen | チャットを適切なプロジェクトに割り当てます | チャットの所属先が必要なとき |
| Sort and Triage | Sort the Ingredients | メールなどの受信項目を整理します | 受信箱やコレクションを整理するとき |
| Catch Me Up | Back to the Kitchen | 長い休止後にプロジェクトへ戻る | 目的や決定、現在の状況を思い出したいとき |
| Where Were We? | What Was I Cooking? | 目標、決定事項、現在地を振り返る | 中断後に背景を取り戻したいとき |
| Untangle This Chat | Split the Menu | チャットを整理し、別チャットに適した話題を見つける | 会話が複雑で追いにくくなったとき |
| Help Me Focus | One Dish at a Time | 回答を読みやすく行動しやすくする | 集中しやすい形式やADHDに配慮した形式の依頼時 |
| How Do I Start? | Prep the Kitchen | アイデアから検証できる最初の一歩へ | アイデアを具体的に始めたいとき |
| Finish My Prompt | Finish My Order | 文脈に沿って書きかけのプロンプトを補う | 自動補完がないときや考えが途中のとき |
| Which Name Wins? | Name That Dish | PlainとKitchenの名前を一緒に考える | 製品やスキルに合う名前が必要なとき |
| Which One Wins? | Best on the Menu | 基準ごとの評点と総合評価で選択肢を比べる | 複数の製品・ツール・方法から選ぶとき |
| You Got This | You’re the Chef | 目標を引き受け、実装と検証を終えた成果まで進める | プロジェクトの目標と、その実現を任せたいとき |
| Set Up ai-dev | Open the Test Kitchen | テスト、テストビルド、承認後の main 向け PR 1 件を備え、ai-dev で自律作業できるようリポジトリを整える | ai-dev での自律作業向けにプロジェクトを一度整えたいとき。check は既存設定を検査するだけで変更しない |
| Am I Making Progress? | Are We Cooking? | 今の進め方が目標につながるか確認 | 作業が進んでいるか知りたいとき |
| Why Is It Broken? | Find the Bad Ingredient | 現在の不具合を再現し、対象を絞った修正を検証する | 今発生している具体的な不具合。過去の作業の振り返りとは別 |
| Reproduce This Bug | Make It Happen Again | バグを再現する | 症状は分かるが手順が不明なとき |
| Can We Simplify? | Trim the Recipe | 選んだ処理を動作を保って簡素化する | 指定範囲の不要な複雑さが対象。全体の書き直しではない |
| Review My Changes | Taste Before Serving | 変更から具体的な不具合と回帰を見つける | 自動修正を伴わない技術的な差分レビュー |
| Did I Leak? | Keep the Recipe Secret | 共有前に機密情報を確認 | ファイルやリポジトリを共有したいとき |
| Will They Sue Me? | Can I Serve This? | 法律上の疑問と利用上の障壁を整理 | 公開前、または具体的な疑問があるとき |
| Am I Ready to Share? | Ready to Serve | プロジェクトの公開準備を確認 | 他の人がプロジェクトを使う前に |
| What Did We Change? | What’s New on the Menu? | 確認できた変更から更新内容を書く | バージョンや作業範囲が完成したとき |
| Can We Finish? | Close the Kitchen | 作業を締めくくる、または引き継ぐ | 作業を終了、または引き継ぐとき |
| Here We Go Again | Why Did It Burn? | 過去の試行から学ぶ | 失敗や未実行の提案が繰り返されるとき |
| Should I Contribute? | Can I Cook This? | 上流への貢献を検討 | ツールの利用中に問題や改善点に気づいたとき |
| Draft My PR | Plate the Dish | PR の下書きを準備 | 貢献をレビューに備えるとき |
| Handle My PR Feedback | Touch Up the Dish | PR の指摘に対応する | 進行中の PR に新しい指摘が届いたとき |
| Clean Up After My PR | Wash Up After Cooking | PR 後の片付け | PR がマージ、終了、または置き換えられたとき |
| Catch Up With Upstream | Keep the Recipe Fresh | 上流の変更に合わせて自分の作業を更新する | 自分の作業の土台となるプロジェクトが変わったとき |
| Rotate the Stack | Check the Fridge | インストール済みツールを見直し、更新や置き換えを判断します | ツールが古い、重複している、または置き換えられるかもしれないとき |

[macOS プロファイル](../../skills/rotate-the-stack/macos.md)

追加モード：`$prep-the-kitchen explain <flow>` は既存コードを説明し、`$prep-the-kitchen choose <decision>` は選択肢を比較します。`$open-the-test-kitchen check` は既存の `ai-dev` 設定を変更せずに検査し、`$ready-to-serve verify-live <target>` は実際の配信を確認し、`$close-the-kitchen handoff <destination>` は引き継ぎを準備します。Plain では同じ引数で `$how-do-i-start`、`$set-up-ai-dev`、`$am-i-ready-to-share`、`$can-we-finish` を使います。これらの依頼だけでは変更を許可せず、引き継ぎの準備は転送の完了ではありません。

状況に応じた[選び方](../choosing-workflow.md)。現在の不具合には `$find-the-bad-ingredient`（Kitchen）または `$why-is-it-broken`（Plain）。実際の操作経路は `$youre-the-chef usertest <flow>` または `$you-got-this usertest <flow>` で確認します。自動修正は行わず、人間の参加者による調査ではありません。

`$youre-the-chef <goal>` または `$you-got-this <goal>` は、許可された作業を実行して結果を確認します。`plan` は残りの作業と範囲を相談し、`gauntlet` は有限の改善ループを追加し、`audit` は広範な実装をせずに所見を報告します。 スキルの呼び出しだけではタイマーは開始されません。明示的に指定した Codex Goal は複数ターンにわたって続行でき、定期実行には別の自動化が必要です。

## 更新

```sh
git status --short
git pull --ff-only
python3 scripts/launch_check.py
```

更新前に変更をコミットするか別途バックアップしてください。再ビルドはローカルパッケージを更新しますが、インストール済みキャッシュは更新しません。バックアップ後、標準のアンインストールと再インストールで更新します。Mac ガイドも参照してください。 [Mac setup](../../docs/mac-setup.md).

## ウェブサイト

独語・英語のページはシステムのライト／ダーク設定に従います。言語と命名スタイルは独立して切り替えられますが、スキルの説明は翻訳されません。ローカルプレビューを開始し、表示された URL を開いてください。公開 Beta サイトは GitHub Pages で提供されます。ストア審査は別です。

```sh
python3 scripts/cookbook.py serve --port 8767
```

`index.html` / `kitchen.html` (DE), `index-en.html` / `kitchen-en.html` (EN). [Website details](../../docs/landing-page.md).

## 制限と状態

パッケージ、ハッシュ、リンク、可搬ビルドの検証は自動化されています。メンテナーは 0.4.0 の十二のスキルの Desktop 選択画面と終了ガイドを確認しました。0.5.0 の新しい導入ガイドは、新規のネイティブ Codex 呼び出しで別途テストされています。これは各バージョンの記録であり、0.6.0 全体の視覚的受け入れ確認やストア承認ではありません。視覚的な Cookbook は 12 の UI 言語とシステム／ライト／ダークテーマに対応します。UI 言語はワークフローの指示を翻訳しません。任意のローカル MCP サイドバーは別パッケージです。

セキュリティや法務のレシピは検証を案内しますが、保証はしません。リポジトリとウェブサイトの公開はストア申請とは別です。インポートした Git 履歴と帰属情報は、承認された過去の連絡先ページも含めて保存されています。置き換えられた四つの GitHub リポジトリはメンテナーの承認で削除されました。 [0.5.0 acceptance](../../docs/acceptance-0.5.0.md) · [Release review](../../docs/public-release-review.md).

## 貢献とライセンス

issue や範囲を絞った pull request を歓迎します。共通のスキルソースのみを編集し、8言語の README を同期してください。独自コードとスキルは MIT、第三者アイコンは MIT/ISC の表記を保持します。イラストは AI 生成です。

[Contributing](../../CONTRIBUTING.md) · [MIT](../../LICENSE) · [Third-party notices](../../THIRD_PARTY_NOTICES.md) · [Maintenance](../../docs/maintenance.md).

既存の Cookbook ロゴを使用：Cormorant Garamond の字形輪郭は SIL OFL に従います。レシピのイラストは AI 生成であり、スクリーンショットやホストでの受け入れ確認を示すものではありません。[素材の出所とライセンス](../../THIRD_PARTY_NOTICES.md) · [ロゴガイド](../../assets/brand/GUIDE.md)。

## 開発を支援

Cookbook が役に立ったら、[私のオープンソース活動を支援](https://github.com/sponsors/pengusto)していただけます。
