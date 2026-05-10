# Agent SDK 比較検証 — 評価記録

検証日: 2026-05-09（Claude / OpenAI）/ 2026-05-10（Copilot SDK 新CLI再検証・完了）
検証者: Claude Code (claude-sonnet-4-6)
対象: Claude Agent SDK / OpenAI Agents SDK / GitHub Copilot SDK

> **Copilot SDK に関する注記**
> 2026-05-09 の初回検証は旧 `gh copilot` CLI（2025年10月廃止）と `github-copilot-sdk` 0.3.0 で実施した。
> 2026-05-10 に後継の **GitHub Copilot CLI v1.0.44** + **`github-copilot-sdk` 1.0.0b3** で再検証し、全TC完了。

---

## 1. テストケース実施結果

### 1.1 Claude Agent SDK / OpenAI Agents SDK（2026-05-09 確定）

| TC | テスト名 | Claude | OpenAI | 備考 |
|----|----------|:------:|:------:|------|
| TC-01 | 初期セットアップ | ✅ | ✅ | pip install で完了 |
| TC-02 | Web取得確認 | ✅ | ⚠️ | OpenAI は WebSearchTool が内部知識を使用（実取得の確証なし） |
| TC-03 | rawファイル保存 | ✅ | ✅ | `input/raw/<sdk>/` に出力 |
| TC-04 | 分析処理確認 | ✅ | ✅ | rawを読み直してレポート生成 |
| TC-05 | レポート出力 | ✅ | ✅ | `output/<sdk>/` に出力 |
| TC-06 | sources.json出力 | ✅ | ✅ | 生成済み |
| TC-07 | エラー記録確認 | ⚠️ | ⚠️ | 意図的注入未実施。自然発生エラーなし |
| TC-08 | 再実行確認 | — | — | 省略（SDK間の差異が出ないため） |
| TC-09 | 権限制御確認 | ✅ | ✅ | 各SDK の権限制御機構を動作確認 |
| TC-10 | 主観評価 | ✅ | ✅ | 下記評価表参照 |

### 1.2 GitHub Copilot SDK（新旧CLI対比）

| TC | テスト名 | 旧CLI(0.3.0) | 新CLI(1.0.0b3) | 備考 |
|----|----------|:------------:|:--------------:|------|
| TC-01 | 初期セットアップ | ✅ | ✅ | 新: winget + pip --pre。API破壊的変更2件 |
| TC-02 | Web取得確認 | ✅ | ✅ | 両: web_fetch 12回実HTTP。errors.mdに404/JS依存エラー記録 |
| TC-03 | rawファイル保存 | ✅ | ✅ | 両: 3ファイル正常生成 |
| TC-04 | 分析処理確認 | ✅ | ✅ | 両: rawを読み直して分析 |
| TC-05 | レポート出力 | ✅ | ✅ | 両: 指定章立て通り生成 |
| TC-06 | sources.json出力 | ✅ | ✅ | 新: 7URL（SDK別2〜4件） |
| TC-07 | エラー記録確認 | ✅ | ✅ | 両: 実取得エラー（404・JS依存）を自律記録 |
| TC-08 | 再実行確認 | — | — | 省略 |
| TC-09 | 権限制御確認 | ✅ | ✅ | 新: available_tools + skip_permission 継続 |
| TC-10 | 主観評価 | ✅ | ✅ | 下記評価表参照 |

---

## 2. 評価表（実測値）

| 評価項目 | OpenAI Agents SDK | Claude Agent SDK | Copilot SDK（旧CLI 0.3.0） | Copilot SDK（新CLI 1.0.0b3） |
|----------|:-----------------:|:----------------:|:-------------------------:|:---------------------------:|
| 初期セットアップ | **4** | **4** | **3** | **2** |
| Web取得の書きやすさ | **2** | **5** | **4** | **4** |
| ファイル保存の書きやすさ | **3** | **5** | **3** | **3** |
| 分析指示の自然さ | **3** | **5** | **4** | **4** |
| レポート出力の安定性 | **3** | **4** | **4** | **4** |
| エラー時の追跡性 | **4** | **3** | **4** | **4** |
| 権限制御 | **4** | **4** | **3** | **3** |
| サブエージェント化 | **4** | **4** | **3** | **3** |
| 再実行しやすさ | — | — | — | — |
| **総合的な触り心地** | **3** | **4** | **3** | **3** |

**評価基準**: 5=非常に自然・実用候補 / 4=少し癖はあるが使いやすい / 3=使えるが工夫が必要 / 2=詰まりやすい / 1=今回の用途には合わない

---

## 3. 実行ログ概要（最終実行）

### Claude Agent SDK

| 項目 | 値 |
|------|----|
| 出力先 | `input/raw/claude-agent/` / `output/claude-agent/` |
| 総メッセージ数 | 66 |
| `max_turns` 設定 | 50 |
| 発生した例外 | なし（修正後） |
| ファイル生成 | rawファイル×3、output×3 計6ファイル |

### OpenAI Agents SDK

| 項目 | 値 |
|------|----|
| 出力先 | `input/raw/openai-agents/` / `output/openai-agents/` |
| 使用モデル | gpt-4o |
| ツール実行回数 | 10回（get_current_datetime×1、save_raw_file×3、read_raw_file×3、save_report×1、save_sources×1、save_errors×1） |
| `max_turns` 設定 | 30 |
| 発生した例外 | `RateLimitError` (TPM 30,000 超過) → 再実行で完了 |
| 使用トークン | 入力: 7,255 / 出力: 112（最終実行） |
| ファイル生成 | rawファイル×3、output×3 計6ファイル |

### GitHub Copilot SDK（旧CLIベース: 0.3.0 / 2026-05-09）

| 項目 | 値 |
|------|----|
| 使用CLI | 旧 `gh copilot`（2025年10月廃止） |
| 使用SDK | `github-copilot-sdk` 0.3.0 |
| 出力先 | `input/raw/copilot-sdk/` / `output/copilot-sdk/` |
| 使用モデル | Copilot デフォルト |
| ツール実行回数 | 25回（report_intent×4、web_fetch×12、save_raw_file×3、read_raw_file×3、save_report×1、save_sources×1、save_errors×1） |
| 発生した例外 | なし（修正後） |
| ファイル生成 | rawファイル×3、output×3 計6ファイル |

### GitHub Copilot SDK（新CLIベース: 1.0.0b3 / 2026-05-10）

| 項目 | 値 |
|------|----|
| 使用CLI | GitHub Copilot CLI v1.0.44（`winget install GitHub.Copilot`） |
| 使用SDK | `github-copilot-sdk` 1.0.0b3 |
| 出力先 | `input/raw/copilot-sdk/` / `output/copilot-sdk/` |
| 使用モデル | Copilot デフォルト |
| ツール実行回数 | 25回（report_intent×4、web_fetch×12、save_raw_file×3、read_raw_file×3、save_report×1、save_sources×1、save_errors×1） |
| 発生した例外 | なし |
| ファイル生成 | rawファイル×3、output×3 計6ファイル |
| エラー記録 | 404×4件・JSレンダリング依存×1件を errors.md に自律記録。代替URLで全情報取得済み |
| 主な API 変更点（0.3.0→1.0.0b3） | `async with CopilotClient()` コンテキストマネージャ / `session.disconnect()` / `on_event` を `create_session` で直接渡す |

---

## 4. 詰まった点・解消策（全記録）

| # | SDK | 詰まった点 | 原因 | 解消策 |
|---|-----|-----------|------|--------|
| 1 | Claude | `SystemMessage.session_id` AttributeError | ドキュメントと実装の差異（`data` dict 経由） | `message.data.get("session_id")` に変更 |
| 2 | Claude | Windows cp932 で絵文字が UnicodeEncodeError | OS のコンソール文字コードが UTF-8 でない | `sys.stdout = io.TextIOWrapper(..., encoding="utf-8")` |
| 3 | Claude | f-string PROMPT 内の JSON サンプル `{}` が ValueError | Python f-string の `{` / `}` がフォーマット指定子として解釈された | JSON サンプル内の中括弧を `{{` / `}}` にエスケープ |
| 4 | OpenAI | function tool が呼ばれずテキストで回答（総ターン数: 0） | `tool_choice` 未設定のため gpt-4o が自分でタスクをこなしたと判断してテキスト回答 | `ModelSettings(tool_choice="required")` を Agent に追加 |
| 5 | OpenAI | WebSearchTool が実際の Web 取得を行わなかった可能性 | HostedTool はモデル内部で処理されるため、rawファイルの日時が過去日（訓練データ起点）になった | `get_current_datetime` ツールと明示的な日時埋め込みで部分改善。完全解決には独自 fetch ツールの実装が必要 |
| 6 | OpenAI | `RateLimitError` (TPM 30,000 超過) | 連続実行でレート制限に到達 | 20〜30秒待機して再実行 |
| 7 | Copilot | `ModuleNotFoundError: github_copilot_sdk` | PyPI パッケージ名（`github-copilot-sdk`）とモジュール名（`copilot`）が異なる | `import copilot` が正しい |
| 8 | Copilot | `auth.auth_type` AttributeError | Python SDK の属性名が camelCase（`authType`） | `auth.authType` に修正 |
| 9 | Copilot | `session.send()` / `session.destroy()` が無音で失敗 | async メソッドの await 抜け。RuntimeWarning のみで例外にならない | `await session.send(...)` / `await session.destroy()` に修正 |
| 10 | Copilot | `on_permission_request` で web_fetch が Permission denied（1回目） | 戻り値を `{"granted": True}` と誤実装 | SDK 組み込みの `PermissionHandler.approve_all` を使用。戻り値は `PermissionRequestResult(kind="approve-once")` |
| 11 | Copilot | カスタムツールが呼ばれず powershell でファイル書き込み（2回目） | `available_tools` はホワイトリスト。カスタムツール名を含めないと除外される | `available_tools` にカスタムツール名（`save_raw_file` 等）を明示追加 |
| 12 | Copilot | 旧 `gh copilot` CLIが廃止されていた | 旧CLIは2025年10月に廃止。`github-copilot-sdk` 0.3.0 は廃止CLIに依存 | 新 GitHub Copilot CLI v1.0.44（`winget install GitHub.Copilot`）+ SDK 1.0.0b3 に移行 |
| 13 | Copilot | `session.destroy()` が deprecated | SDK 1.0.0b3 で `disconnect()` に移行。`destroy()` は警告のみで動作はするが非推奨 | `session.disconnect()` を使用 |

---

## 5. SDK 別詳細所見

### 5.1 Claude Agent SDK

| 評価項目 | スコア | コメント |
|---------|:------:|---------|
| 初期セットアップ | 4 | pip install のみ。Claude Code CLI があれば API キー設定不要 |
| Web取得の書きやすさ | 5 | `allowed_tools` に列挙するだけ。WebSearch/WebFetch の選択は Claude が自動判断 |
| ファイル保存の書きやすさ | 5 | `Write`/`Read`/`Edit` が組み込み済み。ディレクトリ自動作成も対応 |
| 分析指示の自然さ | 5 | rawファイル読み直し → 分析 → レポート生成を自然言語だけで指示 |
| レポート出力の安定性 | 4 | 章立て通りに生成。66メッセージで完了。`max_turns` 超過の可能性は要確認 |
| エラー時の追跡性 | 3 | ツール名・内容がデフォルトでは不透明。`PreToolUse`/`PostToolUse` フック要実装 |
| 権限制御 | 4 | `allowed_tools` + `permission_mode` で制御可。`Bash` の開放範囲は要注意 |
| サブエージェント化 | 4 | `AgentDefinition` で宣言的に定義可（今回は未使用） |

**実装量:** 約100行（ファイル操作・Web取得ツールは組み込みのため実装不要）

---

### 5.2 OpenAI Agents SDK

| 評価項目 | スコア | コメント |
|---------|:------:|---------|
| 初期セットアップ | 4 | pip install のみ。OPENAI_API_KEY が別途必要 |
| Web取得の書きやすさ | 2 | `WebSearchTool()` の宣言は簡単だが実効性が不透明。`tool_choice="required"` なしでは function tool が呼ばれない |
| ファイル保存の書きやすさ | 3 | `@function_tool` は直感的だが、ファイル操作ツールを5本すべて自前実装する必要がある |
| 分析指示の自然さ | 3 | 手順通りに実行できるが、内容の充実度は Web 取得の実効性に依存 |
| レポート出力の安定性 | 3 | 章立ては守られた。Rate Limit で中断→再実行が必要だった |
| エラー時の追跡性 | 4 | `RunHooks.on_tool_start` でツール名・ターン数が明示的に把握できる |
| 権限制御 | 4 | `tools=[...]` による制限、`needs_approval=True`、Guardrail の並行実行設計が強力 |
| サブエージェント化 | 4 | Handoff パターン（エージェントをツールとして公開）が設計として明確（今回は未使用） |

**実装量:** 約300行（ファイル操作5ツール＋Web取得ツールをすべて自前実装）

**重要な発見:**
- `tool_choice` 未設定では gpt-4o がテキストで「完了報告」を返し、function tool を呼ばない
- `ModelSettings(tool_choice="required")` が必須
- TPM 30,000 の Rate Limit に当たりやすい（連続実行時は待機が必要）

---

### 5.3 GitHub Copilot SDK（旧CLI 0.3.0）

| 評価項目 | スコア | コメント |
|---------|:------:|---------|
| 初期セットアップ | 3 | pip install のみ。`gh auth login` 済みなら API キー不要。ただし詰まり箇所が多い |
| Web取得の書きやすさ | 4 | 組み込みの `web_fetch` が12回実行（実際に HTTP アクセス）。errors.md に 404/JS必須エラーも正確に記録 |
| ファイル保存の書きやすさ | 3 | `define_tool` + Pydantic で型安全。ただしファイル操作ツールは自前実装が必要 |
| 分析指示の自然さ | 4 | Step 1→2→3 の流れを正しくトレース。rawファイルの充実度は Claude 版に近い |
| レポート出力の安定性 | 4 | 仕様通りの章立てで生成。`web_fetch` が実際に動いたため情報量が OpenAI より多い |
| エラー時の追跡性 | 4 | `session.on` でイベント駆動の追跡が可能。`SessionEventType` が豊富 |
| 権限制御 | 3 | `available_tools` (ホワイトリスト) + `skip_permission` で制御可。挙動の直感性はやや低い |
| サブエージェント化 | 3 | `custom_agents` / `default_agent` パラメータあり（今回は未使用） |

**実装量:** 約210行（ファイル操作5ツールを自前実装。Web取得は組み込み）

**重要な発見:**
- `available_tools` はホワイトリスト。カスタムツール名を明示しないと powershell で代替書き込みされる
- `on_permission_request` の戻り値は `PermissionRequestResult(kind="approve-once")` が正解
- web_fetch×12 が実際に動作し、404・JS必須ページのエラーを errors.md に記録

---

### 5.4 GitHub Copilot SDK（新CLI v1.0.44 + 1.0.0b3）

| 評価項目 | スコア | コメント |
|---------|:------:|---------|
| 初期セットアップ | 2 | `winget install GitHub.Copilot` + `pip install --pre` が必要。0.3.0 からの API 破壊的変更2件（詰まり #12/#13） |
| Web取得の書きやすさ | 4 | web_fetch×12 実HTTP変わらず。errors.md に404×4件・JS依存×1件を自律記録。代替URLで全情報取得 |
| ファイル保存の書きやすさ | 3 | `define_tool` + Pydantic の構造は継続。ファイル操作ツール5本の自前実装は変わらず |
| 分析指示の自然さ | 4 | report_intent×4 + read_raw_file×3 の流れを正しくトレース。旧CLIと同等 |
| レポート出力の安定性 | 4 | 25ツール実行・例外なし。章立て通りの高品質レポートを生成 |
| エラー時の追跡性 | 4 | `on_event` を `create_session` で直接渡せるようになり、実装がシンプルに。errors.md の記録精度は旧CLIと同等 |
| 権限制御 | 3 | `available_tools` ホワイトリストの仕組みは継続。`powershell` が available_tools から除外可能になった |
| サブエージェント化 | 3 | 未使用のため変わらず |

**実装量:** 約270行（API変更対応込み。コンテキストマネージャ化で finally ブロックが不要になり一部簡略化）

**重要な発見:**
- `async with CopilotClient() as client:` でライフサイクル管理が自動化。start()/stop() 不要
- `session.destroy()` は deprecated → `session.disconnect()` が正式
- `on_event=on_event` を `create_session` の引数で渡せる（`session.on()` も継続利用可）
- `gh auth login` 済みトークンを新CLIが `authType: gh-cli` として自動引き継ぎ。別途認証不要
- 新CLIは `--acp` モード（Agent Client Protocol）でJSON-RPC通信。旧 `gh copilot` とは別物

---

## 6. SDK 間コード量・実効性比較

| 項目 | Claude Agent SDK | OpenAI Agents SDK | Copilot SDK（旧CLI） | Copilot SDK（新CLI） |
|------|:----------------:|:-----------------:|:-------------------:|:-------------------:|
| main.py 実装行数 | 約100行 | 約300行 | 約285行 | 約270行 |
| ファイル操作ツール | 組み込み不要 ✅ | 5本自前実装 | 5本自前実装 | 5本自前実装 |
| Web 取得の実効性 | 実取得確認 ✅ | 内部知識使用の疑い ⚠️ | 実取得確認（12回） ✅ | 実取得確認（12回） ✅ |
| ツール実行可視性 | Hook 要実装 | RunHooks で明示的 ✅ | session.on で詳細取得 ✅ | on_event で詳細取得 ✅ |
| 認証の手軽さ | CLI のみ ✅ | API キー必要 | gh auth login のみ ✅ | gh auth login 自動引き継ぎ ✅ |
| 実行の安定性 | 安定 | Rate Limit に注意 | await 忘れに注意 | 安定（コンテキストマネージャ化） |
| 詰まり箇所数（累計） | 3件 | 3件 | 5件 | 7件（旧CLI分含む） |

---

## 7. 仮説との照合（仕様書 §9）

### OpenAI Agents SDK

> 「明示的にtoolを定義するため、業務アプリとして構成しやすい」

**→ 一致。** `@function_tool`・型スキーマ・`RunHooks`・Guardrail の組み合わせは本番設計に向く。

> 「最初のコード量は多めになる可能性がある」

**→ 一致。** ファイル操作・エラー記録をすべて function_tool で実装する必要があり Claude Agent SDK の約2倍の実装量。

**→ 追加発見:** `tool_choice="required"` が事実上必須。これなしでは gpt-4o が function tool を使わない。

---

### Claude Agent SDK

> 「自然言語で指示して進める体験が強く、PoCでは最も速い可能性がある」

**→ 一致。** 100行・自然言語プロンプトのみで Web 取得→分析→レポート生成を完結。3SDK 中最も実装コストが低い。

> 「細かい責任境界を固定するにはpermissionやtool制限の設計が必要」

**→ 一致。** デフォルトは強力すぎる（`Bash` が全コマンド実行可）。`allowed_tools` と `permission_mode` の設計が重要。

---

### GitHub Copilot SDK

> 「Copilot CLI runtimeとcustom agentsの感触を見るには適している」

**→ 一致（新CLI でも継続確認）。** web_fetch が12回実際に動作。errors.md に 404・JS 必須エラーを自律記録した点は3SDK 中最も実践的なエラー追跡だった。新CLI v1.0.44 でも同一パターン（25ツール実行）で再現し、挙動の安定性を確認。

> 「preview段階のため、仕様変更やドキュメント差分には注意する」

**→ 一致かつ顕在化。** 旧 `gh copilot` CLI が2025年10月に廃止され、SDK 0.3.0 → 1.0.0b3 への移行で API 破壊的変更2件（`destroy()`→`disconnect()`、コンテキストマネージャ化）が発生した。仕様変更リスクは仮説通り現実のものとなった。

**→ 追加発見（新CLI）:** 新CLIで取得したドキュメントが示す「GitHub Copilot のエージェント拡張」の主流は MCP（Model Context Protocol）ベースに移行している。`github-copilot-sdk` Python SDK は今後も継続するものの、公式ドキュメントの重心は MCP サーバー設定による拡張に移っており、SDK の位置付けが変化している可能性がある。

---

## 8. 次回の検証事項

| 優先 | 項目 | 対象SDK | 状態 |
|:----:|------|---------|:----:|
| 高 | `tool_choice="required"` なしで WebSearchTool が確実に機能する条件の確認 | OpenAI | 未実施 |
| 高 | `PreToolUse`/`PostToolUse` フック実装でツール実行ログを可視化 | Claude | 未実施 |
| 中 | `tool.execution_complete` イベント活用で取得 URL を可視化 | Copilot | 未実施 |
| 低 | Handoff パターンで researcher / analyst を分離 | OpenAI | 未実施 |
| 低 | `AgentDefinition` によるサブエージェント構成の実装 | Claude | 未実施 |
| 低 | コスト比較（同一タスクでの API コスト・実行時間の定量比較） | 全SDK | 未実施 |
| — | TC-07 意図的エラー注入 | 全SDK | **省略**（Copilot の実取得エラーで代替済み） |
| — | TC-08 再実行確認 | 全SDK | **省略**（SDK間の差異が出ないため） |
