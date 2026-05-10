# OpenAI Agents SDK

## 取得日時

2026-05-10 14:16:00

## 参照URL

- https://openai.github.io/openai-agents-python/
- https://openai.github.io/openai-agents-python/quickstart/

## 要点

- LLMにinstructionsとtoolsを付与した「Agent」を軽量に構築できる Python SDK（production-ready）
- 旧Swarmフレームワークの後継として位置づけられている
- インストール: `pip install openai-agents`
- 必要環境変数: `OPENAI_API_KEY`
- Responses API をデフォルトで使用し、その上位ランタイムを提供
- GitHub: https://github.com/openai/openai-agents-python

## 実装上の特徴

- **Agent Loop**: ツール呼び出し→結果送信→継続を自動管理するループ
- **Python-first**: Pythonのネイティブ構文でエージェントを定義・チェーン
- **Handoffs**: エージェントが他のエージェントに会話を委任する機構
- **Agents as Tools**: オーケストレーターが専門エージェントをツールとして呼び出す
- **Sandbox Agents**: 隔離ワークスペース（マニフェスト定義ファイル+再開可能セッション）
- **Guardrails**: 入力/出力の検証を並列実行し、早期失敗
- **Function Tools**: `@function_tool` デコレータで任意のPython関数をツール化（Pydantic自動スキーマ生成）
- **MCP server tool calling**: MCPサーバーツールをFunction Toolsと同じように呼び出し
- **Sessions**: エージェントループ内の作業コンテキストを永続化
- **Human in the loop**: エージェント実行間に人間を介在させる仕組み
- **Tracing**: ワークフローの可視化・デバッグ・モニタリング（OpenAI評価・ファインチューニング連携）
- **Realtime Agents**: `gpt-realtime-2` を使用した低遅延音声エージェント（割り込み検知・コンテキスト管理・ガードレール）

### コードサンプル

```python
from agents import Agent, Runner

agent = Agent(name="Assistant", instructions="You are a helpful assistant")
result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)
```

### マルチエージェント（Handoffs）

```python
from agents import Agent, Runner
import asyncio

history_tutor_agent = Agent(
    name="History Tutor",
    handoff_description="Specialist agent for historical questions",
    instructions="You answer history questions clearly and concisely.",
)
math_tutor_agent = Agent(
    name="Math Tutor",
    handoff_description="Specialist agent for math questions",
    instructions="You explain math step by step and include worked examples.",
)
triage_agent = Agent(
    name="Triage Agent",
    instructions="Route each homework question to the right specialist.",
    handoffs=[history_tutor_agent, math_tutor_agent],
)

async def main():
    result = await Runner.run(triage_agent, "Who was the first president of the United States?")
    print(result.final_output)
    print(f"Answered by: {result.last_agent.name}")

asyncio.run(main())
```

## 比較観点メモ

- 言語: Python（Python-first）
- モデル: OpenAIモデル中心（Responses API）、非OpenAIプロバイダーも対応
- マルチエージェント: Handoffs / Agents-as-Tools の2パターン
- ストリーミング: 対応
- トレーシング: OpenAI Dashboard の Trace Viewer に統合
- 音声対応: Realtime Agents (gpt-realtime-2)
- MCP対応: ビルトイン
- セッション管理: Sessions（永続メモリ）
- セキュリティ/Sandbox: Sandbox Agents（隔離ワークスペース）
- ガードレール: ビルトイン（並列実行）
- 料金: OpenAI API利用料
