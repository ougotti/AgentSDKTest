"""
OpenAI Agents SDK テスト実装
テスト仕様書 v0.1 に基づく OpenAI Agents SDK の検証

処理フロー:
  1. WebSearchTool で各 SDK の公式情報を取得
  2. function_tool で input/raw/*.md に保存
  3. function_tool で保存済みファイルを読み込み
  4. function_tool で output/report.md にレポートを出力
  5. function_tool で output/sources.json に参照URL一覧を出力
  6. エラーがあれば output/errors.md に記録

実行前に必要:
  export OPENAI_API_KEY=sk-...
"""

import sys
import io
import os
import json
import asyncio
from datetime import datetime
from pathlib import Path

# Windows コンソールを UTF-8 に強制
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

# --- API キー確認 ---
if not os.environ.get("OPENAI_API_KEY"):
    print("[エラー] OPENAI_API_KEY が設定されていません。")
    print("  実行前に以下を設定してください:")
    print("  export OPENAI_API_KEY=sk-...")
    sys.exit(1)

from agents import Agent, Runner, WebSearchTool, function_tool, RunHooks, RunContextWrapper, ModelSettings

# プロジェクトルート（このファイルの2階層上）
ROOT = Path(__file__).parent.parent.parent.resolve()
RAW_DIR = ROOT / "input" / "raw" / "openai-agents"
OUT_DIR = ROOT / "output" / "openai-agents"


# ─── Function Tools ──────────────────────────────────────────────────────────

@function_tool
def save_raw_file(filename: str, content: str) -> str:
    """
    Web から取得した SDK 情報を input/raw/ 配下の Markdown ファイルに保存する。

    Args:
        filename: 保存するファイル名（例: openai-agents-sdk.md）。パスではなくファイル名のみ。
        content: 保存する Markdown の内容。
    """
    target = RAW_DIR / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"保存完了: {target}"


@function_tool
def read_raw_file(filename: str) -> str:
    """
    input/raw/openai-agents/ 配下の Markdown ファイルを読み込む。

    Args:
        filename: 読み込むファイル名（例: openai-agents-sdk.md）。パスではなくファイル名のみ。
    """
    target = RAW_DIR / filename
    if not target.exists():
        return f"[エラー] ファイルが見つかりません: {target}"
    return target.read_text(encoding="utf-8")


@function_tool
def list_raw_files() -> str:
    """input/raw/openai-agents/ ディレクトリに存在する Markdown ファイルの一覧を返す。"""
    if not RAW_DIR.exists():
        return "[]"
    files = [f.name for f in RAW_DIR.glob("*.md")]
    return json.dumps(files, ensure_ascii=False)


@function_tool
def save_report(content: str) -> str:
    """
    分析した比較レポートを output/openai-agents/report.md に保存する。

    Args:
        content: レポートの Markdown 全文。
    """
    target = OUT_DIR / "report.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"レポート保存完了: {target}"


@function_tool
def save_sources(sources_json: str) -> str:
    """
    参照 URL 一覧を output/openai-agents/sources.json に保存する。

    Args:
        sources_json: JSON 配列文字列。各要素は {sdk, url, title, fetched_at} を持つオブジェクト。
    """
    target = OUT_DIR / "sources.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(sources_json)
        target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    except json.JSONDecodeError as e:
        return f"[エラー] JSON パース失敗: {e}"
    return f"sources.json 保存完了: {target}"


@function_tool
def save_errors(content: str) -> str:
    """
    エラー記録を output/openai-agents/errors.md に保存する。

    Args:
        content: エラー内容の Markdown 全文。
    """
    target = OUT_DIR / "errors.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"errors.md 保存完了: {target}"


@function_tool
def get_current_datetime() -> str:
    """現在の日時を YYYY-MM-DD HH:mm:ss 形式で返す。"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ─── Agent 定義 ──────────────────────────────────────────────────────────────

INSTRUCTIONS = """\
あなたは Agent SDK 比較調査の専門エージェントです。
以下の手順を順番に実行してください。

## Step 1: Web から公式情報を取得して rawファイルに保存

WebSearchTool を使って以下の3つの SDK の最新公式情報を取得し、
それぞれ save_raw_file ツールで保存してください。

保存ファイル名:
- openai-agents-sdk.md
- claude-agent-sdk.md
- github-copilot-sdk.md

各ファイルの形式:
```
# <SDK名>

## 取得日時

YYYY-MM-DD HH:mm:ss

## 参照URL

- URL1
- URL2

## 要点

- ...

## 実装上の特徴

- ...

## 比較観点メモ

- ...
```

## Step 2: rawファイルを読み直して分析

read_raw_file ツールで3つのファイルを読み込み、各SDKの特徴を比較・整理してください。

## Step 3: output/openai-agents/report.md を作成

save_report ツールを使って、以下の章立てで比較レポートを保存してください:

```
# Agent SDK比較レポート

## 1. 概要

## 2. ユースケース

## 3. SDK別の実装感

### 3.1 OpenAI Agents SDK

### 3.2 Claude Agent SDK

### 3.3 GitHub Copilot SDK

## 4. 比較表

## 5. 所感

## 6. 次に検証すべきこと
```

## Step 4: output/openai-agents/sources.json を作成

save_sources ツールを使って、参照URLを以下の JSON 配列で保存してください:
[{"sdk": "...", "url": "...", "title": "...", "fetched_at": "..."}]

## Step 5: errors.md の初期化

save_errors ツールを使って errors.md を作成してください（エラーがなければその旨を記録）。

すべての手順を順番に実行し、最後に完了報告をしてください。
"""

agent = Agent(
    name="SDKResearchAgent",
    instructions=INSTRUCTIONS,
    tools=[
        WebSearchTool(),
        save_raw_file,
        read_raw_file,
        list_raw_files,
        save_report,
        save_sources,
        save_errors,
        get_current_datetime,
    ],
    model="gpt-4o",
    model_settings=ModelSettings(tool_choice="required"),
)


# ─── Hooks（進捗表示）──────────────────────────────────────────────────────

class ProgressHooks(RunHooks):
    def __init__(self):
        self.turn_count = 0

    async def on_tool_start(self, context: RunContextWrapper, agent: Agent, tool) -> None:
        self.turn_count += 1
        tool_name = getattr(tool, "name", str(tool))
        print(f"  [ツール実行 #{self.turn_count}] {tool_name}")

    async def on_agent_end(self, context: RunContextWrapper, agent: Agent, output) -> None:
        print(f"\n[エージェント終了] 総ターン数: {self.turn_count}")


# ─── メイン ──────────────────────────────────────────────────────────────────

async def main():
    print("=" * 60)
    print("OpenAI Agents SDK テスト開始")
    print(f"モデル: gpt-4o")
    print(f"作業ディレクトリ: {ROOT}")
    print("=" * 60)

    hooks = ProgressHooks()

    try:
        result = await Runner.run(
            agent,
            input="OpenAI Agents SDK、Claude Agent SDK、GitHub Copilot SDK の最新公式情報をWebから取得し、比較レポートを作成してください。",
            max_turns=30,
            hooks=hooks,
        )

        print("\n" + "=" * 60)
        print("【完了】最終出力:")
        print("=" * 60)
        print(result.final_output)

        # usage 情報
        usage = result.raw_responses[-1].usage if result.raw_responses else None
        if usage:
            print(f"\n[使用トークン] 入力: {usage.input_tokens} / 出力: {usage.output_tokens}")

    except Exception as e:
        print(f"\n[エラー] {e}")
        # errors.md に記録
        target = OUT_DIR / "errors.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        target.write_text(
            f"# エラー記録\n\n## main.py 実行エラー\n\n"
            f"- 発生日時: {timestamp}\n"
            f"- エラー内容: {e}\n"
            f"- 対応案: OpenAI API キーの確認、モデル名の確認、ネットワーク接続の確認\n",
            encoding="utf-8",
        )
        raise

    print("\nテスト完了")


if __name__ == "__main__":
    asyncio.run(main())
