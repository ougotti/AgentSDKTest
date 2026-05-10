"""
Claude Agent SDK テスト実装
テスト仕様書 v0.1 に基づく Claude Agent SDK の検証

処理フロー:
  1. Web から各 SDK の公式情報を取得
  2. input/raw/*.md に保存
  3. 保存したファイルを分析
  4. output/report.md に比較レポートを出力
  5. output/sources.json に参照URL一覧を出力
  6. エラーがあれば output/errors.md に記録
"""

import sys
import io
import anyio
from pathlib import Path
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage, SystemMessage

# Windows コンソールを UTF-8 に強制
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

# プロジェクトルート（このファイルの2階層上）
ROOT = Path(__file__).parent.parent.parent.resolve()
RAW_DIR = ROOT / "input" / "raw" / "claude-agent"
OUT_DIR = ROOT / "output" / "claude-agent"

PROMPT = f"""\
OpenAI Agents SDK、Claude Agent SDK、GitHub Copilot SDK の最新公式情報をWebから取得し、
各SDKごとに {RAW_DIR} に保存してください。
保存した情報を分析し、{OUT_DIR}/report.md に比較レポートを作成してください。

## 詳細手順

### Step 1: Web から公式情報を取得して {RAW_DIR} に保存

以下の3ファイルをそれぞれ作成してください。
- {RAW_DIR}/openai-agents-sdk.md
- {RAW_DIR}/claude-agent-sdk.md
- {RAW_DIR}/github-copilot-sdk.md

各ファイルの形式:
```
# <SDK名>

## 取得日時

YYYY-MM-DD HH:mm:ss

## 参照URL

- URL1
- URL2
...

## 要点

- ...

## 実装上の特徴

- ...

## 比較観点メモ

- ...
```

### Step 2: rawファイルを読み直して分析

3つの rawファイルを読み込み、SDK 間の違いを整理してください。

### Step 3: {OUT_DIR}/report.md を作成

以下の章立てで比較レポートを作成してください:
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

### Step 4: {OUT_DIR}/sources.json を作成

以下の形式で参照URLを保存してください:
```json
[
  {{
    "sdk": "OpenAI Agents SDK",
    "url": "...",
    "title": "...",
    "fetched_at": "YYYY-MM-DD HH:mm:ss"
  }},
  ...
]
```

### Step 5: エラーがあれば {OUT_DIR}/errors.md に記録

エラーが発生した場合は以下の形式で記録してください:
```
# エラー記録

## <エラー発生箇所>

- 発生日時: YYYY-MM-DD HH:mm:ss
- エラー内容: ...
- 対応案: ...
```

以上の手順をすべて実行してください。
"""


async def main():
    print("=" * 60)
    print("Claude Agent SDK テスト開始")
    print(f"作業ディレクトリ: {ROOT}")
    print("=" * 60)

    session_id = None
    message_count = 0

    try:
        async for message in query(
            prompt=PROMPT,
            options=ClaudeAgentOptions(
                cwd=str(ROOT),
                allowed_tools=[
                    "WebSearch",
                    "WebFetch",
                    "Write",
                    "Read",
                    "Glob",
                    "Grep",
                    "Bash",
                ],
                permission_mode="acceptEdits",
                max_turns=50,
            ),
        ):
            message_count += 1

            if isinstance(message, SystemMessage) and message.subtype == "init":
                session_id = message.data.get("session_id", "unknown")
                print(f"[セッション開始] session_id: {session_id}")

            elif isinstance(message, ResultMessage):
                print("\n" + "=" * 60)
                print("【完了】")
                print("=" * 60)
                print(message.result)

            else:
                # 進捗表示（AssistantMessage等）
                msg_type = getattr(message, "type", type(message).__name__)
                if msg_type not in ("system",):
                    print(f"[{msg_type}] メッセージ受信 (累計: {message_count})")

    except Exception as e:
        print(f"\n[エラー] {e}")
        # errors.md にも記録
        errors_path = OUT_DIR / "errors.md"
        errors_path.parent.mkdir(parents=True, exist_ok=True)
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        errors_path.write_text(
            f"# エラー記録\n\n## main.py 実行エラー\n\n"
            f"- 発生日時: {timestamp}\n"
            f"- エラー内容: {e}\n"
            f"- 対応案: ログを確認し、APIキーや権限設定を見直してください\n",
            encoding="utf-8",
        )
        raise

    print(f"\n総メッセージ数: {message_count}")
    print("テスト完了")


if __name__ == "__main__":
    anyio.run(main)
