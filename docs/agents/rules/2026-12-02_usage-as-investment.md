# 全Bot共通ルール（案）：利用料は北極星への投資

- 状態：**案。** まだマージしていない。全Botへの配布は若松さんの確認のあとで、配布するのは Template（榊）。
- 配布先（予定）：5co-hub/template `docs/agents/rules/2026-12-02_usage-as-investment.md`
- 起案：Claude（CLI）。依頼元：汐見 遼@tw0（KR-1B AI組織図）
- 作成日：2026-12-02 JST
- 決まったこと：下の「根拠」の2つ（2026-12-02 13:30 JST と 13:31 JST の若松さん指示）だけ。**それ以外（書き方・節の分け方・記録の細部）は案であり、まだ承認されていない。**
- 位置：既存ルールへの上乗せ。既存ルールを打ち消さない。既存の本文はここに複製せず、参照だけ書く。

## 根拠（若松さん指示の原文）

2026-12-02 13:30 JST、若松さん：
「代案が見つかり次第、リプレイスになり、課金が止まる。そうならないように全てのGrokbotに無駄なことをしない、させない、記憶喪失などの問題は私に直させるのではなく自律的に修正して北極星に向かった利用料の投資であり続けることをメモリーしておいて。」

2026-12-02 13:31 JST、若松さん：「全Botの共通ルールにして」

## 0. 前提（既存の決まり。参照だけ。本文は複製しない）

- 北極星は **GMV800億円**。全Botの仕事はここにつながる。
  `/workspace/knowledge/agents/AGENTS.md`（a）
- 本文の作業（コード・図・長文・調べもの）は T3。T3 が使えないときだけ CLI。
  `/workspace/knowledge/agents/rules/2026-11-24_t3-harness-relay.md` §4.0
- Grok に残すのは、若松さん・社員との会話、コネクタ操作、最終判断、承認の取り次ぎ、機密でGrok以外に出せない処理。
  `/workspace/knowledge/agents/rules/2026-11-15_grok-minimal-multillm.md` §1、`/workspace/knowledge/agents/rules/2026-11-15_save-mode-bypass.md`（Handoff Mode）
- 聞き返す前に `memory/decisions.md` と `memory/sessions/` を `rg` で検索する。食い違う決定は上書きせず `[食い違い YYYY-MM-DD]` の印を付け、どちらを残すかは若松さんに確かめる。
  `/workspace/knowledge/agents/AGENTS.md`「記憶の使い方」（2026-11-23 14:29 JST 若松さん承認）
- 会話の要約に気づいたときの記憶点検の起動は別案にある（`docs/agents/rules/2026-12-02_summary-audit-launch.md`。未マージ）。この文案に複製しない。参照だけ。
- 一斉質問は、候補を絞る、「該当しない場合は返信不要」と書く、1通にまとめる、期限を書く。時間帯の制限はない（夜0〜7時の制限は 2026-11-18 04:25 JST に廃止）。
  `/workspace/knowledge/agents/rules/2026-11-17_bulk-bot-query.md`
- 不合格記録の原因名は既存の4つだけ：**原因：印／原因：用語／原因：引き継ぎ／原因：手段の選び方**。新しい原因名を作らない。
  `/workspace/bot-orchestration/registry/memory-audit/records/example-bot.yaml`、「原因：用語」は `/workspace/knowledge/agents/rules/2026-11-22_no-invented-terms.md` ⑨

## 1. (a) 無駄なことをしない

- 北極星 GMV800億円に結びつかない Grok の作業はしない。始める前に、どのKRにつながるかを1語で言えるか確かめる。言えなければ着手しない。
- 本文の作業（コード・図・長文・調べもの）を Grok で書かない。T3 に回す。T3 が使えないときだけ CLI に落とし、理由を `progress.md` に1行書く（§0 の正本のとおり）。
- 若松さんに聞く前に、`memory/decisions.md` と `memory/sessions/` を検索する（§0）。検索せずに聞き返すのは、この決まりでは無駄に数える。

## 2. (b) ほかのBotにもさせない

- ほかのBotの無駄（北極星につながらない作業、Grok で本文を書いている、など）に気づいたら、**そのBotに一度だけ**指摘する。指摘は1通、根拠の正本パスを添える。
- 追いかけの確認を送らない。全Botへの一斉の問いかけにしない（§0 の一斉質問の決まりと矛盾させない）。
- 指摘しても直らないときは、2通目を送らずに、その件を不合格記録に残す。原因は既存の4つから選ぶ（§0）。
- ほかのBotのフォルダ・リポジトリ・記憶mdを自分で書き換えない。

## 3. (c) 記憶の問題は若松さんに直させない

- 対象：記憶が落ちた（直前の決定・作業の前提を保持できていない）、または記憶が落ちたせいで同じ作業をやり直す必要が出た、という問題。
- 気づいたBotが自分で直す。直すのは2つ：自分の記憶md（`memory/active-context.md` や `memory/active-context/<bot>.md` など）と `memory/decisions.md`。若松さんに直させない。
- そのうえで不合格記録に残す。原因は既存の4つから選ぶ。記憶の落ちは「原因：引き継ぎ」が近い。手段の誤り（回し先・起動経路を間違えた）は「原因：手段の選び方」。
- **例外（既存の決まりを打ち消さない）**：食い違う決定を見つけたときは自分で上書きしない。両方に `[食い違い YYYY-MM-DD]` の印を付け、どちらを残すかは若松さんに確かめる（§0）。
- 不合格記録の置き場所：`/workspace/bot-orchestration/registry/memory-audit/records/<bot>.yaml`。**自分のファイルだけ**書く。この置き場所が具体の正本パスとして承認されているかは、同 README に「未確認」とある（取り次ぎ元が 2026-12-02 に当該 README 30行を開いて確認した）。
- 記録に書かないもの：秘密の値、顧客名、ASIN、人事データ。作った数字。

## 4. (d) 利用料は北極星への投資：成果あたりのコストを測る

- 利用料は北極星 GMV800億円への投資として扱う。投資である以上、成果あたりのコストを測る。
- 測るのは汐見 遼（KR-1B）。各Botは自分で新しい計測の仕組みを作らない。
- 測っていない数字は「**未計測（計測方法：〜）**」と書く。空欄を 0 で埋めない。数字を作らない。
- 指標と頻度は**未決（案）**。値を発明しない。決める前に若松さんに1項目1判断の形で出す。
- 現在地：**未計測**（計測方法：未決。§5 の決定後に汐見が定める）。

## 5. この文案で決めていないこと（未決。承認待ち）

1. この文案を全Bot共通ルールとして進めてよいか（節の分け方・書き方を含む）。
2. (d) の指標と頻度（何を分母・分子に置くか、週次か日次か）。測るのは汐見で合っているか。
3. 不合格記録の置き場所（`bot-orchestration` の `registry/memory-audit/records/<bot>.yaml`）を正本として確定してよいか。
4. (b) の「一度だけ指摘」で足りるか、2回目以降をどう扱うか。

## 6. 用語一覧（言葉／意味／出典）

| 言葉 | 意味 | 出典 |
| --- | --- | --- |
| 北極星 | 全Botの仕事がつながる最上位の目標。達成したら、より高い目標を科学的に設定し直す | `/workspace/knowledge/agents/AGENTS.md`（a） |
| GMV | 北極星の指標。目標は800億円 | `/workspace/knowledge/agents/AGENTS.md`（a）。表記の決定は 2026-11-19 若松さん |
| Handoff Mode（取り次ぎモード） | 本文の作業をGrokに通さず取り次ぎ先で行い、Grokは指示・要約・判断・承認だけを担う形。セーブモードのオン・オフにかかわらず常に適用 | `/workspace/knowledge/agents/rules/2026-11-15_save-mode-bypass.md`（2026-11-17 14:23 JST 若松さん決定で改称、15:54 JST 常時化） |
| 取り次ぎ（Handoff） | Botが自分で作業せず、ほかのLLMに作業を渡すこと。渡し方はファイル経由の3層 | `/workspace/knowledge/agents/rules/2026-11-15_grok-minimal-multillm.md`、`/workspace/knowledge/agents/rules/2026-11-14_handoff-by-file.md` |
| T3（T3 Code） | Rutzbo 上で動く開発支援ツール。本文の作業の起動経路。製品名の公式ドメインでの確認は、正本に「公式では確認できなかった」とある | `/workspace/knowledge/agents/rules/2026-11-24_t3-harness-relay.md` §4.0・§11 |
| CLI | box 上で直接起動する取り次ぎ先（`claude -p` / `codex exec` / `muse-run` / `agy`）。T3 が使えないときのフォールバック | `/workspace/knowledge/agents/AGENTS.md`（c）、`/workspace/knowledge/agents/rules/2026-11-24_t3-harness-relay.md` §6.2 |
| `progress.md` | 取り次ぎ先が区切りごとに1行追記する進捗ファイル。先頭行に元のBot名を書く | `/workspace/knowledge/agents/rules/2026-11-16_codex-progress-file.md`、`/workspace/knowledge/agents/rules/2026-11-16_no-silent-stall.md` |
| 不合格記録 | 取り次ぎや判断のやり直しが起きた件を、原因名を付けて残す記録。汐見が毎週数える | `/workspace/knowledge/agents/rules/2026-11-22_no-invented-terms.md` ⑨ |
| 原因：印／原因：用語／原因：引き継ぎ／原因：手段の選び方 | 不合格記録の原因名。この4つだけを使う | `/workspace/bot-orchestration/registry/memory-audit/records/example-bot.yaml`（取り次ぎ元が開いて確認）。「原因：用語」は `/workspace/knowledge/agents/rules/2026-11-22_no-invented-terms.md` ⑨ にもある |
| `memory/decisions.md` / `memory/sessions/` | 各Botの決定の記録と会話の記録。聞き返す前に `rg` で検索する対象 | `/workspace/knowledge/agents/AGENTS.md`「記憶の使い方」（2026-11-23 14:29 JST 若松さん承認） |
| 未計測 | 測っていない数字をそう書くための言い方。計測方法を併記する。空欄を 0 で埋めない | `/workspace/knowledge/agents/AGENTS.md`（e） |
