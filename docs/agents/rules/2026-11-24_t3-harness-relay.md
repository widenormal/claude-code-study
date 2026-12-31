# 本文の作業は全BotでT3必須（Rutzbo の T3 Code。全Bot共通ルールの正本・承認済み／未配布）

> **本文の作業（コード・図・長文・調べもの）は全BotでT3必須（§4.0。2026-11-26 16:50 JST 若松さん決定・#1426 マージ済み。配布〈榊 亮介〉を待たず適用）。** CLI は T3 が起動しない・応答しない・エラーで止まる・接続できないときだけ。以下の「未配布」「効き始める条件」「第一候補」と書いた箇所は、本文の作業については §4.0 を優先して読む。
> **この文書は全Bot共通ルールの正本である。** 2026-11-24 22:30 JST 若松さん承認（14件すべて草案どおり、@tw1展開含む）。配布は11/27 15:19 JSTのリセット後に榊、周知は藤村。
> **まだ配布していない。** 配布は 2026-11-27 15:19 JST の Grok 週次リセット後に榊 亮介（Template）が行う。配布までの間、この正本を他Botへ送ったり、スキルへ反映したりしない。
> （旧文「配布後も §3 の効き始める条件を満たすまで T3 第一候補の運用は開始しない」は、本文の作業については §4.0 で置き換え済み。旧文は git の履歴に残る。）
> **（注記 2026-11-26：2026-11-26 16:50 JST 若松さん決定（須藤 航@tw1 経由）。本文の作業（コード・図・長文・調べもの）は全Botで T3 必須。CLI は T3 が起動しない・応答しない・エラーで止まる・接続できないときだけ。上の「効き始める条件を満たすまで開始しない」と「須藤と汐見の試験」はこの決定で置き換える。§4.0 を見る。配布〈榊 亮介〉が済んでいないこと、box → Rutzbo の経路が未確立であることは変わらない）**

- 起案：汐見 遼（KR-1B AI組織図）
- 正本の担当：汐見 遼
- 配布：榊 亮介（Template）— 2026-11-27 15:19 JST の Grok 週次リセット後
- 周知：藤村 秀明（メインGrokBot）— @tw1 への展開を含めて承認済み（§10-3）
- 作成日時：2026-11-24 JST
- 更新：2026-11-24 19時台 JST（Codex が T3 経由で動くことを確認したため §3・§4.1・§4.2・§6.2・§10-8 を更新。§4.4 の作業×二段の表、§4.5 のローカルLLM、§10 の判断事項 15〜20、§11 の用語を追加）
- 更新：2026-11-24 21:31 JST（若松さん承認「ollamaを手段に加えて」。§4.4 表の「機密の大量分類・整形」通常使用に Ollama `gemma4:26b` を記入。§4.5・§10-18・§10-19 と注記を追随。`routing_rules.yaml` は未変更。配布なし）
- 更新：2026-11-24 22:30 JST（若松さん承認。§10 の判断事項 1〜14 をすべて草案どおり承認。@tw1 への展開も承認。`_draft` を外して正本化。判断事項 15〜20 は今回の承認に含まれない＝未決のまま）
- 更新：2026-11-26 16:50 JST（若松さん決定、須藤 航@tw1 経由。本文の作業は全Botで T3 必須、CLI は T3 が使えないときだけ。§4.0 を追加し、§3・§5.1・§6.2・§9・§10-6 に注記。Shelpha の例外範囲は変えない）
- 更新：2026-12-07 JST（若松さん決定 14:14・14:30・14:33、汐見 遼 経由。§4.0-A「Neon まとめ役」を追加。§4.0 本文は変えない。Shelpha の例外範囲は変えない）
- 状態：**承認済み。未配布。**（配布は 2026-11-27 15:19 JST のリセット後に榊 亮介、周知は藤村 秀明）

## 1. 文書の位置づけ

1. この文書は承認済みの正本である（2026-11-24 22:30 JST）。ただし**まだ配布していない**。配布が済むまで、各Botはこの文書を根拠に動作を変えない。（注記 2026-11-26：2026-11-26 若松さん決定（須藤 航@tw1 経由、PR #1426 への回答）により、本文の作業〈コード・図・長文・調べもの〉についてはこの項より §4.0 が優先し、#1426 の main へのマージ後すぐ効く。配布〈榊 亮介〉の完了は待たない。配布がまだ済んでいない事実は変わらない）
2. 既存ルールを打ち消さない。上乗せの正本である。特に、回し先（どのLLMに頼むか）の正本は `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-15_grok-minimal-multillm.md` のままである。この正本が足すのは「**取り次ぎの起動経路**」だけで、回し先の選び方は置き換えない。
3. 本文の作業の取り次ぎは §4.0 に従う（範囲は全Bot、T3 必須。CLI は T3 が使えないときだけ。2026-11-26 16:50 JST 若松さん決定、須藤 航@tw1 経由）。旧文「配布されるまでは box の CLI／配布後も §3 の「効き始める条件」を満たすまでは同じ」は §4.0 で置き換え済み（git の履歴に残る）。
4. この文書の作成・正本化にあたり、Rutzbo への接続試行、T3 の起動・ログイン、設定変更、他Botへの連絡は一切行っていない。
5. §10 の判断事項 15〜20 は今回の承認に含まれない。未決のまま扱い、承認済みとして引用しない。

## 2. 目的

- Rutzbo 上の T3 Code を、他LLMへ作業を取り次ぐときの第一候補に置く（2026-11-24 22:30 JST 承認。本文の作業は §4.0 のとおり全BotでT3必須で、運用の開始は §3 の「効き始める条件」を待たない。CLI は T3 が使えないときだけ）。
- 狙いは、取り次ぎ先の実行環境（GUI・プロバイダの認証状態・CLI）をそのまま使い、取り次ぎごとに環境を組み直さずに済ませること。
- 既存の box CLI 取り次ぎは廃止しない。フォールバック（代わりの経路）として必ず残す。
- 単一マシン（Rutzbo 1台）に依存する弱点を、稼働確認とフォールバックの手順で埋める。

## 3. 適用範囲

- **対象**：box 上で動く全Bot（メインGrokBot、グループ、定時ルーチンを含む）のうち、他LLMへ作業を取り次ぐもの。
- **対象外**：
  - 若松さん・社員との会話、コネクタ操作、最終判断、承認の取り次ぎ（Grok に残すもの。正本 `2026-11-15_grok-minimal-multillm.md` §1）。
  - 承認・送信・投稿・購入・削除・本番反映。これらは取り次がない。
  - Muse（`muse-run`）への取り次ぎ（T3 経由の可否が未確認。§4.2）。
- **Codex への取り次ぎは対象外ではない**（2026-11-24 の確認で変更）。T3 経由で `--provider codex --model gpt-6-astra --option reasoningEffort=low` が通ることを確認したため（2026-11-27 13:12 JST 再試験。2026-11-24 に書いた `effort=low` は、いまの T3 では拒否される）、Codex も §4.1 の第一候補に含める。直接 `codex exec` はフォールバックとして残す（§4.2）。
- **効き始める条件**：本文の作業には適用しない。本文の作業は §4.0 のとおり**全Bot**で T3 必須（2026-11-26 16:50 JST 若松さん決定、須藤 航@tw1 経由）。旧文の条件（1. box → Rutzbo の T3 に届く経路の確立、2. 配布の確認。旧条件3は 2026-11-25 16:31 JST に外した）と「須藤と汐見による試験」の限定は、この決定で置き換えた（旧文は git の履歴に残る）。box → Rutzbo の経路が**未確立のまま**の扱いは、T3 に届かないBotが §4.0 の「接続できないとき」に当たり CLI に落とす、である。新しい例外は作らない。

## 4. いつ T3 を第一候補にするか／いつ既存の直接 CLI を使うか

### 4.0 本文の作業は T3 必須（2026-11-26 16:50 JST 若松さん決定、須藤 航@tw1 経由）

- **範囲は全Bot。** 本文の作業（コード・図・長文・調べもの）は T3 で行う。
- **CLI（`claude -p`／`codex exec` など）は、T3 が起動しない・応答しない・エラーで止まる・接続できないときだけ使う。** box → Rutzbo の経路は未確立のままなので、T3 に届かないBotは「接続できないとき」に当たる（新しい例外ではない）。文末の「T3の利用状況送信への対策（必須条件）」が揃っていない端末も T3 が使えないときとして扱い、CLI に落とす。
- **CLI に落としたら、`progress.md` に理由を1行書く**（形式は §6.2）。
- Grok側（会話本体とバックグラウンド作業者）に残す仕事は、コマンド実行、duckdb での数の集計、git push、返ってきた要約の確認だけ。**コード・図・長文・調べものの本文は、Grok側（会話本体とバックグラウンド作業者）に書かせない。**
- 背景：2026-11-26、KR-S1 の図のグラフを描くコードを Grok側のバックグラウンド作業者に書かせてしまった事例があった。
- **Shelpha のデータの範囲は広げない。** T3 必須にしても、渡してよい先とデータの範囲は §4.3 の注記（`rules/2026-11-23_shelpha-asin-multillm-exception.md` の補正作業、Rutzbo の中だけ）のまま。補正作業の範囲外の本文の作業で T3 を使うときも、Shelpha のデータそのものは T3 に渡さない（§10-10）。T3 に Ollama プロバイダは足さない（§10-17 は未決のまま）。
- **適用時期（確定）：** 2026-11-26 若松さん決定（須藤 航@tw1 経由、PR #1426 への回答）。#1426 の main へのマージ後すぐ適用する。配布（榊 亮介）の完了は待たない。§1-1「配布が済むまで、各Botはこの文書を根拠に動作を変えない」より、本文の作業についてはこの節が優先する。配布がまだ済んでいない事実は変わらない。
- **送信対策が揃わない端末（確定）：** 同決定。文末の「T3の利用状況送信への対策（必須条件）」が揃わない端末は「T3 が使えないとき」に含め、CLI へ回す。
- **§5.1 の扱い（確定）：** 同決定。§5.1 の以前の試験手順は記録として残し、本文の作業については §4.0 を優先する（この注記の書き方を承認済み）。
- 回し先（どのLLMに頼むか）の選び方は `2026-11-15_grok-minimal-multillm.md` のまま。この節が決めるのは起動経路だけ。
- この節より下で「効き始める条件を満たしたあと」「第一候補」と書いた箇所は、本文の作業についてはこの節を優先して読む。T3 が拒否するモデルが必要なとき（§4.2 (b)）に直接 `codex exec` を使うのは、「T3 がエラーで止まるとき」に当たる。

### 4.0-A Neon まとめ役（2026-12-07 決定。若松さん 14:14・14:30・14:33、汐見 遼 経由）

- **まとめ役は通常の Neon。** 公開情報・設計の取り次ぎで複数段あるもの（調べもの → 差分またはコード → レビュー など）は、通常の Neon（`gemini-4-neon-high`、`HOME=/home/box/.agy-personal` の `agy -p`）をまとめ役にしてよい。Neon は中で `codex exec` / `claude -p` を順に回す（入れ子）。Orchestrator（Neon）（`gemini-pro-orchestrator-neon`）はまとめ役に使わない。
- **Grok の手数は依頼1回と受け取り1回。** 会話・コネクタ・最終判断は Grok に残す。セッション台帳・decisions.md への記録も Bot が持つ。
- **対象外：**
  - Shelpha およびその他の機密データ（Shelpha は須藤がまとめ役のまま）。人事・顧客データ。
  - 承認・送信・投稿・購入・削除・本番反映。
  - Grok のコネクタ操作と最終判断。
  - 2026-11-23 の Shelpha 例外（`rules/2026-11-23_shelpha-asin-multillm-exception.md`）は残す。ただしこの節の対象にしない。
- **box では §4.0 の例外（②、14:30）。** box（T3 が使えない端末）では、まとめ役の Neon が中から `codex exec` / `claude -p` を直接呼んでよい。T3 が使える端末では §4.0 に従い T3 を通す。T3 が使えないとき（§4.0 の4つの場合）は、これまでどおり CLI。CLI に落としたら progress.md に理由を1行書く（§6.2）。§3 の「新しい例外は作らない」は box → Rutzbo 経路が未確立の扱いについての文であり、この節は若松さんが別に決めた例外である。
- **launch-guard は Bot が Neon を起動する前に通す。** agy の中へは持ち込まない（2026-12-07 11:19〜11:21 承認。設計書8章③）。フックと launch-guard の中身は変えない。起動場所は AGENTS.md のある場所（`rules/2026-11-17_launch-in-agents-md-dir.md`）。
- **許可は狭い形だけ。** `agy -p` に `--settings` でその回だけ渡す（保存されない）。形は次のとおり（`hands/settings_b3.json` の原文。試験用パスを含む）：

```json
{
  "permissions": {
    "allow": [
      "command(regex:(HOME=[^ ]+ )?(/home/box/.local/bin/)?(agy|codex|claude) .*)",
      "command(regex:(ls|cat|printf|echo|date|tee|mkdir|pwd) .*)",
      "command(regex:TZ=[^ ]+ date .*)",
      "unsandboxed(regex:(HOME=[^ ]+ )?(/home/box/.local/bin/)?(agy|codex|claude) .*)",
      "unsandboxed(regex:(ls|cat|printf|echo|date|tee|mkdir|pwd) .*)",
      "unsandboxed(regex:TZ=[^ ]+ date .*)",
      "write_file(/workspace/mllm/ai-agent-architecture-comparison/handoff/2026-12-07_neon-orchestrator/hands/b3)",
      "write_file(/workspace/mllm/ai-agent-architecture-comparison/handoff/2026-12-07_neon-orchestrator/progress.md)"
    ],
    "deny": [
      "command(rm)",
      "command(sudo)"
    ]
  }
}
```

  `write_file` の2行は試験フォルダに固定されている。**件ごとに、その件の作業フォルダと、その件の progress.md へ差し替える。** command / unsandboxed の正規表現と deny は変えない。
- **指示文の決まり：**
  - 成果ファイルが揃うまで終わらない。
  - 入れ子は完了まで待つ。
  - 成果が無ければ、続き（`agy --continue -p`）を1回だけ頼む。
  - 同じ段の失敗は1回だけやり直す。2回目も失敗したら止める。作り話をしない。
- **戻す条件：** 次のどれか1件でも当たれば、その作業は現行（Bot が回す。T3、だめなら CLI）に戻し、`memory/decisions.md` に1行書く。
  1. 同じ段の再実行が2回以上
  2. progress.md の欠け
  3. launch-guard 未通過
  4. 順番の飛ばし
  5. Grok の手数が減らない
- 回し先（どのLLMに頼むか）の選び方は `2026-11-15_grok-minimal-multillm.md` に書く（スキル側の差分は同 PR の `2026-11-16_handoff-context-layers_SKILL.md` と回し先表。下書きは `https://github.com/5co-hub/ai-agent-architecture-comparison/blob/3381422/projects/ai-workforce/drafts/2026-12-07_skills_neon-relay.diff.md`）。

### 4.1 T3 を第一候補にする作業（本文の作業は §4.0 のとおり「効き始める条件」を待たない）

- Claude プロバイダに頼む作業（長文、設計、レビュー）。Claude プロバイダは利用可を確認済み。
- Antigravity プロバイダ（モデル `gemini-4-carbon`、effort low）に頼む作業（公開情報の難しい調査、長文の照合、難しい設計の下書き）。GUI でのサインイン後に利用可を確認済み。
- **照合・相談・点検の案件では、この Antigravity 行は「回してよい先」ではなく必須1系統として扱う**（2026-12-06 06:21 JST 若松さん決定。回し先の正本は `2026-11-15_grok-minimal-multillm.md`。この正本が決めるのは起動経路だけ）。入れる Gemini は **Gemini 4 Neon をメイン**とし、**Neon が使えないときは Gemini 4 Carbon の high** で代わりにする。複雑な問題の検証や推計では、Neon が使えるときでも Gemini 4 Carbon の high（`gemini-4-carbon-high`）を選んでよい（2026-12-06 06:37 JST 若松さん提案、11:30 JST 指示）。T3 で動作確認済みなのは下の表のとおり `thought_level=low` だけで、Neon も Carbon の high も T3 では**未確認**（§10-16 は未決。確認できていないものを確認済みとして書かない）。T3 が起動しない・応答しない・エラーで止まる・そのモデルを拒否するときは、既存どおり（§4.0・§4.2・§6.2）CLI の `agy` に落とし、理由を `progress.md` に1行書く。Rutzbo の AI-shelpha の起動ガード（launch-guard）に Neon の3つを足す作業は須藤 航@tw0 が行う（2026-12-06 06:24 JST 若松さん決定）。足し終わるまでは Carbon high で代わりにする。この正本は起動ガードとフックに触らない（§8-3）。`gemini-4-neon-xhigh` はこの決定に含まれないので使わない。Shelpha のデータの範囲は広げない（§4.3 のまま）。
- **Codex プロバイダに頼む作業（コード修正、テスト、差分）。第一候補は `--provider codex --model gpt-6-astra --option reasoningEffort=low`。**2026-11-27 13:12 JST の再試験で `reasoningEffort=low` だけ通ることを確認（`effort` と `thought_level` は拒否）。ただし T3 CLI が拒否するモデルがあるため、下の例外を守る（§4.2）。
- 起動の形（確認済み。AGENTS.md のあるフォルダで実行し、`--provider` と `--model` は必ず一緒に指定する）：

```
~/.local/bin/t3 thread start . --provider <プロバイダ> --model <モデル> --option <名前=low> --wait "..."
```

`--option` の名前はプロバイダごとに違う（ひとつに揃えない）。2026-11-27 13:12 JST、Rutzbo の T3（v0.1.12-nightly.20261124.5209）で、3つの名前を3つのプロバイダにそれぞれ渡して `t3 thread start … --wait` を実行して確かめた（通るものは exit 0・Thread 発行。通らないものは「Unknown option」と supported options が出る）。ほかのプロバイダ・モデルは未確認。

| プロバイダ / モデル | 通る名前 | 通らない名前 |
|---|---|---|
| claudeAgent / claude-opus-5-5 | `effort=low` | `reasoningEffort`・`thought_level` |
| codex / gpt-6-astra | `reasoningEffort=low` | `effort`・`thought_level` |
| antigravity / gemini-4-carbon | `thought_level=low` | `effort`・`reasoningEffort` |

- 起動場所の決まりは既存どおり（`2026-11-17_launch-in-agents-md-dir.md`）。T3 CLI も AGENTS.md のあるリポジトリかフォルダに cd してから起動する。使い捨てフォルダでは起動しない。起動前に `test -f AGENTS.md`。

### 4.2 既存の直接 CLI を使う作業（T3 を使わない）

- **Codex は T3（`gpt-6-astra`）が第一候補、直接 `codex exec` がフォールバック。**（2026-11-24 更新。Codex を直接起動だけに限る旧い扱いは取り消した。）
  - 第一候補：`--provider codex --model gpt-6-astra --option reasoningEffort=low`（2026-11-27 13:12 JST の再試験で確認。`effort` は通らない）。
  - 直接 `codex exec` に落とすのは次の2つのとき：(a) T3 が使えないとき（稼働確認の失敗、起動の失敗、Rutzbo の停止やログイン切れ）、(b) **T3 が拒否するモデルが必要なとき**。
  - (b) の具体：`gpt-6.2-astra` と `gpt-6.1-sol` は T3 CLI だと 400（ChatGPT アカウントでは未対応）。原因と回避策は未解決。事実の縛りが強い記事の下書きで承認されているモデルは `gpt-6.2-astra`（`approved_offload_patterns.md` の P6）なので、**その作業は直接 `codex exec` のまま**。
- Muse（`muse-run`）への取り次ぎは、T3 経由の可否が未確認のため、当面 `muse-run` のまま。
- `agy` で行っている Google 接地の調べもの・Drive 周りの読み役は、当面 `agy` のまま（正本 `2026-11-15_grok-minimal-multillm.md` の回し先表）。
- 短い判断（1往復で終わるもの）は、どちらにも取り次がない。
- Rutzbo の稼働確認に失敗したとき、または T3 の起動が失敗したときは、必ず既存 box CLI に切り替える（§6）。

### 4.3 渡してよいデータ（既存ルールのまま。変更しない）

- 秘密の値（パスワード・APIキー・トークン・Cookie）は、どの経路にも書かない。1Password の参照だけを書く。
- 顧客名・人事データ（評価・給与・面談）は LLM に渡さない。
- Shelpha のデータそのもの（推計値・推計データ）は原則どのLLMにも出さない。ASIN 単位データについては、**Rutzbo の中だけ**で定められた相手に渡してよいという例外が出ている（正本 `rules/2026-11-23_shelpha-asin-multillm-exception.md`）。チャット・box・ほかのサービスには出さない。例外の終わりは若松さんが宣言する。
- T3 経由で扱えるデータの範囲が、この例外のどこに当たるかは**未決**。§10 の判断事項に回す。確認が取れるまで、T3 には Shelpha のデータそのものを渡さない。（注記 2026-11-26：2026-11-26 15:32 JST 若松さん決定により、例外の正本 `rules/2026-11-23_shelpha-asin-multillm-exception.md` に定める補正作業を除く。補正作業では 須藤@tw1 → Rutzbo上のT3 → LLM（Claude〈claudeAgent〉と Codex）を使ってよい。さらに 2026-11-26 15:33–15:34 JST 若松さん追加決定により、補正作業では T3 の Antigravity プロバイダ経由の Gemini、Rutzbo 内で直接動かす Gemini CLI（`/opt/homebrew/bin/gemini`）、Rutzbo 内の Ollama（`127.0.0.1` 直接。T3 には乗せない。導入済みは `gemma4:26b` と `qwen-slide:latest`）も使ってよい。T3 に Ollama プロバイダは足さない。補正作業の範囲外へ Shelpha のデータを出すことは不可のまま）

### 4.4 作業×二段（通常使用／高度な検証）のモデル割当（案）

若松さんの指示（2026-11-24）「通常使用と高度な検証でモデルを使い分けるので表にまとめる」に対する案である。**この表の割当そのものは、2026-11-24 22:30 JST の承認（判断事項 1〜14）には含まれない。§10-15 は未決のままである。**

二段の意味：

- **通常使用**＝安く速い側。effort low を既定にする。日常の取り次ぎはこちら。
- **高度な検証**＝最終確認・事実の縛りが強い記事・設計レビュー向け。強いモデル、または high 相当の effort を使う。

書き方の決まり：

- セルに書くのは「**実際に使え、かつ承認済みまたは実機で確認済み**のモデル」だけ。カタログに名前があるだけのモデルは推奨にしない。
- 割当の根拠が弱いところは「（案）」と書き、§10 の判断事項に回す。
- 不明なところは「未割り当て（理由）」と書く。空欄を埋めない。

| 作業 | 通常使用 | 高度な検証 | 起動経路（T3 provider・model） | 出典 |
| --- | --- | --- | --- | --- |
| 調べもの（research。公開情報の調査・照合） | `gemini-4-carbon` effort low | `gemini-4-carbon` の high（**案**。T3 CLI での high 成功は未確認。agy 側の `gemini-4-carbon-high` という名前と、T3 の `--model gemini-4-carbon`＋`effort=high` が同じものを指すかも未確認） | `--provider antigravity --model gemini-4-carbon --option thought_level=low`（low のみ T3 CLI で確認済み。2026-11-27 13:12 JST 再試験および `rules/2026-11-27_workforce-pillars-enforce.md` §9：`effort` は通らず `thought_level` だけ通る）。T3 が使えないときは `agy` | T3 実機確認（Rutzbo、2026-11-24 19時台 JST、読み取りのみ）／`/workspace/mllm/llm-hub/configs/routing_rules.yaml`（web_research → antigravity_cli、fallback grok）。**`gemini-3.8-flash` と `gemini-4-argon` は使わない**（`/workspace/orgchart/grok_usage_relief/approved_offload_patterns.md` の P6）。routing_rules の `antigravity_cli.default_model`（"Gemini 3.8 Flash"、2026-11-05 時点）は古く、正本が追いついていない |
| 長文・設計・レビュー | `claude-opus-5-5`（effort low は方針。T3 でこの effort を実際に呼んだ記録は「Claude プロバイダ利用可」までで限定的） | 点検も `claude-opus-5-5`。事実の縛りが強い記事の下書きだけ `gpt-6.2-astra`（**T3 不可のため直接 `codex exec`**）→ `claude-opus-5-5` で点検。**`claude-fable-5-2` は高度の既定にしない（承認なし）** | `--provider claudeAgent --model claude-opus-5-5 --option effort=low`。T3 が使えないときは `claude -p`。`gpt-6.2-astra` は T3 を通さず直接 `codex exec` | `approved_offload_patterns.md` の P6（2026-11-18 13:02 承認。事実縛りモデルの `gpt-6.2-astra` への変更は `top2.md` 記載、2026-11-23 05:27）／T3 実機確認（caches/claudeAgent.json に opus-5-5・sonnet-5-5・fable-5-2、effort は low〜ultrathink） |
| コード（修正・テスト・差分） | `gpt-6-astra` effort low | `gpt-6.2-astra`（**直接 `codex exec`**。T3 CLI では 400） | 第一候補 `--provider codex --model gpt-6-astra --option reasoningEffort=low`（2026-11-27 13:12 JST 再試験で確認）。フォールバックは直接 `codex exec` | T3 実機確認（2026-11-24。T3 CLI で成功を確認したのは `gpt-6-astra` のみ。`gpt-6.2-astra` / `gpt-6.1-sol` は 400）／`routing_rules.yaml`（code_generation → codex_cli）／本正本 §4.1・§4.2 |
| 短い判断（1往復で終わるもの） | Jev | 未割り当て（より強いモデルを充てる承認がない。無理に割り当てない） | T3 経路なし（T3 には回さない） | `routing_rules.yaml`（short_judgment → jev）／`https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-15_grok-minimal-multillm.md`／`approved_offload_patterns.md` の P7・P8（短い判断は Jev） |
| 機密の大量分類・整形（分類・名前の正規化・形式変換） | Ollama `gemma4:26b`（Rutzbo、`127.0.0.1` のみ。temperature 0、JSON、1件ずつ呼ぶ。まとめ呼びするときは出力上限を上げる）。2026-11-24 21:31 JST 若松さん承認（「ollamaを手段に加えて」） | 未決 | **未接続**（T3 には乗せず、Rutzbo の localhost API を直接呼ぶ。T3 に Ollama／カスタム〈OpenAI互換〉プロバイダは未追加） | 試験 39/40・中央値 0.54秒（2026-11-24、`/workspace/orgchart/grok_usage_relief/2026-11-24_ollama-trial.md`）。本番の機密データで使う前に再試験が必要。Shelpha データを渡す承認はない。LM Studio は採用しない（試すときだけ起動。比較：`/workspace/orgchart/grok_usage_relief/2026-11-24_ollama-vs-lmstudio.md`）。`routing_rules.yaml` の `qwen_local` は `enabled: false` のまま（この正本では触らない）／§4.5 |

表に関する注意：

- 上の表は**モデル台帳の代わりではない**。aac（`/workspace/mllm/ai-agent-architecture-comparison`）を `rg 'gemini-4-carbon|claude-opus|gpt-6'` で探しても現行のモデル台帳は見つからなかった。そのため割当の根拠は、上の出典列にある正本・承認ファイルと、2026-11-24 の T3／Ollama 実機確認（読み取りのみ）に限る。
- T3 の Antigravity のモデル一覧には `gemini-4-neon` / `gemini-4-argon` / `gemini-4-hydrogen` / `gemini-3.8-flash` / orchestrator 系 / `gpt-oss-120b-medium` もあるが、**一覧にあること＝承認ではない**ため推奨に置いていない。
- 機密の大量分類・整形の通常使用は、2026-11-24 21:31 JST に若松さんが Ollama を手段として加えることを承認した。以前の「ローカルLLMは今は使わない／未割り当て」という記述は、この行については撤回する。
- 表の割当でよいかは §10 の判断事項。

### 4.5 ローカルLLM（Rutzbo の Ollama）

確認した事実だけを書く。**設定変更の手順は書かない。有効化やプロバイダ追加は、承認後に人が行う。**

- Rutzbo に `ollama` が入っており（`/opt/homebrew/bin/ollama`）、`ollama serve` が動いている。導入済みのモデルは**2つだけ**：`gemma4:26b`（18 GB）と `qwen-slide:latest`（21 GB）。**新しいモデルの pull は不要**（容量は既にある）。
- 待ち受けは **`127.0.0.1:11434` のみ（localhost だけ。外部には公開されていない）**。
- `routing_rules.yaml` では **`qwen_local` は `enabled: false`**（コメント：box 導入は案の確認後）。endpoint は `http://127.0.0.1:11434/v1`。
- **T3 には Ollama プロバイダを追加していない。** T3 のアプリ内文字列には OpenAI / OpenRouter / Anthropic / Ollama / LM Studio / カスタム（OpenAI互換）という種類があり、ポート 11434 や名前に ollama を含む場合を `ollama` 種別として扱う分岐もある。これは「追加できる種類がある」という事実にとどまり、**今は追加されていない。この正本でも追加しない**（若松さんの承認が必要。§10-17 は未決）。
- box からこの Ollama を呼ぶ経路は**未確立**（従来どおり）。使えるのは Rutzbo 上の localhost からだけ。
- `qwen-slide:latest` が公式のどのモデルに当たるかは、`/workspace/orgchart/llm_compare/model_catalog.md`（確認日 2026-11-22）でも未確認。
- 2026-11-24 21:31 JST、若松さんが「ollamaを手段に加えて」と承認した。§4.4 表のとおり、機密の大量分類・整形の**通常使用**は Ollama `gemma4:26b`（Rutzbo、`127.0.0.1` のみ。temperature 0、JSON、1件ずつ。まとめ呼びするときは出力上限を上げる）。**高度な検証は未決。** 起動は T3 **未接続**で、Rutzbo の localhost API を直接呼ぶ（T3 プロバイダは追加しない）。
- 予備試験は 40件中39件正解、1件あたり中央値 0.54秒（2026-11-24、`/workspace/orgchart/grok_usage_relief/2026-11-24_ollama-trial.md`）。使ったのは人名や顧客名を抜いた言い換え依頼文で、Shelpha データは含めていない。**本番の機密データで使う前に再試験が必要。**
- **LM Studio は採用しない。** 普段は Ollama を使い、LM Studio は試すときだけ起動する（比較：`/workspace/orgchart/grok_usage_relief/2026-11-24_ollama-vs-lmstudio.md`）。
- **Shelpha のデータそのものを Ollama に渡してよい、という承認はない。** 2026-11-23 の ASIN 例外が名指ししている相手は `claude -p`（fable を含む）・`codex exec`・`agy` の `gemini-4-carbon-low/medium/high` だけで、**T3 経由と ollama は含まれない**。可否は §10 の判断事項（未決）。（注記 2026-11-26：2026-11-26 15:32 JST 若松さん決定により、例外の正本 `rules/2026-11-23_shelpha-asin-multillm-exception.md` に定める補正作業を除く。補正作業では 須藤@tw1 → Rutzbo上のT3 → LLM（Claude〈claudeAgent〉と Codex）を使ってよい。さらに 2026-11-26 15:33–15:34 JST 若松さん追加決定により、補正作業では T3 の Antigravity プロバイダ経由の Gemini、Rutzbo 内で直接動かす Gemini CLI（`/opt/homebrew/bin/gemini`）、Rutzbo 内の Ollama（`127.0.0.1` 直接。T3 には乗せない。導入済みは `gemma4:26b` と `qwen-slide:latest`）も使ってよい。T3 に Ollama プロバイダは足さない。補正作業の範囲外へ Shelpha のデータを出すことは不可のまま）

## 5. box 上の Bot が Rutzbo の T3 に届く経路（未確立）

**現時点で、box 上の Bot が Rutzbo のポート 3773 や `~/.local/bin/t3` を直接呼べる経路は確立していない。** 確立しているかのように書かない。読んだBotも、あるものとして扱わない。

事実として分かっていること：

| 項目 | 状態 |
| --- | --- |
| Rutzbo 上の T3 Code（Beta）GUI | 動作する。GUI 自身のサーバはポート 3773（Rutzbo のローカル） |
| T3 CLI（`~/.local/bin/t3`） | Rutzbo 上では上記の形で使える |
| box → Rutzbo の経路 | **未確立・未検証** |
| box → Rutzbo の Ollama | 経路確認（設定変更なし）は実施済み。ただし Ollama は localhost のみ・ポート非公開・`qwen_local` 未有効 |
| Tailscale 経由の案 | 中止済み。box 側プラグイン導入と会社ネット参加、Rutzbo 側 Tailscale 起動、SSH ローカルフォワードは、会社端の Grok Bot が未参加（Cursor Free では会社参加不可）のため実施していない |

### 5.1 経路の試験の進め方（承認済み。開始は配布後、かつ §3 の条件を満たしてから。今は始めない）

（注記 2026-11-26：2026-11-26 16:50 JST 若松さん決定（須藤 航@tw1 経由）により、範囲は全Bot、本文の作業は T3 必須。CLI は T3 が使えないときだけ。本文の作業についてはこの節の「須藤 航と汐見 遼の2体だけ」「ほかのBotには広げない」をこの決定で置き換える。下の記録と比べ方〈3・4〉は使ってよい。詳細は §4.0。2026-11-26 若松さん決定（須藤 航@tw1 経由、PR #1426 への回答）で、この試験手順は記録として残し、本文の作業については §4.0 を優先する書き方で承認済み）

1. 経路は新たに作らず、**Rutzbo 上で動くBotだけが T3 を使う**範囲に限って試験する（§10-5、2026-11-24 22:30 JST 承認）。
2. 経路が確認できたら、まず**須藤 航と汐見 遼の2体だけ**で試験する。ほかのBotには広げない。
3. 試験では、取り次ぎ1件ごとに次を記録する：成功／失敗、失敗の理由の1行、使った経路（T3 か既存 CLI か）、所要時間。
4. 1週間の試験のあと、**不合格率**（取り次ぎのやり直しが発生した割合）と**使用量の変化**を、試験前の実測と並べて比べる。数字がないものは「未計測」と書き、作らない。
5. 悪化していなければ、若松さんの確認を取ってから対象Botを広げる。悪化していれば、この正本を取り下げるか書き直す。
6. 本文の作業は §4.0 のとおり全BotでT3必須で、配布や「効き始める条件」を待たない（旧文：試験の開始は榊 亮介の配布後〈2026-11-27 15:19 JST のリセット後〉で、§3 の「効き始める条件」を満たしてから）。

## 6. 使う前の稼働確認と、失敗時の必須フォールバック

### 6.1 使う前の稼働確認（T3 に取り次ぐ前に毎回）

1. 経路が生きているか（§5 の経路が確立したあと、その経路での到達確認を1回）。
2. T3 の GUI が「This T3 home is unavailable」になっていないか。なっている場合、原因は CLI で別に起動した `t3 serve`（または同等のサーバ）が居ることである。対処は、その余分なサーバの PID を終了すること。**この対処は Rutzbo を操作できる人（または若松さんの承認を得た担当）が行う。Bot が勝手に他のプロセスを落とさない。**
3. 使うプロバイダのサインインが切れていないか（Claude／Antigravity）。切れていたら GUI でのサインインが必要で、これは人の作業になる。
4. 稼働確認が1回で通らなければ、待たずに §6.2 へ移る。ポーリングして待ち続けない。

### 6.2 フォールバック（必須）

- （注記 2026-11-26：2026-11-26 16:50 JST 若松さん決定（須藤 航@tw1 経由）により、範囲は全Bot、本文の作業は T3 必須。CLI は T3 が使えないときだけ。「T3 が使えないとき」は、起動しない・応答しない・エラーで止まる・接続できないとき。詳細は §4.0）
- T3 が使えないときは、**必ず**既存の box CLI に切り替えて作業を続ける。作業を止めない。
  - 長文・設計・レビュー → `claude -p`
  - コード・テスト・差分 → `codex exec`（§4.2 のとおり、第一候補は T3 の `gpt-6-astra`。直接 `codex exec` はフォールバック。`gpt-6.2-astra` が必要なときは最初から直接）
  - セカンドオピニオン、Codex 枠が少ないときのコード → `muse-run`
  - Google 接地の調べもの、Drive 周り → `agy`
- 切り替えたら、`progress.md` に1行だけ理由を残す（例：`HH:MM JST | 切替 | T3不通のためclaude -pへ`）。
- 単一マシンのリスクを前提にする：夜間・週末に Rutzbo のログイン切れやサーバ詰まりが起きても、若松さんがすぐ直せないことがある。**T3 が復旧するのを待つのではなく、フォールバックで終わらせる。**
- 若松さんへ T3 の復旧作業を頼むのは、その作業がフォールバックでは終わらないときだけ。夜0〜7時の一斉の問いかけはしない（`rules/2026-11-17_bulk-bot-query.md`）。

## 7. 進捗・停滞の報告（既存ルールに合わせる）

既存の決まりをそのまま使う。ここに手順を書き直さない。正本は `2026-11-16_codex-progress-file.md` と `2026-11-16_no-silent-stall.md`。

- 取り次ぎ先には、区切りごとに `progress.md` へ1行追記させる（形式 `HH:MM JST | 段階 | 一言`、詰まったら `BLOCKED | 理由`、最後に `DONE | 結果の場所`）。T3 経由でもこの一文を指示文に入れる。
- `progress.md` の先頭行に自分のBot名を書く。
- 前面で待ち切れない仕事は Shell ツールのバックグラウンド（`block_until_ms 0`）で起動し、完了通知で起きる。ポーリングしない。`nohup` / `setsid` / `disown` / 末尾 `&` だけで切り離さない。T3 CLI を使う場合も同じ扱いとする（**T3 CLI でこの起こし方が成立するかは未検証。§10 の判断事項**）。
- 完了後は `progress.md` を `tail -3` だけ読む。
- 「進める／送る／登録する」など着手・完了を約束する文は、同じターンで開始呼び出しを出したあとにだけ書く。出せないときは約束せず、未着手と理由を書く。
- 順番作業は1本の起動で `A && B` につなぐ。つなげないときは `NEXT | … | wait_for:DONE | status:pending` を1行書く。
- 報告は SMART の5項目。T3 の出力をそのまま事実として報告しない。確かめていない点は「未確認」と書く。

## 8. やってはいけないこと

1. T3 Connect と Publish を使わない。
2. テレメトリをオンにしない（オフのまま）。
3. Rutzbo の次のものに触らない：agy hooks、launch-guard、Tailscale、ファイアウォール、ポート、ルータ、ログイン項目。T3の設定作業では、`~/work/AI-shelpha` のフックや設定ファイルを変えない。Shelphaの作業で開いて使うのはよい。
   - launch-guardが通すモデル名に限り、若松さんがその都度、Bot・場所・足すモデル名を指定して承認したときだけ、その1回に限って変更できる。承認の日時と若松さんの言葉の原文を memory/decisions.md に DEC として残す。他の項目（agyのフック、Tailscale、ファイアウォールなど）に例外はない。
4. 「Install managed runtime」を押さない。
5. Antigravity プロバイダの設定で、API キー・GCP プロジェクト・ロケーションを埋めない（空のまま）。binary path は Automatic、instance ID は `antigravity` のまま。
6. 秘密の値（パスワード・APIキー・トークン・Cookie）を、指示文・`progress.md`・この種の文書・ログに書かない。1Password の参照だけ。
7. 顧客名・人事データ（評価・給与・面談）を LLM に渡さない。人事データを社員が見られる場所に置かない。
8. Shelpha のデータそのものを、認められた例外の範囲外へ出さない。チャット・box・ほかのサービスには出さない。
9. 若松さんの承認なしに、送信・投稿・購入・削除・契約・main へのマージ・本番反映をしない。
10. 新しい GitHub リポジトリを作らない。
11. 配布が済むまで、この正本を根拠に他Botへ運用変更を連絡しない。スキルの正本を書き換えない（配布は榊 亮介の作業。§9）。
12. 使ってはいけないフラグ（`--dangerously-skip-permissions`、`--permission-mode bypassPermissions`、`-s danger-full-access`、`muse` の `--yolo` 等）は T3 を使う場合も同じく使わない。
13. Bot が自分の判断で Rutzbo のプロセスを終了させない（§6.1 の `t3 serve` 終了も人の作業）。

## 9. 配布計画

- **配布はまだ済んでいない。** 配布は榊 亮介（Template）の作業である。この正本を今この場で他Botへ送ったり、スキルへ反映したりしない。git commit / push / main マージをしない（`/workspace/knowledge` は git リポジトリではない）。
- 配布の担当：榊 亮介（Template）。
- 配布の条件：
  1. 2026-11-27 15:19 JST の Grok 週次リセットを過ぎている（**未了**）。
  2. 若松さんがこの内容を確認している（**2026-11-24 22:30 JST 承認で充足**）。
- 正本ファイルは `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-24_t3-harness-relay.md`（`_draft` を外して確定。草案ファイルは残していない）。
- 周知は藤村 秀明（メインGrokBot）。@tw1 への展開を含めて 2026-11-24 22:30 JST に承認済み。
- 本文の作業は §4.0 のとおり全BotでT3必須で、「効き始める条件」を待たない（旧文：配布後も §3 の「効き始める条件」を満たすまで T3 第一候補の運用は開始しない）。CLI は T3 が使えないときだけ。
- 配布はまだ済んでいない（この注記を足しても変わらない）。

## 10. 若松さんに決めてもらうこと（1項目1判断）

**1〜14 は 2026-11-24 22:30 JST に若松さんが承認した（すべて草案どおり。@tw1 への展開も承認）。15〜20 は今回の承認に含まれず、未決のままである。**

1. この文書を、全Bot共通ルールとして進めてよいか。→ **承認（2026-11-24 22:30 JST、草案どおり）。正本化した。**
2. 配布を榊 亮介（Template）が行うことでよいか。→ **承認（同日時、草案どおり）。配布は榊。**
3. 周知を藤村 秀明が行うことでよいか。→ **承認（同日時、草案どおり）。@tw1 への展開も承認。**
4. 配布の時期は「2026-11-27 15:19 JST のリセット後かつ確認後」でよいか。→ **承認（同日時、草案どおり）。リセット後に配布。**
5. box → Rutzbo の経路を、どの方法で確立しようとするか（Tailscale 案は中止済み。次の候補の選定を含む）。推奨：まず「経路を作らず、Rutzbo 上で動くBotだけが T3 を使う」範囲に限って試験する。理由：box からの経路は未確立で、確立には会社ネットや端末側の変更が絡み、若松さんの手を要するため。→ **承認（同日時、草案どおり＝推奨のとおり）。経路を作らず Rutzbo 上のBotに限って試験する。**
6. 試験を須藤 航と汐見 遼の2体で始めてよいか。→ **承認（同日時、草案どおり）。2体で開始（開始は §3 の条件を満たしたあと）。**（注記 2026-11-26：2026-11-26 16:50 JST 若松さん決定（須藤 航@tw1 経由）により、範囲は2体から全Botに変わった、本文の作業は T3 必須。CLI は T3 が使えないときだけ。詳細は §4.0）
7. 試験の期間と、広げる判断に使う指標（不合格率・使用量）をこれでよいか。→ **承認（同日時、草案どおり）。1週間、不合格率と使用量で判断。**
8. Codex の取り次ぎを「第一候補は T3 の `--provider codex --model gpt-6-astra --option reasoningEffort=low`（2026-11-24 草案は `effort=low`。2026-11-27 13:12 JST 再試験で訂正）、フォールバックは直接 `codex exec`（T3 が使えないとき、および T3 が拒否するモデルが必要なとき）」としてよいか。推奨：**よい**。理由：`gpt-6-astra` は T3 CLI で動くことを確認済みで、拒否される `gpt-6.2-astra` / `gpt-6.1-sol`（400）は直接起動で回せるため、取り次ぎを止めずに済む。→ **承認（同日時、草案どおり）。**
9. Muse（`muse-run`）を T3 経由にする検討を、今回の範囲に含めるか。推奨：含めない。理由：T3 側の可否が未確認で、論点が増えるため。→ **承認（同日時、草案どおり）。含めない。**
10. T3 に Shelpha のデータそのもの（ASIN 単位データ）を渡してよいか。T3 は Rutzbo 上で動くが、2026-11-23 の例外に挙がっている相手（`claude -p` / `codex exec` / `agy` の指定モデル）に T3 経由が含まれるかは未決。推奨：含めない（渡さない）。理由：例外は相手を名指しで限定しており、拡張は若松さんの宣言が必要なため。→ **承認（同日時、草案どおり）。T3 には Shelpha のデータそのものを渡さない。**（注記 2026-11-26：2026-11-26 15:32 JST 若松さん決定により、例外の正本 `rules/2026-11-23_shelpha-asin-multillm-exception.md` に定める補正作業を除く。補正作業では 須藤@tw1 → Rutzbo上のT3 → LLM（Claude〈claudeAgent〉と Codex）を使ってよい。さらに 2026-11-26 15:33–15:34 JST 若松さん追加決定により、補正作業では T3 の Antigravity プロバイダ経由の Gemini、Rutzbo 内で直接動かす Gemini CLI（`/opt/homebrew/bin/gemini`）、Rutzbo 内の Ollama（`127.0.0.1` 直接。T3 には乗せない。導入済みは `gemma4:26b` と `qwen-slide:latest`）も使ってよい。T3 に Ollama プロバイダは足さない。補正作業の範囲外へ Shelpha のデータを出すことは不可のまま）
11. T3 の GUI が「This T3 home is unavailable」になったときの余分なサーバ終了を、誰が行うか（Bot には行わせない案でよいか）。→ **承認（同日時、草案どおり）。Bot には行わせない。人の作業。**
12. Rutzbo が夜間・週末に止まったとき、復旧を待たずにフォールバックで終わらせる扱いでよいか。→ **承認（同日時、草案どおり）。復旧を待たずフォールバックで終わらせる。**
13. T3 CLI をバックグラウンド（`block_until_ms 0`）で起こす形が成立するかの検証を、試験に含めてよいか（未検証）。→ **承認（同日時、草案どおり）。試験に含める。成否は依然未検証。**
14. 配布時の正本ファイル名を `rules/2026-11-27_t3-harness-relay.md` とするか、別の名前にするか。→ **承認（同日時）。22:30 JST の正本化指示に従い、正本ファイル名は `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-24_t3-harness-relay.md` とした（案にあった `2026-11-27_t3-harness-relay.md` は採らない）。**

以下 15〜20 は**未決**（2026-11-24 22:30 JST の承認に含まれない）。

15. §4.4 の二段表（通常使用／高度な検証）の割当でよいか。推奨：このままで試す。理由：承認済みまたは実機確認済みのモデルだけを置き、根拠が弱いところは「案」「未割り当て」にしてあるため。
16. 調べものの「高度な検証」を `gemini-4-carbon` の high にしてよいか。推奨：先に T3 CLI で high の呼び出しが通るかを1回確かめ、通ってから決める。理由：T3 CLI での high 成功が未確認で、agy 側の `gemini-4-carbon-high` との名前の対応も未確認のため。
17. T3 に Ollama またはカスタム（OpenAI互換）プロバイダを足すか。推奨：**今は足さない**。理由：T3 側に種類はあるが未追加で、追加は設定変更に当たり若松さんの承認が必要なため。
18. `routing_rules.yaml` の `qwen_local`（`enabled: false`）を有効化するか。推奨：今は有効化しない。理由：通常使用は Rutzbo の localhost API 直接呼びで足り、`routing_rules.yaml` は触らない方針のため。box からの経路も未確立。
19. Rutzbo の Ollama にある2モデル（`gemma4:26b` / `qwen-slide:latest`）を、どの作業にどう使い分けるか。通常使用（機密の大量分類・整形）は `gemma4:26b` を割り当て済み（2026-11-24 21:31 JST 承認。「ローカルLLMは今は使わない」は撤回）。`qwen-slide:latest` と高度な検証は未決のまま。理由：`qwen-slide` の公式モデルIDとの対応が未確認で、高度な検証の割当承認もないため。新しい pull は不要。
20. Shelpha のデータそのもの（ASIN 単位データ）を Rutzbo の Ollama に渡してよいか。推奨：**渡さない**。理由：2026-11-23 の例外は相手を名指しで限定しており（`claude -p` / `codex exec` / `agy` の指定モデル）、ollama は含まれていないため。拡張は若松さんの宣言が必要。（注記 2026-11-26：例外の正本 `rules/2026-11-23_shelpha-asin-multillm-exception.md` に定める補正作業を除く。2026-11-26 15:33–15:34 JST 若松さん決定により、補正作業では Rutzbo 内の Ollama（`127.0.0.1` 直接。T3 には乗せない。導入済みは `gemma4:26b` と `qwen-slide:latest`）を使ってよい。同じく T3 の Claude〈claudeAgent〉・Codex（15:32 決定）・Antigravity 経由の Gemini、Rutzbo 内の Gemini CLI も使ってよい。T3 に Ollama プロバイダは足さない。補正作業の範囲外へ Shelpha のデータを出すことは不可のまま）

## 11. 用語一覧（言葉／意味／出典）

| 言葉 | 意味 | 出典 |
| --- | --- | --- |
| T3 Code（Beta） | Rutzbo 上で動いている開発支援ツール。GUI とコマンド（`~/.local/bin/t3`）を持ち、プロバイダとモデルを指定してスレッドを開始できる。GUI 自身のサーバはポート 3773 | **公式では確認できなかった**（この文書はネット検索をしていない）。ここに書いた意味は、Rutzbo 上で確認された挙動の範囲にとどめている |
| 「ハーネス込み」 | 若松さんの発言にある言い方。公式の名称としては確認できなかったため、見出し語として使わない。この正本では「取り次ぎ先の実行環境（GUI・プロバイダの認証状態・CLI）をそのまま残したまま作業を取り次ぐこと」の意味で扱う | 若松さんの発言（2026-11-24）。製品用語としては**公式では確認できなかった** |
| Antigravity（プロバイダ名） | T3 の GUI の Providers 一覧に表示されるプロバイダの1つ。モデル `gemini-4-carbon`、effort low で利用可を確認済み。instance ID は `antigravity` | T3 の GUI 画面表示（Rutzbo）。公式ドキュメントは**未確認** |
| `--provider` / `--model` / `--option` | T3 のコマンドに渡す指定。`--provider` と `--model` は必ず一緒に指定する。`--option` の名前はプロバイダごとに違う（claudeAgent は `effort`、codex は `reasoningEffort`、antigravity は `thought_level`。§4.1 の表） | Rutzbo 上で確認済みのコマンド形（2026-11-27 13:12 JST 再試験）。公式ドキュメントは**未確認** |
| `gpt-6-astra` | T3 の Codex プロバイダのモデル名（slug）。T3 CLI 経由で動くことを確認した唯一の Codex モデル。この正本ではコードの通常使用に置く | Rutzbo 上の T3 実機確認（2026-11-24、caches/codex.json と CLI 起動）。公式ドメインでは**確認できなかった**（この文書はネット検索をしていない）。社内正本：本ファイル §4.1・§4.4 |
| `gpt-6.2-astra` | Codex のモデル名。事実の縛りが強い記事の下書きに承認されている。**T3 CLI では 400 になるため、直接 `codex exec` で使う** | `/workspace/orgchart/grok_usage_relief/approved_offload_patterns.md` の P6（2026-11-18 13:02 承認、モデル変更は `top2.md` 2026-11-23 05:27）。400 の事実は Rutzbo 上の T3 実機確認（2026-11-24）。公式ドメインでは**確認できなかった** |
| Ollama | ローカルの機械の中でモデルを動かすための実行環境。Rutzbo に入っており、`127.0.0.1:11434` でだけ待ち受ける（外部非公開）。導入済みは `gemma4:26b` と `qwen-slide:latest` の2つ | Rutzbo 上の実機確認（2026-11-24、読み取りのみ。§4.5）。公式ドメインでは**確認していない**（ネット検索をしていないため）。社内正本：`/workspace/mllm/llm-hub/configs/routing_rules.yaml`（endpoint `http://127.0.0.1:11434/v1`） |
| `qwen_local` | `routing_rules.yaml` に書かれたローカルモデルの回し先の名前。機密の大量分類・名前の正規化・形式変換の第一候補だが、**`enabled: false`（未有効）**。有効化は承認後 | `/workspace/mllm/llm-hub/configs/routing_rules.yaml`（最終コミット 2026-11-05、ブランチ feat/usage-reporting-shadow-roles）／`/workspace/orgchart/grok_usage_relief/approved_offload_patterns.md` 用語一覧「ローカルQwen」（未有効のため対象外） |
| 通常使用 / 高度な検証 | 若松さんの指示（2026-11-24）にある2段の使い分け。**通常使用**＝安く速い側、effort low を既定にする日常の取り次ぎ。**高度な検証**＝最終確認・事実の縛りが強い記事・設計レビュー向けの、強いモデルまたは high 相当の effort | 若松さんの発言（2026-11-24）。製品用語ではないため公式では**確認できない**。社内正本：本ファイル §4.4 |
| 「This T3 home is unavailable」 | T3 の GUI に出る表示。CLI で別に起動した `t3 serve`（または同等のサーバ）が居るときに出る。対処はその余分なサーバの PID を終了すること | Rutzbo 上で確認した事象。公式の説明は**未確認** |
| T3 Connect / Publish | T3 の機能名。この正本では使わないと決めている | T3 の GUI 画面表示（Rutzbo）。機能の中身は**未確認**。使わないため確認もしない |
| Rutzbo | 社内の Mac mini（machineId <machine-id>）。T3 Code の GUI が動いている機体 | 社内の呼び名。`https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-15_grok-minimal-multillm.md`（Shelpha 推計を rutzbo 内だけで扱う旨の記述） |
| 取り次ぎ（Handoff） | Bot が自分で作業せず、ほかのLLMに作業を渡すこと。回し先の選び方と渡してよいデータの線引きが定められている | `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-15_grok-minimal-multillm.md`、`https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-14_handoff-by-file.md` |
| `progress.md` | 取り次ぎ先が区切りごとに1行追記する進捗ファイル。先頭行に元のBot名を書く | `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-16_codex-progress-file.md`、`https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-16_no-silent-stall.md` |
| `block_until_ms 0` | Shell ツールのバックグラウンド起動。完了通知で Bot が起きる。切り離し（`nohup` 等）は禁止 | `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-16_no-silent-stall.md` 第2節 |
| フォールバック | 第一候補が使えないときに切り替える別の経路。この正本では既存 box CLI（`claude -p` / `codex exec` / `muse-run` / `agy`）を指す | `https://github.com/5co-hub/template/blob/main/docs/agents/AGENTS.md`（c）、`https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-15_grok-minimal-multillm.md` 回し先表 |
| `agy` | box 上で Gemini 系モデルを呼ぶために使っているコマンド。法人アカウント用と個人アカウント用で HOME を分けている | `https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-15_grok-minimal-multillm.md` 回し先表 |
| Shelpha | 社内のデータ元の呼び名。データそのもの（推計値・推計データ）の取り扱いに制限がある | `https://github.com/5co-hub/template/blob/main/docs/agents/AGENTS.md`（d）、`https://github.com/5co-hub/template/blob/main/docs/agents/rules/2026-11-23_shelpha-asin-multillm-exception.md` |
| GMV | 全Botの仕事がつながる北極星の指標（目標 800億円） | `https://github.com/5co-hub/template/blob/main/docs/agents/AGENTS.md`（a） |
| まとめ役 | 複数の段（LLM・CLI）を順番に起動し、結果をまとめる役 | 設計書9章（`https://github.com/5co-hub/ai-agent-architecture-comparison/blob/3381422/projects/ai-workforce/2026-12-07_neon-orchestrator-design.md`）、採用案10章（`https://github.com/5co-hub/ai-agent-architecture-comparison/blob/3381422/projects/ai-workforce/2026-12-07_neon-orchestrator-adoption-proposal.md`） |
| Neon（Gemini 4 Neon） | Carbon と Hydrogen の中間のモデル。§4.0-A は `gemini-4-neon-high` | 設計書9章、https://antigravity.google/docs/models/ |
| Orchestrator（Neon） | `gemini-pro-orchestrator-neon`。§4.0-A ではまとめ役に使わない | 設計書9章 |
| 入れ子 | agy -p の中から、さらに agy・codex exec・claude -p を起動すること | 設計書9章 |
| `--settings` | その回だけの設定（permissions.allow など）を渡すオプション。保存されない | 設計書9章、https://antigravity.google/docs/permissions.md |
| launch-guard | 起動前に cwd の AGENTS.md と棚、指示文の読む層と合格条件を確かめるコマンド | 設計書9章 |
| Grok の手数 | ①LLM起動回数 ②出力を読んだ回数 ③ツール呼び出し ④読んだ出力バイト で数えたもの | 設計書10.9「数え方」 |

## 人が確かめること

- **用語の出典**：製品側の用語（T3 Code、Antigravity プロバイダ、T3 Connect / Publish、GUI の表示文）に公式 URL を付けられていない。この文書ではネット検索を行わず、推測の URL を書かない方針を取り、該当箇所に「公式では確認できなかった」「未確認」と明記した。**公式ドメインでの確認は人（または検索を許された取り次ぎ）が行う必要がある。**
- **「ハーネス込み」**：公式名称として確認できなかったため、見出し語にしていない。§11 で中身（実行環境を残したまま取り次ぐこと）として説明した。この解釈が若松さんの意図と合っているかは、§10-1 の承認（2026-11-24 22:30 JST、草案どおり）に含まれる扱いとした。用語そのものの公式確認は依然として残る。
- **未確立の経路**：box → Rutzbo の T3 経路は §3・§5・§11 で一貫して「未確立・未検証」と書いた。確立済みと読める箇所は入れていない。Tailscale 案が中止済みであることも明記した。
- **配布・起動の指示をしていないか**：この文書は配布・連絡・設定変更・Rutzbo への接続・T3 の起動やログインを指示していない。§1・§3・§9 で「配布は榊 亮介の作業で、まだ済んでいない」「効き始める条件を満たすまで開始しない」と明記した。配布は 2026-11-27 15:19 JST のリセット後。実作業（経路の確立、試験の開始、配布）は、この正本を配ったあとに始まる。
- **Codex の扱いを 2026-11-24 に変更した**：Codex を直接起動だけに限る旧い扱いは取り消し、第一候補を T3 の `--provider codex --model gpt-6-astra --option reasoningEffort=low`（2026-11-27 13:12 JST 再試験で訂正。旧い `effort=low` は通らない）、フォールバックを直接 `codex exec` に直した（§3・§4.1・§4.2・§4.4・§6.2・§10-8・§11）。T3 CLI で成功を確認したのは `gpt-6-astra` のみで、`gpt-6.2-astra` と `gpt-6.1-sol` は 400 のままである。**他の Codex モデルが T3 CLI で通るかは未確認**。人が確かめる余地がある。
- **二段表（§4.4）の弱いところ**：①`gemini-4-carbon` の **high を T3 CLI で呼べたかは未確認**（確認済みは low のみ）。②agy 側の `gemini-4-carbon-high` という名前と、T3 の `--model gemini-4-carbon`＋`effort=high` が同じものを指すかは**未確認**。③T3 の Claude プロバイダで `claude-opus-5-5` を**どの effort で実際に呼んだかの記録は限定的**（「Claude プロバイダ利用可」まで）。④短い判断の「高度な検証」は**未割り当て**、機密の大量分類・整形の「高度な検証」は**未決**のままにした（通常使用の `gemma4:26b` は 2026-11-24 21:31 JST に承認）。
- **モデル台帳がない**：aac を `rg 'gemini-4-carbon|claude-opus|gpt-6'` で探しても現行のモデル台帳は見つからなかった。表の根拠は正本・承認ファイルと 2026-11-24 の実機確認だけで、**台帳との突き合わせは未実施**。`/workspace/orgchart/llm_compare/model_catalog.md`（確認日 2026-11-22）は一部が実機より古い。
- **正本が追いついていない箇所**：`routing_rules.yaml` の `antigravity_cli.default_model` は 2026-11-05 時点で "Gemini 3.8 Flash" のままだが、`gemini-3.8-flash` と `gemini-4-argon` を公開版に使わないことは P6 で承認済みである。表には 3.8 / argon を置いていない。**正本の更新が必要かは人の判断**。
- **ローカルLLM（§4.5）**：2026-11-24 21:31 JST に、機密の大量分類・整形の通常使用へ Ollama `gemma4:26b`（`127.0.0.1` のみ）を加えることが承認された。「ローカルLLMは今は使わない」は撤回。呼び出しは localhost API 直接で、T3 は未接続（プロバイダ未追加）。`qwen_local` は未有効のまま（`routing_rules.yaml` は触らない）。高度な検証と `qwen-slide:latest` の割当は未決。LM Studio は採用しない（試すときだけ起動）。本番の機密データで使う前に再試験が必要。Shelpha データを渡す承認はない。
- **Shelpha データの線引き**：2026-11-23 の ASIN 例外が名指ししている相手に **T3 経由と ollama は含まれない**。表・本文のどこにも「Shelpha を ollama や T3 に回してよい」とは書いていない。T3 へ渡さないことは §10-10 として 2026-11-24 22:30 JST に承認済み（§4.3）。ollama へ渡してよいか（§10-20）は未決で、未決のまま渡さない（§4.5）。例外の拡張は若松さんの宣言が必要。（注記 2026-11-26：2026-11-26 15:32 JST 若松さん決定により、例外の正本 `rules/2026-11-23_shelpha-asin-multillm-exception.md` に定める補正作業を除く。補正作業では 須藤@tw1 → Rutzbo上のT3 → LLM（Claude〈claudeAgent〉と Codex）を使ってよい。さらに 2026-11-26 15:33–15:34 JST 若松さん追加決定により、補正作業では T3 の Antigravity プロバイダ経由の Gemini、Rutzbo 内で直接動かす Gemini CLI（`/opt/homebrew/bin/gemini`）、Rutzbo 内の Ollama（`127.0.0.1` 直接。T3 には乗せない。導入済みは `gemma4:26b` と `qwen-slide:latest`）も使ってよい。T3 に Ollama プロバイダは足さない。補正作業の範囲外へ Shelpha のデータを出すことは不可のまま）
- **用語の出典**：`gpt-6-astra`・`gpt-6.2-astra`・Ollama・通常使用／高度な検証は、公式ドメインでの確認ができていない（この文書はネット検索をしていない）。§11 に「公式では確認できなかった」と書き、社内正本のパスを付けた。**公式確認は人（または検索を許された取り次ぎ）が行う必要がある。**
- **残る未決**：§10 の 15〜20（二段表の割当、`gemini-4-carbon` high、Ollama プロバイダ追加、`qwen_local` 有効化、`qwen-slide` と高度な検証、ollama への Shelpha データ）。1〜14 は 2026-11-24 22:30 JST に承認済み。15〜20 は今回の承認に含まれないので、承認済みとして扱わない。13 で承認されたのは「検証を試験に含めること」で、T3 CLI のバックグラウンド起動が成立するかは依然未検証である。
- **2026-11-26 16:50 JST の決定（§4.0）の読み方（確定済み）**：2026-11-26 若松さん決定（須藤 航@tw1 経由、PR #1426 への回答）で次の3点が決まり、未解決ではなくなった。①適用時期：#1426 の main へのマージ後すぐ適用し、配布（榊 亮介）の完了は待たない。§1-1 より本文の作業については §4.0 が優先する（配布が済んでいない事実は変わらない）。②送信対策の必須条件が揃わない端末は「T3 が使えないとき」に含め、CLI へ回す。③§5.1 の以前の試験手順は記録として残し、本文の作業については §4.0 を優先する。Shelpha の例外範囲は変えていない。
- **この更新でしていないこと**：配布、他Botへの連絡、git commit / push（`/workspace/knowledge` は git リポジトリではない）、設定変更、Rutzbo への書き込み、T3 へのプロバイダ追加、`routing_rules.yaml` の変更。いずれも行っていない。正本化（`_draft` を外す改名）と本文の承認反映だけを行った。

---

使用LLM：Claude Code（Opus 5）。起案は汐見 遼。

## T3の利用状況送信への対策（必須条件）

根拠: `projects/t3-telemetry-check/findings.md`（2026-11-25 検証）。T3の商品利用イベントは既定オンで、既定の受け口は `https://ingest.t3.codes`、送信は10秒周期のバッチ。

T3を第一候補にできるのは、下の3つがすべて揃った端末に限る。1つでも欠けていれば、T3は第一候補にせず、boxのCLIを使う。

### 必須1: 環境変数2つを、シェル設定とLaunchAgentの両方に入れる

| 変数 | 値 |
|---|---|
| `T3CODE_TELEMETRY_ENABLED` | `false` |
| `T3CODE_OTEL_SDK_DISABLED` | `true` |

- 入れる場所は2経路とも必須。シェル設定（`~/.zshrc` と `~/.zprofile`）と、LaunchAgent から `launchctl setenv <変数名> <値>` を RunAtLoad で実行する。
- 片方だけでは穴が残る。シェル設定だけだと、シェルを経由せず起動したアプリに効かない。LaunchAgentだけだと、plistが読まれる前の起動に効かない。
- 確認: `launchctl getenv T3CODE_TELEMETRY_ENABLED` と `launchctl getenv T3CODE_OTEL_SDK_DISABLED` が期待値を返し、稼働中のT3プロセス全部の環境に両方が入っていること。
- 効く範囲: 商品利用イベントの送信、relay tracing、OTLP export が止まる。Identifyのローカル読み取りは止まらない（必須3で対処する）。

### 必須2: /etc/hosts で受け口を 0.0.0.0 に向ける

`/etc/hosts` に次の1行を入れる。

```
0.0.0.0 ingest.t3.codes
```

環境変数が落ちた・読まれなかったときの網。これもIdentifyのローカル読み取りは止めない。

### 必須3: PR #42299 以降を含む版だけを使う

- T3のバージョンは、ホームの認証ファイル（`~/.codex/auth.json`、`~/.claude.json`）を読む処理を廃止した PR #42299（2026-11-25 マージ）以降を含む版に限る。https://github.com/pingdotgg/t3code/pull/42299
- それ以前の版（たとえば 0.1.11）は、送信をオフにしていても起動のたびにこれらのファイルを読む処理が残っている。
- 確認: 入れた版が #42299 を含むこと。含まない版は必須3を満たさない。

### 3つが揃うまでの運用

- T3は第一候補にしない。boxのCLIを使う。
- hosted web は使わない。server側の環境変数では止まらない。

## 個人 Colab で実行する段（Shelpha 検証期間中だけ）

**対象：Shelpha 検証期間中（若松さんの終了宣言まで）。** 使うのは個人 Google AI Ultra（widenormal@gmail.com）の個人版 Colab、契約 CU の範囲内（2026-12-28 18:16 JST 若松さん決定）。Colab Enterprise への切り替え（案C）は未承認であり、若松さんの承認なしに切り替えない。

### いつ Colab に回すか

- 機械学習（学習・交差検証・重要度）や、Rutzbo のメモリ・環境で重い集計。
- 依頼者が Colab を指定したとき。
- 軽い計算も、Rutzbo ではなく Colab で回す（手順2）。

### 流れ（人間→Bot→T3/CLI→LLM→Colab）

1. Bot が T3（不可なら CLI）で LLM にノートブックを書かせる。置き場は AGENTS.md のあるリポジトリの projects/<案件>/。入力ファイル・SPEC.md・README_upload.md（アップロードする2ファイルと sha256）を同じ場所に。
2. 軽い計算も、Rutzbo ではなく Colab で回す。オフラインでは実行せず、ノートブックを書いたらすぐに手順4の Colab CLI で動かす。重い計算（ハイメモリ・GPU・長時間）は、先に手元（Rutzbo か box）でデータの一部を抜き出した小さな試験を通してから（BQ なし）、手順4で Colab で全データの本番を回す。決まった処理はスクリプトで（2026-12-30 21:51 JST 若松さん決定）。
   理由：標準 CPU の消費は 0.08 CU/時（2026-12-30 20:14 JST の実測）で無駄がわずかなこと。レビューには実際の出力が要ること（WELLA v1 のリークも、出力を見て見つかった）。
3. 独立レビュー：Rutzbo の qwen4:latest と Gemini（agy gemini-4-neon-high）の2系統。対象はコードと、手順4で Colab で出た結果。リーク・交差検証の分け方・BQ の範囲・出力の識別子を点検し、両方合格まで直して手順4で Colab で再実行する（元の版は *_v1 で残す）。Shelpha 検証期間中（若松さんの終了宣言まで）は、DEC-20261230-001・DEC-20261230-002（5co-hub/shelpha-memory `memory/decisions.md`）に基づき、独立レビュー・照合に使うLLM（Rutzboの qwen4:latest、agy の Gemini）と、分析・検証・機械学習のLLMに、生データ・ASIN・売上を渡してよい。若松さんの終了宣言で元に戻る（戻し方は DEC-20261230-002）。秘密の値（鍵・トークン・パスワード・Cookie）は渡さない。B.parquet は開かない。
4. Colab 実行：ブラウザは使わず、公式の Google Colab CLI（`colab` コマンド、https://github.com/googlecolab/google-colab-cli）で行う。T3（不可なら CLI）から Codex または Claude にコマンドを打たせる。標準 CPU、Colab 内蔵の生成 AI は使わない、共有しない。手順は ①`colab usage`（実行前の CU 残量）②`colab new -s <名前>`（実行環境を立ち上げる）③`colab upload`（ノートと入力）④`colab exec -s <名前> -f <ノート>.ipynb`（実行）⑤`colab download`（出力 zip を保存）⑥`colab stop -s <名前>`（止める）⑦`colab usage`・`colab sessions`（実行後の CU 残量と、残っている実行環境が0件であること）。出た結果は手順3の2系統レビューにかける。失敗したとき、またはレビューで不合格のときは Colab 上で直し続けず、手順1〜3（ノートブックの修正、重い計算では小さな試験、レビュー）に戻して直し、この手順4で再実行する。サインインは個人 Google AI Ultra（widenormal@gmail.com）で、実行する端末（Rutzbo）に1回だけ若松さんが行う（2026-12-30 20:14 JST、Rutzbo で立ち上げ・実行・停止と CU 残量の取得を確認）。CLI が使えないときだけ、box のブラウザで「アップロード、全部実行、出力の保存、ランタイムの削除」の4つに限って操作する（画面操作は Grok の使用量が重く、2026-12-07 の決定で Grok にさせない作業に入っているため）。
5. セッション台帳：Colab 実行も1行として sessions/<bot>.yaml に書き、終わったら消す。
6. 報告：結果・根拠・限界（候補と事実を分ける）・CU・保存場所。

### 記録

- 作業フォルダの progress.md に「Colab（個人Ultra）｜実行前後のCU｜秒数」を1行書く。
- 返事の末尾の印は、今のやり方（LLM だけを書く）のままとする。

### 止める条件

- CU を使い切りそう、分割しても完走しない、割当が不安定 → 若松さんに相談。Colab Enterprise への切り替え（案C）は未承認であり、若松さんの承認なしに切り替えない。
- サインインや2段階認証が要る、または Colab CLI のサインインが切れた → 若松さんに頼む（画面を渡すか、サインイン用のURLを送る）。

### 実例

- WELLA：projects/wella-opi-p2-ml-anomaly-2026-12-28/（v1 は両レビュー不合格 → v2 両合格 → Colab 89 秒、CU 2500→2500）。

### 機械学習の自動反復ルール

出典：DEC-20261231-005（5co-hub/shelpha-memory memory/decisions.md）、2026-12-31 21:39 JST に若松さん承認

**第1条（適用範囲）** 本ルールは、若松さんの承認後に開始するShelphaの機械学習に適用する。承認済みのデータ範囲内で、特徴量、モデル、学習条件を変えて精度を改善する作業に限る。

**第2条（開始時の目標）** 担当Botは初回の実行前に、主指標、合格基準、止める条件をprogress.mdに記録し、若松さんに1行で知らせる。若松さんの指定があればそれに従う。指定がなければ本ルールの既定値を用い、返事を待たずに開始する。

**第3条（回数）** 確認なしで実行できるのは、初回を含む最大3回とする。目標に達したら、3回を待たずに終了する。レビューの指摘修正または実行環境の障害による再実行は、合わせて追加1回まで認める。この再実行の消費量と経過時間も上限に含める。仮説を変えても回数をリセットしない。4回目以降を希望する場合は、結果と推奨案を示して若松さんに1回だけ確認する。

**第4条（既定の目標）** 異常予測の既定の主指標は、時間ホールドアウトにおける異常全体のAUCとし、0.70以上を目標とする。売上の落ち込みなど種類別のAUCも併記し、評価できない種類は陽性数と理由を記す。合格には主指標の達成と、採用するコードおよびColabの実行結果に対するGemini（gemini-4-neon-high）およびqwen4:latestの独立レビュー2系統の合格が必要である。各回は機械的な点検を行い、初回、目標到達時、最終回には2系統レビューを行う（同じ結果の重複レビューは不要）。売上推計の月合計WAPEは、障害月を含む値と除く値を併記し、Shelpha全体の許容誤差5%と比べる。補正を保留している間、WAPEの低下を異常予測の合格条件にはしない。異常予測以外の機械学習で目標の指定がない場合、担当Botは同じ目的の既存承認基準を用いる。それもない場合は、開始時に主指標と基準となる単純な予測方法を決めて最大3回まで試行し、結果を比較して報告する。この場合は自動で合格とはしない。

**第5条（早期停止）** 目標に達した場合、または上限に達した場合は終了する。前回までの最良値に対する改善が、AUCで0.01未満の回が2回続いたら頭打ちとして終了する。最良値からAUCが0.03以上低下した回は採用せず、残り回数があれば最良の回に戻って別の仮説を試す。2回続けて同様に低下したら終了する。学習に将来の情報が混ざった疑いがある場合は、その結果を合格に使わず直ちに停止する。AUCが1回で0.15以上上昇した場合は、次に進む前にリークを点検し、否定できなければ停止する。範囲を変えずにコードや特徴量で解消できるリークは、第3条の追加再実行の範囲で修正してよい。同じエラーが2回続いたら終了する。既存の「同じやり方で3回失敗したら止める」ルールも維持する。

**第6条（評価の固定）** ラベル定義、データ範囲、評価指標、データ分割は開始時に固定する。特徴量やモデルの選択は、可能な限り学習期間内の時系列の検証で行い、最終評価用の将来月を繰り返し見て調整した場合は、その旨を報告する。指定された比較用の分割がある場合は、全回で同じ分割の結果も報告する。

**第7条（上限）** 初回を含む一連の作業全体で、次のいずれかに達したら、新しい実行を始めず終了する。実行中のものが1回の上限に達した場合は、その実行を停止する。Colabの実行環境は終了・失敗のいずれでも停止する。
- Colab：個人Google AI Ultraの契約内CU、標準CPUのみ。3回と追加再実行を合わせてCUの表示上の減少は5以内。1回で2を超える見込み、または実際に超えた場合は停止する。
- Colab実行時間：1回10分、合計40分。
- LLM：コード作成と2系統レビューを合わせて合計60万トークン。従量課金の追加利用は0円とし、既存の契約内で行う。
- 経過時間：着手から最終レビューまで120分。前回までの消費時間から次の1回が上限を超えると見込まれる場合も、次の回を始めない。
- 消費量を取得できない項目は「未計測」と記録する。複数の検証案件を経て実測値がたまったら、上限の見直しを提案する。

**第8条（報告）** 各回の終了時に、progress.mdへ1〜3行を記録する。内容は、時刻（JST）、回数、変えた点と仮説、主指標と補助指標および前回との差、レビュー結果、実行秒数、CU、次に行うこととする。若松さんへの途中連絡は、確認が必要で停止する場合に限る。途中で確認が必要な場合でも、承認の必要な作業だけを止め、許可された範囲の残作業は続ける。終了時に若松さんへ1回まとめて報告する。内容は、終了理由と合格・未達、各回の変更点と指標、最良の回、分かった要因、レビュー結果、消費量の合計、推奨する次の一手1つとする。失敗で停止した場合は既存ルールどおり3行で報告する。目標達成後のダッシュボード作成や本番反映は、別に定められた手順に従う。

**第9条（自動で進めない場面）** 次の場合は、残り回数があっても該当する作業を止め、若松さんの承認を得る。
- 補正の適用、または補正候補の本番データへの反映。
- 異常のラベル定義、評価指標、データ分割の変更、目標の引き下げ。
- 対象カテゴリー、商品、期間、障害月の扱いなど、データ範囲の変更。新しい外部データの追加。
- High-RAM、GPU、Colab Enterpriseの利用、追加の従量課金、第3条・第7条の上限を超える実行。
- Shelphaの設定・データの変更、削除、外部共有・送信、秘密の値の取り扱いの変更。
- 解消できないリークの疑い。
