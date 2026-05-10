# Claude Agent SDK

## 取得日時

2026-05-09 00:00:00

## 参照URL

- https://code.claude.com/docs/en/agent-sdk/overview
- https://platform.claude.com/docs/en/agent-sdk/overview
- https://github.com/anthropics/claude-agent-sdk-python
- https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk
- https://platform.claude.com/docs/en/managed-agents/overview

## 要点

- Claude Code SDK から改名された（旧名: Claude Code SDK）
- Claude Code が持つツール、エージェントループ、コンテキスト管理をプログラマブルに利用可能
- Python: `pip install claude-agent-sdk` / TypeScript: `npm install @anthropic-ai/claude-agent-sdk`
- Anthropic API キー or Amazon Bedrock / Google Vertex AI / Microsoft Azure Foundry に対応
- Opus 4.7（claude-opus-4-7）は Agent SDK v0.2.111 以降が必要

## 実装上の特徴

- **組み込みツール群（Claude Code 同等）**:
  - Read, Write, Edit: ファイルの読み書き・編集
  - Bash: ターミナルコマンド実行
  - Glob: パターンマッチでファイル検索
  - Grep: 正規表現でファイル内容検索
  - WebSearch, WebFetch: Web検索・ページ取得
  - Monitor: バックグラウンドスクリプト監視
  - AskUserQuestion: ユーザーへの確認質問（多肢選択対応）
- **シンプルな API**: `query()` 関数で非同期ジェネレーター形式でメッセージストリーミング
- **ライフサイクルフック（Hooks）**: `PreToolUse`, `PostToolUse`, `Stop`, `SessionStart`, `SessionEnd`, `UserPromptSubmit` などのコールバックで動作を検証・ログ・ブロック・変換
- **サブエージェント（Subagents）**: `AgentDefinition` で専門エージェントを定義し、メインエージェントがサブタスクを委譲。`parent_tool_use_id` でトレース可能
- **MCP (Model Context Protocol) 対応**: データベース・ブラウザ・API などの外部システムへの接続
- **パーミッション制御**: `allowed_tools` で利用可能ツールを事前承認、危険な操作をブロック
- **セッション管理**: `resume` オプションで前のセッションを再開、文脈を跨いだ継続作業が可能
- **設定ソース**: `.claude/` ディレクトリの Skills, Slash Commands, Memory (CLAUDE.md), Plugins に対応
- **権限モード**: `permissionMode: "acceptEdits"` 等でインタラクティブな承認フローを制御
- **マルチクラウド対応**: Bedrock (`CLAUDE_CODE_USE_BEDROCK=1`)、Vertex AI (`CLAUDE_CODE_USE_VERTEX=1`)、Azure Foundry (`CLAUDE_CODE_USE_FOUNDRY=1`) を環境変数で切り替え

## 比較観点メモ

- Claude Code CLI と同等の機能をライブラリとして利用できる点が最大の特徴
- Anthropic Client SDK（手動ツールループ実装）との対比: Agent SDK はツール実行を自動管理
- Managed Agents（ホスト型 REST API）との対比: Agent SDK は自前のプロセス内でエージェントループが動作
- コーディング系タスク（バグ修正、リファクタリング、コードレビュー）に特化した組み込みツールが豊富
- MCP サーバーとの連携で外部サービスへの接続を拡張可能（Playwright 等）
- TypeScript SDK には Claude Code バイナリが Optional Dependency として同梱（別途インストール不要）
- プロダクション向けには Managed Agents への移行パスが提供されている
- ブランディングガイドライン: "Claude Agent"（推奨）、"Claude Code" や "Claude Code Agent" は不可
