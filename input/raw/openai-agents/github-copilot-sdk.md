# GitHub Copilot SDK

## 取得日時

2026-05-09 23:19:52

## 参照URL

- https://docs.github.com/en/copilot/how-tos/copilot-sdk/sdk-getting-started?utm_source=openai
- https://github.com/github/copilot-sdk?utm_source=openai

## 要点

- Public Preview 提供中（現時点で開発目的向け）
- Node.js/TypeScript, Python, Go, .NET, Java を含むマルチ言語対応
- SDK は Copilot CLI をバックエンドに使用し、JSON‑RPC 経由で操作
- 認証方法：Copilot CLI OAuth、環境変数トークン、BYOK（自前 API キー）対応
- 標準でファイル操作、Git 操作、Webリクエストなど豊富なツールが利用可能（allow-all 相当）

## 実装上の特徴

- マルチ言語 SDK、バックエンド CLI 実行管理、自動ツール許可構成（柔軟なツール制御も可能）

## 比較観点メモ

- 幅広い言語対応、Copilotエコシステムとの親和性、プレビュー段階、BYOK柔軟性、標準CLI依存。