# Agent SDK比較レポート

> 作成日: 2026-05-09
> 調査対象: OpenAI Agents SDK / Claude Agent SDK / GitHub Copilot SDK

---

## 1. 概要

2026年現在、エージェント型AIアプリケーションの開発を支援するSDKが複数のプラットフォームから提供されている。本レポートでは、代表的な3つのSDKを公式ドキュメント・Web情報をもとに比較・整理する。

| SDK | 提供元 | ステータス |
|---|---|---|
| **OpenAI Agents SDK** | OpenAI | GA (安定版) |
| **Claude Agent SDK** | Anthropic | GA (安定版) |
| **GitHub Copilot SDK** | GitHub (Microsoft) | パブリックプレビュー |

各SDKはいずれも「エージェントループの自動管理」「ツール実行」「マルチエージェント対応」を核心機能として備えているが、設計思想・対象ユースケース・エコシステム統合の方向性が異なる。

---

## 2. ユースケース

### OpenAI Agents SDK が適するケース
- OpenAI モデル（GPT-4o 系）を主力として使いたい
- エンタープライズ向けサンドボックス実行環境が必要（E2B, Modal, Vercel 等）
- ガードレールによる入出力の安全チェックを重視する
- 音声（リアルタイム）エージェントを構築したい
- Python ネイティブの型安全な開発（Pydantic 連携）を好む

### Claude Agent SDK が適するケース
- コーディング支援・バグ修正・リファクタリング・コードレビューなどのソフトウェア開発タスク
- Claude Code CLI と同等の機能をプログラムから制御したい
- Amazon Bedrock / Google Vertex AI / Microsoft Azure Foundry を通じてClaudeを利用する
- MCP サーバーを通じて外部システム（DB、ブラウザ等）と連携したい
- Managed Agents（ホスト型）へのスムーズな移行パスが欲しい

### GitHub Copilot SDK が適するケース
- GitHub リポジトリ・Issue・PR との強い統合が必要
- Copilot をすでに組織導入しており、同一サブスクリプション枠で拡張したい
- Microsoft Agent Framework を利用した既存のエンタープライズ基盤に統合したい
- Go・Java・.NETなど多言語の開発チームで統一したい

---

## 3. SDK別の実装感

### 3.1 OpenAI Agents SDK

```python
from agents import Agent, Runner

agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant.",
    tools=[web_search_tool]
)

result = await Runner.run(agent, "最新のAIニュースを調べて")
```

- **抽象化レベル**: 低〜中程度。Python の言語機能（型ヒント、Pydantic）をそのまま活用
- **エージェント定義**: `Agent` クラスに `instructions`、`tools`、`handoffs`、`output_type` を設定
- **マルチエージェント**: マネージャーパターン（中央集権型）とハンドオフパターン（分散型）を選択可能
- **ガードレール**: 入出力の検証をエージェント実行と並列に実行。セキュリティ・品質管理に有効
- **サンドボックス**: 複数のサンドボックスプロバイダーに対応（BYOS または組み込みサポート）
- **トレーシング**: 組み込みのワークフロー可視化・デバッグ機能
- **音声対応**: `gpt-realtime-2` を使った音声エージェント構築が可能（他 SDK にはない差別化機能）
- **インストール**: `pip install openai-agents` / TypeScript 版も提供

### 3.2 Claude Agent SDK

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    async for message in query(
        prompt="auth.py のバグを見つけて修正してください",
        options=ClaudeAgentOptions(allowed_tools=["Read", "Edit", "Bash"]),
    ):
        print(message)

asyncio.run(main())
```

- **抽象化レベル**: 高め。`query()` 関数1つで非同期ジェネレーターとして動作
- **組み込みツール**: Read, Write, Edit, Bash, Glob, Grep, WebSearch, WebFetch, Monitor, AskUserQuestion と豊富なコード向けツール群
- **フック**: `PreToolUse`/`PostToolUse`/`Stop` 等のライフサイクルフックで動作の検証・ログ・変換が可能
- **サブエージェント**: `AgentDefinition` で専門エージェントを定義し、委譲・追跡が容易
- **MCP 連携**: Playwright 等の MCP サーバーを簡単に接続できる
- **セッション継続**: `resume` オプションで前回セッションの文脈を引き継ぎ
- **パーミッション**: `allowed_tools`・`permissionMode` で細粒度な権限制御
- **マルチクラウド**: Bedrock・Vertex AI・Azure Foundry を環境変数1つで切り替え
- **インストール**: `pip install claude-agent-sdk` / `npm install @anthropic-ai/claude-agent-sdk`
- **旧名称**: Claude Code SDK から改名（移行ガイドあり）

### 3.3 GitHub Copilot SDK

```typescript
import { CopilotAgent } from "@github/copilot-sdk";

const agent = new CopilotAgent({
    systemPrompt: { append: "プロジェクト固有の追加指示" }
});

for await (const chunk of agent.stream("このコードをリファクタリングして")) {
    process.stdout.write(chunk);
}
```

- **抽象化レベル**: 中程度。Copilot CLI のエンジンをラップして提供
- **アーキテクチャ**: JSON-RPC 経由で Copilot CLI サーバーと通信。CLI は主要言語では自動バンドル
- **対応言語**: Node.js/TypeScript、Python、Go、.NET、Java（5言語対応が最も広い）
- **システムプロンプト**: `replace`/`append`/`prepend`/動的`transform` でセクション単位のカスタマイズ
- **ストリーミング**: リアルタイムストリーミング応答
- **Blob 添付**: 画像・バイナリデータのインライン添付
- **OpenTelemetry**: 分散トレーシングが標準装備
- **BYOK**: 独自の API キーで他 LLM を利用可能
- **MS 統合**: Microsoft Agent Framework でマルチベンダー構成が可能
- **認証**: GitHub 認証、OAuth アプリ、BYOK に対応
- **インストール**: `npm install @github/copilot-sdk` 等（言語ごと）
- **ステータス**: 2026年4月2日よりパブリックプレビュー

---

## 4. 比較表

| 観点 | OpenAI Agents SDK | Claude Agent SDK | GitHub Copilot SDK |
|---|---|---|---|
| **提供元** | OpenAI | Anthropic | GitHub (Microsoft) |
| **ステータス** | GA | GA | パブリックプレビュー |
| **主な対応言語** | Python / TypeScript | Python / TypeScript | Python / TS / Go / .NET / Java |
| **主力モデル** | GPT-4o 系 / gpt-realtime-2 | Claude (Opus/Sonnet/Haiku) | Copilot モデル / BYOK |
| **マルチLLM** | △（追加設定要） | ○（Bedrock/Vertex/Azure対応） | ○（BYOK） |
| **組み込みツール** | ○（Web検索等） | ◎（コード特化: Read/Edit/Bash等10種以上） | ○ |
| **マルチエージェント** | ○（マネージャー/ハンドオフ） | ○（サブエージェント） | △（MS Agent Framework経由） |
| **ガードレール** | ◎（組み込み並列検証） | △（フックで実装） | △（許可フレームワーク） |
| **サンドボックス** | ◎（多数のプロバイダー対応） | △（自前インフラ前提） | △ |
| **MCP 対応** | × | ○ | ○ |
| **音声エージェント** | ◎（gpt-realtime-2） | × | × |
| **トレーシング** | ○（組み込み） | ○（フック＋サブエージェントID） | ◎（OpenTelemetry標準） |
| **セッション管理** | ○ | ◎（resume / fork） | ○ |
| **認証** | OpenAI APIキー | Anthropic API / Bedrock / Vertex / Azure | GitHub認証 / OAuth / BYOK |
| **コスト体系** | API 従量課金 | API 従量課金 | Copilot サブスクリプション + プレミアム枠 |
| **コード向け機能** | △ | ◎（Claude Code ベース） | ◎（Copilot ベース） |
| **エンタープライズ対応** | ◎ | ○ | ◎（MS統合） |
| **ドキュメント成熟度** | 高 | 高 | 中（プレビュー段階） |

---

## 5. 所感

### OpenAI Agents SDK
OpenAI 独自のエコシステムに最適化されており、ガードレールやサンドボックス機能のエンタープライズ対応が充実している。特に **音声エージェント（gpt-realtime-2）** は他 SDK が持たない差別化機能。Pydantic との親和性が高く、Python エンジニアにとって学習コストが低い。一方、OpenAI モデル以外の利用には追加の工夫が必要。

### Claude Agent SDK
Claude Code の機能をそのままライブラリとして利用できる設計が秀逸。`Read`/`Edit`/`Bash` などの **コーディングタスク向けツール群** が豊富で、ソフトウェア開発の自動化に最も適している。`query()` 関数1つで始められるシンプルな API と、MCP 連携による拡張性のバランスが良い。マルチクラウド対応（Bedrock/Vertex/Azure）も実用的。ただし音声・サンドボックスは対象外。

### GitHub Copilot SDK
5言語対応という広い言語カバレッジと、Microsoft スタック（Azure、MS Agent Framework）との統合が強み。Copilot ユーザー組織への展開がスムーズな反面、パブリックプレビュー段階であること・サブスクリプションコストが前提条件であることには注意が必要。OpenTelemetry が標準装備されているのはエンタープライズ運用において評価できる点。

### 総評
- **プロトタイピング・汎用エージェント**: OpenAI Agents SDK
- **コード・開発タスク特化**: Claude Agent SDK
- **GitHub エコシステム・MS 統合**: GitHub Copilot SDK

3つの SDK はそれぞれ異なるエコシステムと強みを持ち、競合というよりも補完的な関係にある。ユースケースと既存インフラに応じた選択が重要。

---

## 6. 次に検証すべきこと

1. **実際のコード動作確認**
   - 各 SDK で同一タスク（例: バグ修正、Web リサーチ、コードレビュー）を実装し、実行速度・精度・コストを比較

2. **コスト計測**
   - OpenAI / Anthropic の API 従量課金と、GitHub Copilot サブスクリプション + プレミアムリクエスト枠のコスト比較

3. **マルチエージェント構成の比較**
   - OpenAI のハンドオフ vs Claude のサブエージェント vs Copilot の MS Agent Framework 統合の使いやすさを実装レベルで評価

4. **セキュリティ・ガードレール**
   - OpenAI Agents SDK のガードレールと、Claude Agent SDK のフック（PreToolUse）による入力検証の効果を比較

5. **MCP 連携**
   - Claude Agent SDK の MCP サーバー連携（Playwright 等）の実用性を検証

6. **GitHub Copilot SDK の GA 後の変化を追跡**
   - パブリックプレビューから正式リリースへの移行タイミングと仕様変更を監視

7. **モデル切り替えの柔軟性**
   - Claude Agent SDK の Bedrock/Vertex/Azure 切り替えと、GitHub Copilot SDK の BYOK 機能の実際の運用コストを比較
