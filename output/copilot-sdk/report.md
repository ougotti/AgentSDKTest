# Agent SDK 比較レポート

> 作成日時: 2026-05-10 14:16:10  
> 対象SDK: OpenAI Agents SDK / Claude Agent SDK / GitHub Copilot SDK（MCP拡張）

---

## 1. 概要

2026年5月時点における主要3つのAgent SDKの最新公式情報をもとに、アーキテクチャ・機能・実装感を比較する。

| SDK | 提供元 | アプローチ | 主要言語 |
|-----|--------|-----------|--------|
| **OpenAI Agents SDK** | OpenAI | Pythonライブラリ（旧Swarmの後継） | Python |
| **Claude Agent SDK** | Anthropic | Claude Codeをライブラリ化（旧Claude Code SDK） | Python / TypeScript |
| **GitHub Copilot SDK（MCP）** | GitHub | MCPプロトコル経由の拡張（独自SDKではない） | 言語非依存 |

### 基本コンセプトの違い

- **OpenAI Agents SDK**: 少数のプリミティブ（Agent・Handoffs・Guardrails）を組み合わせて、複雑なエージェント関係をPythonで表現することを重視。「Python-first」設計で学習コストが低い。
- **Claude Agent SDK**: Claude Codeそのものをライブラリとして活用。ファイル操作・コマンド実行・Web検索などのビルトインツールを備え、コーディングエージェントに特化した豊富な機能を提供。
- **GitHub Copilot SDK（MCP）**: 独自のプログラミングSDKではなく、MCP（Model Context Protocol）というオープン標準を採用。IDE・CLI・クラウドエージェント横断でGitHubのコンテキストをAIに提供する拡張基盤。

---

## 2. ユースケース

### OpenAI Agents SDK に向いているケース

- **マルチエージェントオーケストレーション**: TriageエージェントがHandoffsで専門エージェントに振り分けるパターン
- **音声エージェント**: `gpt-realtime-2` を使った低遅延リアルタイム音声インターフェース
- **Sandbox内コーディングエージェント**: 隔離ワークスペースでコードを実行・テストするエージェント
- **Fine-tuningパイプライン**: トレース結果を活用してモデルを継続改善するループ
- **OpenAIエコシステムとの密結合が必要な場合**

### Claude Agent SDK に向いているケース

- **コードベースの自律的な探索・修正**: バグ発見・自動修正・リファクタリングなどのコーディングエージェント
- **複雑なファイルシステム操作**: Read/Write/Edit/Bash/Glob/Grepを駆使した複合タスク
- **監査要件のあるエンタープライズ用途**: Hooks + Checkpointing + OpenTelemetry による完全な可観測性
- **数千ツールに対応するスケーラブルなエージェント**: Tool Search機能
- **大規模チーム開発**: Agent Teamsで複数Claudeインスタンスを協調させる

### GitHub Copilot SDK（MCP）に向いているケース

- **GitHub DevOpsワークフローへの統合**: PR自動レビュー・Issueトリアージ・コードスキャン
- **既存IDEへのシームレスな組み込み**: VS Code / JetBrains / Xcode 等に追加設定なしで統合
- **エンタープライズガバナンス重視**: 組織・企業レベルのポリシー管理
- **コミュニティMCPサーバーの活用**: GitHub MCP Registry からサードパーティツールを組み合わせる
- **CI/CDパイプラインへのAI組み込み**: GitHub Actions / GitLab CI/CD 経由

---

## 3. SDK別の実装感

### 3.1 OpenAI Agents SDK

インストールは `pip install openai-agents` のみで、最小限のコードでエージェントが起動できる。

```python
from agents import Agent, Runner

agent = Agent(name="Assistant", instructions="You are a helpful assistant")
result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)
```

**特徴的な実装パターン:**

- `@function_tool` デコレータで任意のPython関数をツール化（Pydantic自動スキーマ生成）
- Handoffs で専門エージェントへの委任を宣言的に記述
- Guardrails を並列実行し入力/出力を検証

マルチエージェント構成（Handoffs パターン）:

```python
triage_agent = Agent(
    name="Triage Agent",
    instructions="Route each homework question to the right specialist.",
    handoffs=[history_tutor_agent, math_tutor_agent],
)
result = await Runner.run(triage_agent, "Who was the first president?")
print(f"Answered by: {result.last_agent.name}")
```

**実装感まとめ**: Pythonらしい直感的なAPI。少ない抽象レイヤーで複雑なマルチエージェントが実現できる。音声対応・Sandbox・Guardrails が標準搭載されており、OpenAI API に慣れた開発者にとっては最速の選択肢。

---

### 3.2 Claude Agent SDK

Claude Codeが持つ豊富なビルトインツール（Read/Write/Edit/Bash/Glob/Grep/WebSearch/WebFetch等）をそのままプログラマブルに利用できる。Python・TypeScript 両言語をサポート。

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for message in query(
        prompt="Find and fix the bug in auth.py",
        options=ClaudeAgentOptions(allowed_tools=["Read", "Edit", "Bash"]),
    ):
        if hasattr(message, "result"):
            print(message.result)

asyncio.run(main())
```

**特徴的な実装パターン:**

- `async for` によるストリーミングループでリアルタイムに進捗を取得
- Hooks でライフサイクルに割り込み（監査ログ・バリデーション・ブロック）
- permissionMode（`acceptEdits` 等）でファイル変更の自動承認を制御
- Checkpointing でファイル変更を追跡・ロールバック可能

TypeScriptでも同等に実装可能:

```typescript
import { query } from "@anthropic-ai/claude-agent-sdk";

for await (const message of query({
  prompt: "Find and fix the bug in auth.ts",
  options: { allowedTools: ["Read", "Edit", "Bash"] }
})) {
  if ("result" in message) console.log(message.result);
}
```

**実装感まとめ**: ストリーミングファーストなAPI設計で、エージェントの思考プロセスをリアルタイムに観察しやすい。コーディングタスクへの特化度が高く、ビルトインツールが豊富なため、ツール定義の手間が少ない。OpenTelemetry統合による可観測性・Checkpointingによるロールバックはエンタープライズ用途に強い。

---

### 3.3 GitHub Copilot SDK

厳密には「SDK」ではなく、**MCPプロトコルを介した拡張フレームワーク**である。独自のプログラミングAPIを学ぶのではなく、MCPサーバーの仕様に従ってツールを実装する。

```json
// .vscode/mcp.json（MCPサーバー設定例）
{
  "mcpServers": {
    "github": {
      "command": "gh",
      "args": ["mcp", "start"]
    }
  }
}
```

**特徴的な実装パターン:**

- GitHub MCP Serverはビルトインで設定不要（Copilot CLI でそのまま使用可能）
- ツールセットで機能グループを細かく制御（使用しないツールを無効化してトークン節約）
- Push Protectionによってシークレット漏洩をAIレスポンスレベルで防止
- 企業・組織管理者がMCP使用ポリシーを一元管理（Copilot Business/Enterprise）

**実装感まとめ**: プログラマブルなエージェントを1から構築するというよりも、既存のGitHubワークフロー（PR・Issues・Actions）にAIを組み込む用途に特化。MCPという標準プロトコルを採用しているため、Copilot以外のAIツール（Cursor・Windsurf等）とも接続できる汎用性がある。コーディング速度の向上や開発フロー自動化のROIを重視するチームに適している。

---

## 4. 比較表

| 観点 | OpenAI Agents SDK | Claude Agent SDK | GitHub Copilot SDK（MCP） |
|------|------------------|-----------------|--------------------------|
| **対応言語** | Python（主）、非Python対応も一部 | Python + TypeScript | 言語非依存（MCP標準） |
| **基盤モデル** | OpenAIモデル（GPT-4o等）+ 非OpenAI対応 | Claudeモデル（Opus 4.7等）+ Bedrock/Vertex/Azure | Copilot内部モデル（GPT-4o等） |
| **インストール** | `pip install openai-agents` | `pip install claude-agent-sdk` / `npm install @anthropic-ai/claude-agent-sdk` | 設定ファイル（JSON）またはGitHub CLIで即利用 |
| **マルチエージェント** | Handoffs / Agents-as-Tools | Subagents（並列・コンテキスト分離）/ Agent Teams | Copilot Cloud Agent + MCP経由 |
| **ビルトインツール** | Function Tools（@デコレータ）+ MCP統合 | Read/Write/Edit/Bash/Glob/Grep/WebSearch等 多数 | GitHub MCP Server（PR/Issues/Actionsアクセス） |
| **MCP対応** | ✅ ビルトイン統合 | ✅ ビルトイン統合 | ✅ コア拡張手段（MCP = すべて） |
| **ストリーミング** | ✅ 対応 | ✅ 対応（リアルタイム）| ✅ Copilot Chat経由 |
| **トレーシング** | OpenAI Dashboard Trace Viewer | OpenTelemetry統合 | MCPサーバー側に依存（標準なし） |
| **音声対応** | ✅ Realtime Agents（gpt-realtime-2）| ❌ 公式ドキュメントに記載なし | ❌ 公式ドキュメントに記載なし |
| **セッション管理** | Sessions（永続メモリ）| Sessions（continue/resume/fork）| IDE/Copilot Chatのセッションに依存 |
| **ガードレール** | Guardrails（並列実行・早期失敗）| Hooks（PreToolUse/PostToolUseでバリデーション）| ツールセット制限・ポリシー管理 |
| **ファイル操作** | Sandbox Agents（隔離ワークスペース）| Edit/Write + Checkpointing（ロールバック可）| MCPサーバー経由で実装次第 |
| **可観測性** | OpenAI評価・Fine-tuning連携 | OpenTelemetry（トレース・メトリクス・イベント）| 詳細なし |
| **コスト管理** | OpenAI API使用量 | Cost Tracking API（トークン/コスト推定）| Copilotサブスクリプション定額 |
| **エンタープライズ** | Sandbox + Guardrails | Hooks + Checkpointing + Secure Deployment Guide | 組織・企業ポリシー管理（Copilot Business/Enterprise） |
| **料金モデル** | OpenAI API従量課金 | Anthropic API従量課金（またはBedrock/Vertex/Azure）| Copilotサブスクリプション（月額定額） |
| **GitHub統合** | 公式なビルトイン統合なし | 公式なビルトイン統合なし | ✅ ネイティブ統合（PR・Issues・Actions・Code Review）|
| **学習コスト** | 低（Pythonライク、少数プリミティブ）| 中（豊富な機能、Hooks/Permissions等の理解が必要）| 低（MCPサーバー設定のみ、コード不要）|

---

## 5. 所感

### OpenAI Agents SDK
学習コストが最も低く、「少数のプリミティブで複雑なことを実現する」という設計哲学が一貫している。`Runner.run_sync` で同期的にも動かせる手軽さは初期検証に有利。Realtime Agents（音声）は3 SDKの中で唯一の公式サポートであり、音声インターフェースが必要な場合の筆頭候補。一方でOpenAIエコシステムへの依存度が高い点は注意が必要。

### Claude Agent SDK
3つの中で最もコーディングエージェントに特化しており、ビルトインツールの豊富さが際立つ。Hooks + Checkpointing + OpenTelemetryの組み合わせは、エンタープライズ環境での可観測性・ロールバック要件に強い。Python・TypeScript両対応はチームの技術スタックを問わない柔軟性をもたらす。ただし、エージェントのライフサイクルや権限設定の概念が多く、全機能を使いこなすまでの学習コストは相応にかかる。

### GitHub Copilot SDK（MCP）
「SDK」という言葉の印象とは異なり、実態はMCPプロトコルによる拡張基盤であり、プログラミングSDKというより設定・統合フレームワークに近い。個別エージェントの構築よりも、GitHubを中心とした開発フローへのAI統合という観点では最も即効性が高い。組織管理・セキュリティポリシーの点でもエンタープライズに適している。ただし、カスタムエージェントロジックを組み込むためには外部MCPサーバーの実装が必要であり、自由度はOpenAI/Claude SDKに劣る。

---

## 6. 次に検証すべきこと

1. **マルチエージェント性能比較**
   - OpenAI: Handoffs パターン vs Claude: Subagents の並列実行性能をベンチマーク
   - タスク分解精度・ターン数・実行時間を定量評価

2. **コーディングエージェントの実用性検証**
   - 同一のバグ修正タスクをOpenAI/Claude両SDKで実行し、品質・速度・コストを比較
   - Claude Agent SDKのCheckpointing・Hooks の実際の運用効果を確認

3. **GitHub MCP Server の活用深度**
   - Copilot Cloud Agent + GitHub MCPサーバーを用いたPR自動レビューパイプラインの構築
   - 独自MCPサーバー実装によるカスタムツール追加の工数評価

4. **エンタープライズ運用検証**
   - Claude Agent SDK の OpenTelemetry を用いたコスト/トレース可視化ダッシュボード構築
   - GitHub Copilot の組織ポリシー管理とMCPサーバーのガバナンス

5. **モデル相互運用性の検証**
   - OpenAI Agents SDK の非OpenAIプロバイダー対応（Anthropicモデル等）の実用性
   - Claude Agent SDK の Bedrock / Vertex AI / Azure 経由でのコスト比較

6. **音声エージェントの実装検討**
   - OpenAI Realtime Agents（gpt-realtime-2）を用いた音声インターフェースのプロトタイプ
   - Claude / Copilot との音声対応の差異確認と今後の対応予測

---

*このレポートは2026-05-10時点の公式ドキュメントをもとに作成。各SDKは活発に更新されているため、最新情報は各公式ドキュメントを参照のこと。*
