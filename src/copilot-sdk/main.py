"""
GitHub Copilot SDK (1.0.0b3) テスト実装
テスト仕様書 v0.1 に基づく GitHub Copilot SDK の検証（新CLIベース）

使用CLI: GitHub Copilot CLI v1.0.44（winget install GitHub.Copilot）
使用SDK: github-copilot-sdk 1.0.0b3

処理フロー:
  1. Copilot エージェントが Web から各 SDK の公式情報を取得
  2. define_tool で input/raw/*.md に保存
  3. 保存した情報を分析
  4. define_tool で output/report.md にレポートを出力
  5. define_tool で output/sources.json に参照URL一覧を出力
  6. エラーがあれば output/errors.md に記録

前提:
  - GitHub Copilot CLI v1.0.44 インストール済み（winget install GitHub.Copilot）
  - github-copilot-sdk 1.0.0b3 インストール済み
  - Copilot 認証済み（copilot auth status）
"""

import sys
import io
import json
import asyncio
from datetime import datetime
from pathlib import Path
from pydantic import BaseModel, Field

# Windows コンソールを UTF-8 に強制
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from copilot import CopilotClient, define_tool
from copilot.session import PermissionHandler
from copilot.generated.session_events import SessionEvent, SessionEventType

# プロジェクトルート
ROOT = Path(__file__).parent.parent.parent.resolve()
RAW_DIR = ROOT / "input" / "raw" / "copilot-sdk"
OUT_DIR = ROOT / "output" / "copilot-sdk"


# ─── カスタムツール定義 ──────────────────────────────────────────────────────

class SaveRawFileParams(BaseModel):
    filename: str = Field(description="保存するファイル名（例: openai-agents-sdk.md）")
    content: str = Field(description="保存する Markdown の内容")

@define_tool(description="Web から取得した SDK 情報を input/raw/ 配下の Markdown ファイルに保存する", skip_permission=True)
def save_raw_file(params: SaveRawFileParams) -> str:
    target = RAW_DIR / params.filename
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(params.content, encoding="utf-8")
    return f"保存完了: {target}"


class ReadRawFileParams(BaseModel):
    filename: str = Field(description="読み込むファイル名（例: openai-agents-sdk.md）")

@define_tool(description="input/raw/copilot-sdk/ 配下の Markdown ファイルを読み込む", skip_permission=True)
def read_raw_file(params: ReadRawFileParams) -> str:
    target = RAW_DIR / params.filename
    if not target.exists():
        return f"[エラー] ファイルが見つかりません: {target}"
    return target.read_text(encoding="utf-8")


class SaveReportParams(BaseModel):
    content: str = Field(description="レポートの Markdown 全文")

@define_tool(description="比較レポートを output/copilot-sdk/report.md に保存する", skip_permission=True)
def save_report(params: SaveReportParams) -> str:
    target = OUT_DIR / "report.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(params.content, encoding="utf-8")
    return f"レポート保存完了: {target}"


class SaveSourcesParams(BaseModel):
    sources_json: str = Field(description='JSON 配列文字列。各要素は {sdk, url, title, fetched_at}')

@define_tool(description="参照 URL 一覧を output/copilot-sdk/sources.json に保存する", skip_permission=True)
def save_sources(params: SaveSourcesParams) -> str:
    target = OUT_DIR / "sources.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(params.sources_json)
        target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    except json.JSONDecodeError as e:
        return f"[エラー] JSON パース失敗: {e}"
    return f"sources.json 保存完了: {target}"


class SaveErrorsParams(BaseModel):
    content: str = Field(description="エラー内容の Markdown 全文")

@define_tool(description="エラー記録を output/copilot-sdk/errors.md に保存する", skip_permission=True)
def save_errors(params: SaveErrorsParams) -> str:
    target = OUT_DIR / "errors.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(params.content, encoding="utf-8")
    return f"errors.md 保存完了: {target}"


# ─── プロンプト ──────────────────────────────────────────────────────────────

PROMPT = f"""\
OpenAI Agents SDK、Claude Agent SDK、GitHub Copilot SDK の最新公式情報をWebから取得し、比較レポートを作成してください。

現在の日時: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
作業ディレクトリ: {ROOT}

## Step 1: 公式情報を取得して rawファイルに保存

Web検索で各SDKの公式情報を取得し、save_raw_file ツールで以下の3ファイルを保存してください。
- openai-agents-sdk.md
- claude-agent-sdk.md
- github-copilot-sdk.md

各ファイルの形式:
```
# <SDK名>

## 取得日時

YYYY-MM-DD HH:mm:ss

## 参照URL

- URL

## 要点

- ...

## 実装上の特徴

- ...

## 比較観点メモ

- ...
```

## Step 2: rawファイルを読み直して分析

read_raw_file ツールで3ファイルを読み込み、SDK 間の違いを整理してください。

## Step 3: output/copilot-sdk/report.md を save_report で保存

以下の章立てでレポートを作成してください:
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

## Step 4: output/copilot-sdk/sources.json を save_sources で保存

[{{"sdk": "...", "url": "...", "title": "...", "fetched_at": "..."}}] の形式で保存してください。

## Step 5: output/copilot-sdk/errors.md を save_errors で保存

エラーがなければその旨を記録してください。

すべての手順を完了したら「完了しました」と報告してください。
"""


# ─── メイン ──────────────────────────────────────────────────────────────────

async def main():
    print("=" * 60)
    print("GitHub Copilot SDK (1.0.0b3) テスト開始")
    print(f"作業ディレクトリ: {ROOT}")
    print("=" * 60)

    tool_count = 0
    done_event = asyncio.Event()
    last_message = {"text": ""}

    def on_event(event: SessionEvent):
        nonlocal tool_count

        etype = event.type

        if etype == SessionEventType.TOOL_EXECUTION_START:
            tool_count += 1
            tool_name = getattr(event.data, "tool_name", "unknown")
            print(f"  [ツール実行 #{tool_count}] {tool_name}")

        elif etype == SessionEventType.ASSISTANT_MESSAGE:
            text = getattr(event.data, "text", "") or ""
            if text:
                last_message["text"] = text
                print(f"  [応答] {text[:100]}{'...' if len(text) > 100 else ''}")

        elif etype == SessionEventType.SESSION_IDLE:
            done_event.set()

        elif etype == SessionEventType.SESSION_ERROR:
            error_msg = getattr(event.data, "message", str(event.data))
            print(f"  [セッションエラー] {error_msg}")
            done_event.set()

    tools = [save_raw_file, read_raw_file, save_report, save_sources, save_errors]

    try:
        async with CopilotClient() as client:
            auth = await client.get_auth_status()
            print(f"[認証] {auth.login} ({auth.authType}) - 認証済み: {auth.isAuthenticated}")

            session = await client.create_session(
                on_permission_request=PermissionHandler.approve_all,
                working_directory=str(ROOT),
                tools=tools,
                available_tools=[
                    "web_fetch", "web_search", "report_intent",
                    "save_raw_file", "read_raw_file", "save_report", "save_sources", "save_errors",
                ],
                on_event=on_event,
            )

            print("[セッション] 作成完了")
            print("[送信] プロンプトを送信中...")
            await session.send(PROMPT)

            try:
                await asyncio.wait_for(done_event.wait(), timeout=600)
            except asyncio.TimeoutError:
                print("[タイムアウト] 10分経過")

            print("\n" + "=" * 60)
            print("【完了】")
            print("=" * 60)
            if last_message["text"]:
                print(last_message["text"])
            print(f"\n[ツール実行回数] {tool_count}")

            await session.disconnect()

    except Exception as e:
        print(f"\n[エラー] {type(e).__name__}: {e}")
        target = OUT_DIR / "errors.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        target.write_text(
            f"# エラー記録\n\n## main.py 実行エラー\n\n"
            f"- 発生日時: {timestamp}\n"
            f"- エラー内容: {type(e).__name__}: {e}\n"
            f"- 対応案: `copilot auth status` で認証確認、Copilot サブスクリプション確認\n",
            encoding="utf-8",
        )
        import traceback
        traceback.print_exc()

    print("テスト完了")


if __name__ == "__main__":
    asyncio.run(main())
