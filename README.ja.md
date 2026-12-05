<p align="center">
  <img src="assets/lumosylva-skills-logo.svg" alt="Lumosylva Skills ロゴ" width="112" height="112">
</p>

<h1 align="center">Lumosylva Skills</h1>

<p align="center">
  <a href="https://github.com/Lumosylva/lumosylva-skills/releases/latest"><img src="https://img.shields.io/github/v/release/Lumosylva/lumosylva-skills" alt="最新リリース"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Lumosylva/lumosylva-skills" alt="ライセンス"></a>
  <a href="https://www.skills.sh/lumosylva/lumosylva-skills"><img src="https://img.shields.io/badge/skills.sh-Compatible-2ea44f" alt="skills.sh 対応"></a>
</p>

<p align="center"><a href="README.md">English</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a></p>

構造化されたソフトウェア開発ワークフローのための Agent Skills 集です。`skills` CLI でインストールできます。

## 設計方針

Lumosylva Skills は調査、アイデア検討、計画、実装、レビューを別々のモードに分け、それぞれの役割と権限範囲を定めています。スキルをインストールしてもモードは自動で有効にならず、Agent の既存の指示や権限を上書きしません。

## スキル一覧

このリポジトリでは `skills/<skill-name>/SKILL.md` の構成を採用しています。

| スキル | 用途 |
|------|------|
| [general-spec](skills/general-spec/SKILL.md) | 任意のワークフローガイドとタスク記録テンプレート |
| [project-research](skills/project-research/SKILL.md) | コードベースを調査 |
| [project-innovate](skills/project-innovate/SKILL.md) | 複数のアプローチを検討 |
| [project-plan](skills/project-plan/SKILL.md) | 実装計画を作成 |
| [project-execute](skills/project-execute/SKILL.md) | 承認された計画を実行 |
| [project-review](skills/project-review/SKILL.md) | 実装結果をレビュー |

各モードのスキルは単独で利用できます。ワークフロー概要や任意のタスク記録テンプレートが必要な場合は `general-spec` もインストールしてください。

## ワークフロー概要

```
調査 -> アイデア検討 -> 計画 -> 実行 -> レビュー
                            ^        |
                            +-- 課題（project-plan を再度依頼）
```

必要な段階のスキルを明示的に呼び出してください。新しい会話でモードが自動的に有効になることはなく、完了や失敗によってモードが自動で切り替わることもありません。

## 5つの協業モード

| モード | スキル | 目的 | 主な作業 |
|------|------|------|----------|
| 調査 | `project-research` | 要件とコードベースを把握 | ファイルを読み、制約を報告。既定では作業ツリーを変更しない |
| アイデア検討 | `project-innovate` | アプローチを比較 | 実装せずに選択肢とトレードオフを検討 |
| 計画 | `project-plan` | 実装計画を定める | 計画を提示。コードは変更しない |
| 実行 | `project-execute` | 承認済み計画を実装 | 合意した範囲で変更し、結果を検証 |
| レビュー | `project-review` | 実装を評価 | 差異やリスクを報告。既定では修正やコミットを行わない |

## 使用例

実装前に最終計画を提示します。ユーザーが `project-execute` を明示的に呼び出すと、拒否や修正依頼がない限り、その計画を承認したものとして扱います。その後、合意範囲に沿って実行し、検証結果を報告します。

<p align="center">
  <img src="assets/project-plan.png" alt="ユーザー確認待ちのプロジェクト計画" width="900">
</p>
<p align="center"><em>作業を計画し、実装範囲を確認します。</em></p>

<p align="center">
  <img src="assets/project-execute.png" alt="プロジェクトの実行と検証結果" width="900">
</p>
<p align="center"><em>承認済み計画を実行し、完了内容とテスト結果を報告します。</em></p>

ステップを確認した後、`YOLO_MODE=On` を指定すると、承認済み計画の残りのステップを途中確認なしで続けて実行できます。各ステップの検証と結果の記録は引き続き行います。

<p align="center">
  <img src="assets/yolo-mode-on.png" alt="実行中に YOLO_MODE=On を指定する例" width="900">
</p>
<p align="center"><em>YOLO_MODE=On で承認済みチェックリストを中断せずに進めます。</em></p>

## インストール

```bash
npx skills add Lumosylva/lumosylva-skills
```

CLI が Agent を検出する場合と、インストール先の選択を求める場合があります。必要なスキルを選択してください。各モードは個別に利用できます。インストールせずに一覧を表示するには：

```bash
npx skills add Lumosylva/lumosylva-skills --list
```

## モードの利用方法

Agent のスキル画面、または「project-research でこの問題を調査して」のような指示でスキルを明示的に呼び出してください。`/project-research` のようなショートカットを使えるかどうかはクライアントによります。「はい」と答えただけでは `project-execute` は有効になりません。実行する際はそのスキルを明示的に呼び出してください。最終計画が提示済みであれば、明示的な Execute の呼び出しは既定で計画の承認を意味します（拒否や修正依頼がある場合を除く）。

モード中の返信は `[MODE: RESEARCH]`、`[MODE: INNOVATE]`、`[MODE: PLAN]`、`[MODE: EXECUTE]`、`[MODE: REVIEW]` のいずれかで始まり、その後はユーザーの言語で続きます。調査、アイデア検討、計画、レビューは既定で読み取り専用です。ブランチ作成、コミット、プッシュには別途明示的な許可が必要です。Execute には提示済みの最終計画と明示的な呼び出しが必要です。呼び出しは既定で計画を承認し、計画と実行状況を `.tasks/` に記録することも許可します。計画外の変更には改訂計画が必要です。

任意の `general-spec` スキルにはワークフロー概要と再利用可能なタスク記録テンプレートがあります。インストールしても他のモードスキルは自動で読み込まれず、有効にもなりません。

### Execute のタスク記録

タスク記録先は、ユーザーが指定したプロジェクトパス、現在のディレクトリが属する Git worktree のルート、クライアントが提供する唯一のプロジェクト／ワークスペースルート、現在の作業ディレクトリの順に選びます。クライアントの候補が複数あり判別できない場合はユーザーに確認します。`.tasks/` がなければ作成し、計画、チェックリスト、該当するインターフェースとデータ規約、検証項目、進捗を `YYYY-MM-DD_plan-xxx.md` に保存します。ファイルは排他的かつ上書きなしで作成し、名前が競合した場合は別の接尾辞で再試行します。安全な排他的作成ができない場合は停止し、タスクファイルに記録したと偽らず、返信でブロッカーを報告します。

### ステップごとの確認

`YOLO_MODE` は承認済み Execute 計画の確認方法だけを制御します。これは1回の `project-execute` 呼び出しに対する会話上の設定であり、OS 環境変数でも永続設定でもありません。呼び出し時に `YOLO_MODE=Ask` または `YOLO_MODE=On` を指定できます。省略時は `Off` です。

- **Off**（既定）：チェックリストの各トップレベル項目を始める前に確認します。1回の承認で、その項目に記載された関連変更をカバーします。
- **Ask**：独立してレビューできる変更グループごとに確認します。1つのグループには、計画された成果を提供・検証するために必要な実装、直接関連するテスト、ドキュメント変更が含まれます。独立した受け入れ条件があり、個別に提供または取り消し可能な場合のみ分割します。ファイル、行、ツール呼び出し単位では分けません。計画で許可された読み取り専用の調査や検証には追加確認は不要です。
- **On**：承認済み計画の範囲内で途中確認なしに続けて実行します。

これらはモデル向けの手順であり、強制機構ではありません。承認範囲を広げたり、クライアントやツールの権限、別途必要な許可を回避したりするものではありません。

## コントリビューション

Issue や Pull Request を歓迎します。

## ライセンス

MIT License。[LICENSE](LICENSE) を参照してください。
