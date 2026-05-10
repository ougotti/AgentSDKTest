# Claude Agent SDK

## 取得日時

2026-05-10 14:16:00

## 参照URL

- https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview
- https://code.claude.com/docs/llms.txt
- https://code.claude.com/docs/en/agent-sdk/overview.md
- https://code.claude.com/docs/en/agent-sdk/quickstart.md

## 要点

- Claude Code をライブラリとして使用し、本番AIエージェントを構築できる SDK
- 旧称「Claude Code SDK」→「Claude Agent SDK」に改名（v0.2.111以降）
- Python / TypeScript の両言語に対応
- インストール: `pip install claude-agent-sdk` / `npm install @anthropic-ai/claude-agent-sdk`
- 必要環境変数: `ANTHROPIC_API_KEY`
- Amazon Bedrock / Google Vertex AI / Microsoft Azure にも対応
- Claude Code本体の全機能（ツール・エージェントループ・コンテキスト管理）をプログラマブルに利用可能

## 実装上の特徴

- **Built-in Tools**: Read / Write / Edit / Bash / Glob / Grep / WebSearch / WebFetch / Monitor / AskUserQuestion など豊富なビルトインツール
- **Hooks**: PreToolUse / PostToolUse / Stop / SessionStart / SessionEnd / UserPromptSubmit など実行ライフサイクルの各ポイントでカスタムコードを実行
- **MCP対応**: MCPサーバーに接続して外部ツールを利用（transport種別/ツール検索/認証/エラー処理）
- **Subagents**: コンテキスト分離・並列実行・専門化された指示を適用するサブエージェントの定義と呼び出し
- **Sessions**: 会話履歴を永続化（continue/resume/fork パターン）
- **Streaming Output**: リアルタイムにテキストとツール呼び出しをストリーム
- **Structured Output**: JSON Schema / Zod / Pydantic を使用した型安全な構造化出力
- **Permissions**: permissionMode（acceptEdits等）+ Hooks + 宣言的allow/denyルールでツール使用を制御
- **Checkpointing**: ファイル変更追跡・任意ポイントへのロールバック
- **Observability**: OpenTelemetry でトレース・メトリクス・イベントをエクスポート
- **Cost Tracking**: トークン使用量・コスト推定・プロンプトキャッシュ設定
- **Tool Search**: 数千ツールにスケール（必要なものだけをオンデマンドでロード）
- **Agent Teams**: 複数のClaude Codeインスタンスを協調させるチーム編成（共有タスク・エージェント間メッセージング）

### コードサンプル（Python）

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for message in query(
        prompt="Find and fix the bug in auth.py",
        options=ClaudeAgentOptions(allowed_tools=["Read", "Edit", "Bash"]),
    ):
        print(message)

asyncio.run(main())
```

### コードサンプル（TypeScript）

```typescript
import { query } from "@anthropic-ai/claude-agent-sdk";

for await (const message of query({
  prompt: "Find and fix the bug in auth.ts",
  options: { allowedTools: ["Read", "Edit", "Bash"] }
})) {
  console.log(message);
}
```

### Hooks サンプル（監査ログ）

```python
async def log_file_change(input_data, tool_use_id, context):
    file_path = input_data.get("tool_input", {}).get("file_path", "unknown")
    with open("./audit.log", "a") as f:
        f.write(f"{datetime.now()}: modified {file_path}\n")
    return {}

options=ClaudeAgentOptions(
    permission_mode="acceptEdits",
    hooks={"PostToolUse": [HookMatcher(matcher="Edit|Write", hooks=[log_file_change])]}
)
```

## 比較観点メモ

- 言語: Python + TypeScript（両言語対応）
- モデル: Claudeモデル（claude-opus-4-7 など）、Bedrock/Vertex/Azure対応
- マルチエージェント: Subagents（並列実行・コンテキスト分離）、Agent Teams
- ストリーミング: 対応（リアルタイム）
- トレーシング: OpenTelemetry統合
- 音声対応: 現時点では公式ドキュメントに記載なし
- MCP対応: ビルトイン（MCP serverへの接続）
- セッション管理: Sessions（continue/resume/fork）
- セキュリティ: permissionMode + ファイルCheckpointing + セキュアデプロイガイド
- ガードレール: Hooks（PreToolUse/PostToolUse でバリデーション）
- 料金: Anthropic API利用料（またはBedrock/Vertex/Azure）
- 特記: Claude Code自体の機能（CLAUDE.mdメモリ、スキル、コマンド）をSDKから利用可能
