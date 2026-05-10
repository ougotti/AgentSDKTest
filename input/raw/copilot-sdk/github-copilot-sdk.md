# GitHub Copilot SDK（Copilot Extensions / MCP）

## 取得日時

2026-05-10 14:16:00

## 参照URL

- https://docs.github.com/en/copilot/building-copilot-extensions/about-building-copilot-extensions

## 要点

- GitHub Copilot の機能を拡張する手段として、主に **Model Context Protocol (MCP)** を採用
- MCP はオープン標準プロトコルで、LLMとデータソース/ツールを標準化された方法で接続する
- GitHub MCP Server が公式提供されており、Copilot のあらゆる操作面（IDE・CLI・クラウドエージェント）で利用可能
- 独自の「Copilot Extensions SDK」という形式ではなく、MCPエコシステムを通じた拡張が主流
- GitHub MCP Registry: パートナーとコミュニティのMCPサーバーのキュレーションリスト（パブリックプレビュー中）

## 実装上の特徴

- **GitHub MCP Server**: GitHubが提供・メンテナンスするMCPサーバー
  - コード関連タスクの自動化・効率化
  - サードパーティツール（Cursor, Windsurf等）からGitHubのコンテキストとAI機能を活用
  - クラウドベースのワークフロー（デバイス問わず、ローカルセットアップ不要）
  - GitHub ツール（Copilotクラウドエージェント、コードスキャン）を呼び出し

- **MCP対応クライアント（IDEs）**: VS Code / JetBrains / Xcode / Visual Studio / Eclipse / Cursor / Windsurf
  - ローカルMCPサーバー: 幅広くサポート
  - リモートMCPサーバー: VS Code / Visual Studio / JetBrains / Xcode / Eclipse / Cursor / Windsurf（OAuth or PAT認証）

- **Copilot CLI**: ローカル・リモートMCPサーバーの両方をサポート、GitHub MCPサーバーはビルトイン

- **Copilot Cloud Agent**: リポジトリレベルで設定されたMCPサーバーをサポート（GitHub MCPサーバーとPlaywright MCPサーバーがデフォルト設定）

- **Toolset Customization**: ツールセットで機能グループの有効/無効を切り替え可能
  - 必要なツールセットのみ有効化 → AIアシスタントのパフォーマンス・セキュリティ向上
  - ツール選択精度の向上・コンテキストウィンドウのトークン節約

- **セキュリティ**: Push Protectionにより、AIが生成したレスポンス内のシークレットをブロック
  - GitHub Advanced Security適用リポジトリでも対応

- **ポリシー管理**: 企業・組織レベルでMCP使用の有効/無効を設定（Copilot Business/Enterprise向け）
  - デフォルト: 無効
  - Copilot Free / Pro / Pro+ はポリシーの対象外

- **Remote Access**: VS Code上のCopilot Chat経由でリモートGitHub MCPサーバーにローカルセットアップなしでアクセス可能

## 比較観点メモ

- アプローチ: 独自SDKではなく、MCPプロトコル（オープン標準）による拡張が主軸
- 言語: MCP準拠であればプログラミング言語を問わない（サーバー実装依存）
- モデル: Copilot（内部的にGPT-4o等を使用）
- マルチエージェント: Copilot Cloud Agent + MCP経由でエージェント拡張
- ストリーミング: Copilot Chat経由でサポート
- トレーシング: 公式ドキュメントには詳細記載なし（MCPサーバー側に依存）
- 音声対応: 公式ドキュメントには記載なし
- MCP対応: MCPがコア拡張手段
- セッション管理: Copilot Chat・IDEのセッションに依存
- セキュリティ: Push Protection・GitHub Advanced Security統合
- ガードレール: ツールセット制限・ポリシー管理
- 料金: GitHub Copilot サブスクリプション（Free / Pro / Business / Enterprise）
- 特記: GitHub自体のコンテキスト（リポジトリ・PR・Issues・Actions）をAIが参照可能
- 特記: GitHub MCP Registry でコミュニティMCPサーバーを発見・利用可能
