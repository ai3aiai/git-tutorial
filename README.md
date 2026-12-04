# git-tutorial

## Demo

## SBOM / 脆弱性確認

ワークフロー `.github/workflows/sbom-and-vuln-check.yml` は、GitHub標準機能だけでSBOMの出力と脆弱性の確認を行います。

### ジョブの内容

- `sbom`（push / 定期実行 / 手動実行）: mainのDependency graphからSPDX形式のSBOM（`sbom.spdx.json`）を取得し、artifact `sbom` として保存します。パッケージ数をSummaryに書きます。
- `dependabot-alerts`（push / 定期実行 / 手動実行）: mainで未対応のDependabot alertのうち、High以上（high/critical）を一覧にしてSummaryに書きます。1件でもあれば失敗します。
- `dependency-review`（pull_request）: PRで追加・変更される依存に、High以上の脆弱性があれば失敗します。

### 成果物の場所

- Actions の実行結果 → `sbom` artifact（SBOMのJSON）
- 各ジョブの Summary（パッケージ数、Dependabot alertの一覧）
- Security タブ → Dependabot alerts

### SBOMを手動で取得する方法

Insights → Dependency graph → Export SBOM

### 前提設定

Settings で Dependabot alerts を有効にしてください。

### 制約

- SBOMとアラートはデフォルトブランチ（main）の状態を反映します。
- push直後はDependency graphの更新が間に合わないことがあります。その場合は、手動で再実行してください。
- SBOMの形式はSPDXのみです。

### demo-app について

`demo-app/` は脆弱性を検出する確認用に、意図的に古い依存関係を含めています。そのため `sbom-and-vuln-check` のジョブが失敗するのは想定どおりです。デプロイしないでください。
