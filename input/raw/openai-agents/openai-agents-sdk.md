# OpenAI Agents SDK

## 取得日時

2026-05-09 23:19:52

## 参照URL

- https://openai.com/index/the-next-evolution-of-the-agents-sdk/?utm_source=openai
- https://openai.github.io/openai-agents-js/guides/agents/?utm_source=openai

## 要点

- 最新バージョン seaborn？（pip install "openai-agents>=0.14.0" 指定あり）
- モデルネイティブハーネス（ファイル・ツール操作、メモリ設定、スキルやMCPなどの統合）
- ネイティブサンドボックス実行環境（Blaxel, Cloudflare, Daytona, Modal 等サポート）
- ハーネスと実行基盤の分離によるセキュリティ、耐久性、スケーラビリティ向上（スナップショット／リハイドレーション対応）
- Python での提供（TypeScript は今後予定）

## 実装上の特徴

- Agent、Runner、ツール、ガードレール、構成要素としてのハンドオフ、メモリ制御、ツール呼び出し管理、構造化出力（Zod、JSON）など豊富な機構あり

## 比較観点メモ

- サンドボックス対応、長期実行サポート、マルチツール・ガードレール、Python優先かつTypeScript拡張予定、標準的なフレームワークとして成熟中。