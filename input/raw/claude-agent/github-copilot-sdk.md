# GitHub Copilot SDK

## 取得日時

2026-05-09 00:00:00

## 参照URL

- https://github.com/github/copilot-sdk
- https://github.blog/changelog/2026-04-02-copilot-sdk-in-public-preview/
- https://docs.github.com/en/copilot
- https://learn.microsoft.com/en-us/agent-framework/agents/providers/github-copilot
- https://github.com/github/copilot-sdk/blob/main/docs/integrations/microsoft-agent-framework.md

## 要点

- 2026年4月2日にパブリックプレビュー開始
- Copilot CLI の本番実証済みエージェントランタイムをプログラマブルに公開
- 5言語対応: Node.js/TypeScript、Python、Go、.NET、Java
- GitHub Copilot サブスクリプションが必要（BYOK ユーザーを除く）
- 現在は「パブリックプレビュー」段階（開発・テスト用途想定）

## 実装上の特徴

- **アーキテクチャ**: 全 SDK が JSON-RPC 経由で Copilot CLI サーバーと通信。Node.js・Python・.NET では CLI が自動バンドル（別途インストール不要）
- **インストール**:
  - Node.js/TypeScript: `npm install @github/copilot-sdk`
  - Python: `pip install github-copilot-sdk`
  - Go: `go get github.com/github/copilot-sdk/go`
  - .NET: `dotnet add package GitHub.Copilot.SDK`
  - Java: Maven/Gradle 経由
- **カスタムエージェント/スキル/ツール定義**: ドメイン固有のエージェント動作をカスタマイズ可能
- **システムプロンプトのきめ細かいカスタマイズ**: プロンプト全体を再作成せず、特定セクションを `replace`、`append`、`prepend`、または動的 `transform` で調整
- **ストリーミング**: リアルタイムストリーミング応答対応
- **Blob 添付**: 画像やバイナリデータのインライン添付
- **OpenTelemetry 対応**: 分散トレーシングが標準装備
- **許可フレームワーク**: 操作の細粒度な制御
- **MCP 対応、フック、スキル機能**: 拡張性を確保
- **複数 LLM 対応**: Copilot モデルに加え BYOK（独自 API キー）も利用可能
- **認証方法**: GitHub 認証済みユーザー、OAuth GitHub アプリ、環境変数、BYOK
- **Microsoft Agent Framework 統合**: Azure OpenAI、Anthropic など他プロバイダーとのマルチエージェントワークフローを構成可能

## 比較観点メモ

- GitHub エコシステム（リポジトリ、Issue、PR 等）との親和性が高い
- Copilot CLI を再利用しているため、Copilot ユーザーにとっては馴染みやすい
- パブリックプレビュー段階のため、本番利用には注意が必要
- Microsoft Agent Framework との統合が可能で、エンタープライズの既存 MS スタックに組み込みやすい
- GitHub Copilot サブスクリプションコストが前提条件となる（API 単体課金ではない）
- 各プロンプトがプレミアムリクエスト枠にカウントされるためコスト管理が重要
- 5言語対応は SDK の中でも最も広い言語カバレッジ
- コーディング以外のタスクにも使えるが、コード生成・開発補助が主なユースケース
