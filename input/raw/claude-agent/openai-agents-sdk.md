# OpenAI Agents SDK

## 取得日時

2026-05-09 00:00:00

## 参照URL

- https://openai.github.io/openai-agents-python/
- https://openai.github.io/openai-agents-python/agents/
- https://openai.com/index/the-next-evolution-of-the-agents-sdk/
- https://techcrunch.com/2026/04/15/openai-updates-its-agents-sdk-to-help-enterprises-build-safer-more-capable-agents/
- https://github.com/openai/openai-agents-python

## 要点

- 3つの基本プリミティブ：**Agent**（LLM＋指示＋ツール）、**Handoff**（エージェント間委譲）、**Guardrail**（入出力検証）
- `pip install openai-agents` でシンプルにインストール可能
- Python ファーストだが TypeScript 版も提供（openai-agents-js）
- OpenAI のモデル（GPT-4o、gpt-realtime-2 等）を主に利用
- 2026年4月にエンタープライズ向けアップデートを実施（サンドボックスエージェント追加）

## 実装上の特徴

- **組み込みエージェントループ**: ツール呼び出し → LLMへ結果返送 → タスク完了まで自動管理
- **エージェント定義**: `name`、`instructions`、`model`、`tools`、`handoffs`、`output_type` などのプロパティで構成
- **マルチエージェント設計パターン**:
  - マネージャーパターン: 中央エージェントが専門エージェントをツールとして呼び出す
  - ハンドオフパターン: エージェント間で会話制御が分散委譲される
- **ガードレール**: 入力・出力の検証をエージェント実行と並列で実行。関連性チェック等に対応
- **サンドボックスエージェント**: 分離されたワークスペース内で専門エージェントを実行（Blaxel、Cloudflare、Daytona、E2B、Modal、Runloop、Vercel 対応）
- **組み込みトレーシング**: ワークフローの可視化・デバッグ・評価・ファインチューニング
- **リアルタイム音声エージェント**: `gpt-realtime-2` 使用、自動割り込み検出・コンテキスト管理
- **動的指示**: 関数（同期・非同期）で実行時に指示を生成可能
- **ライフサイクルフック**: `RunHooks`・`AgentHooks` で開始/終了/ツール実行/ハンドオフ時の動作を監視
- **ツール使用動作の制御**: `run_llm_again`、`stop_on_first_tool`、`StopAtTools`、カスタム関数から選択可能
- **コンテキスト管理**: ジェネリック対応のコンテキスト型で依存関係注入
- **構造化出力**: `output_type` に Pydantic モデルを指定して型安全な出力

## 比較観点メモ

- OpenAI エコシステム（GPT系モデル、プラットフォームのプロンプトテンプレート）との統合が強み
- サンドボックス実行環境の選択肢が多く、エンタープライズ向けの安全性確保が容易
- 抽象化レイヤーが薄く、Python の言語機能（型ヒント、Pydantic 等）をそのまま活用できる
- ガードレール機能はセキュリティ・品質管理の観点から重要な差別化要素
- TypeScript 対応あり（ただし一部機能は Python 先行）
- 他社 LLM との組み合わせについては追加設定が必要
- 音声エージェント（realtime）対応は他 SDK との明確な差異
