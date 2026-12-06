# ①全Bot共通層 の索引（初版・2026-11-16）

- 層：①全Bot共通
- 役割：**このファイルは索引である。** 決まりの本文は書かない。詳細の正本は、下に並べた日付付き `rules/` の各ファイルと `/workspace/knowledge/agents/AGENTS.md`。
- 状態：**2026-11-16 17:14 JST 若松さん承認**（初版。2026-11-16 17:04 JST の指示で作成）。配布・AGENTS.mdへの反映・各リポジトリの変更は若松さんの承認後。配布は Template（榊さん）。
- 設計の正本：`/workspace/knowledge/agents/rules/2026-11-16_llm-context-layers.md`（3層の考え方・書式・上限行数・試行の順番）

- **Templateの記憶3層の読み方**：① `CLAUDE.md`（決まりの正本、毎ターン。`AGENTS.md` は案内）→ ② `memory/active-context/<姓>.md`（いまの状態、従来の `active-context.md` もセッション開始時）→ ③ 作業の前に `bash scripts/decisions-tool.sh latest memory/decisions.md`（決定履歴）。`.claude/skills/` は手順の置き場（記憶ではない）。

## 1. 決まりの正本（承認済み。各1行＋絶対パス）

- 前の状態に戻さないための3点：[正本](2026-12-02_regression-prevention.md)
- 決定履歴の書き方：[正本](2026-12-03_decision-history-format.md)
- **全Bot共通の作業ルール本体**（目的、LLMの使い分け、呼び出し方、守ること、報告の形）
  `/workspace/knowledge/agents/AGENTS.md`
- **取り次ぎは層ごとの独立mdで渡す**（`/workspace/handoff/` に1件1フォルダ。メッセージは場所＋結論＋依頼だけ）
  `/workspace/knowledge/agents/rules/2026-11-14_handoff-by-file.md`（2026-11-14 01:50 JST 若松さん決定）
- **Grokは極力トークンを使わず、重い作業はマルチLLMに委託する**（回し先の選定、Grokに残すもの、出してはいけないもの）
  `/workspace/knowledge/agents/rules/2026-11-15_grok-minimal-multillm.md`（2026-11-15 10:28 JST 若松さん承認）
- **使ったLLMを末尾に識別子で書く**（`[CLD]` など。識別子の一覧もこのファイルだけ）
  `/workspace/knowledge/agents/rules/2026-11-15_llm-tag-suffix.md`（2026-11-16 06:26 JST 若松さん承認）
- **Codex進捗ファイル方式**（`progress.md` に区切りごとに1行。Grokは `tail -3` だけ）
  `/workspace/knowledge/agents/rules/2026-11-16_codex-progress-file.md`（2026-11-16 16:18 JST 若松さん決定）
- **外部との連携はイベント駆動（できごとが起きたら動く方式）を第一選択にする**（定期チェック（ポーリング）は使えないときだけ、理由を書いて使う）
  `/workspace/knowledge/agents/rules/2026-12-06_event-driven-first.md`（2026-12-06 13:40 JST 若松さん指示。反映案。マージと配布は確認後）

## 2. 正本だが、ファイルの状態が「案」のもの（混ぜて強制しない）

- **常にHandoff Mode（取り次ぎモード）**（セーブモードのオン・オフにかかわらず、作業を止めず本文の作業はboxのCLIだけで行う。2026-11-17 15:54 JST 若松さん決定で常時化）
  `/workspace/knowledge/agents/rules/2026-11-15_save-mode-bypass.md`
  状態：ファイルの冒頭は「案」。ただし**セーブモード中の扱いの変更自体は 2026-11-15 16:05 JST 若松さん承認**（`2026-11-15_grok-minimal-multillm.md` の記載）。全Bot配布・main反映は承認後。
- **人物写真の生成と審査でGrokトークンを減らす**（原則生成しない、窓口はフォトディレクター、審査の流れ）
  `/workspace/knowledge/agents/rules/2026-11-14_person-photo-low-grok.md`
  状態：ファイルの冒頭は「案 v2」。中の個別の決定（2026-11-14 12:45／13:38 など）は若松さん決定として書かれている。全Bot周知とAGENTS.md反映は承認後。
  ※12番（全身は丸ワイプにしない／丸ワイプはバストアップ）は構図の決まりで、③層向きの内容。移すかどうかは設計案の決定事項6-8(i)。

## 3. まだ承認前のこと（案。承認済みと混ぜない。従わせない）

次の3つは**案であり、いま全Botに強制するものではない**。試行と承認を経てから効く。

- **取り次ぎの指示文3層の読み方**（Templateの記憶3層とは別）：①全Bot共通 → ②Bot・リポジトリごと（`<リポ>/AGENTS.md`・`CLAUDE.md`・`memory/`）→ ③作業の種類ごと（`<リポ>/docs/site-rules/<種類>.md`）。上から順に読み、全部は読まない。
- **合格条件の渡し方**：取り次ぐ前に、指示文の冒頭へ①②③の絶対パスと合格条件を書く。判定できる形で書く。書けていない取り次ぎは送らない。受け手は空欄なら作業を始めずに1行で差し戻す。
- **必須スキル化**：取り次ぎ手順を共有スキル `handoff-context-layers` として、自分以外のLLM・Botに作業を渡すBot全員の必須スキルにする（決定事項6-11）。本文案は `/workspace/knowledge/agents/rules/2026-11-16_handoff-context-layers_SKILL.md`。**スキルカタログには入れておらず、インストール・配布もしていない。**

## 4. どこへ書くか（迷ったとき）

- 全Botに効く＝①（`rules/` に日付付きファイル＋AGENTS.mdの索引に1行）。1つのリポジトリ／1つのBotだけ＝②。作業の種類＝③。
- **迷ったら③に書く。①には書かない。** ①は全Botが毎回読む（＝毎回トークンを使う）。
- 決定を受けたBotが、**その場で・当日中（JST 24時）に1行**書く。書く4つ：決定日時（JST）・要約1〜2行（命令形）・出典（誰の指示か＋どの会話か）・適用範囲。
- 原文の全文は貼らない。新しい台帳・一覧・ダッシュボードは作らない。

## 5. mdに書かないもの（再掲。短く）

- 秘密の値（パスワード・APIキー・トークン・Cookie）。書くのは1Passwordの項目名だけ。
- 人事・給与・評価・面談の中身。社員が見られる場所に置かない。
- 覚書などで扱う場所が限られているデータ（決められた端末の外に出さないもの）。
- Shelpha の数値・推計・推計手法。データ元として書くときは「Shelpha」と書く（別名は書かない）。
- 顧客名・仕入れ先名。
- 幹部のみ公開の情報（特定の個人の所属・役職を含む）。社員向け・全Bot向けのmdに書かない。例としても書かない。幹部向けの置き場所は若松さんの指定待ち（決定事項6-7）。
- 判断できないときは書かずに、若松さんに「どこへ置くか」を1行で聞く。

## 6. 参考（正本ではない）

- 共有スキル `/home/box/agent-data/workflows/grok-minimal-multillm/SKILL.md`・`claude-codex-cli/SKILL.md` は短い入口。**正本は `rules/` 側。**
- `/workspace/knowledge/agents/dot-handoff/` は 2026-11-02 時点のbox外向けスナップショット。正本にしない。
- `rules/` 内の `.bak-*` / `.orig-*` は参考。正本と見間違えない（削除しない）。

## 変更記録

- 2026-11-16 初版作成（反映者：Claude Code。委託元：KR-1B AI組織図／汐見 遼）。配布・カタログ保存・リポジトリ変更はしていない。
- 2026-12-06 外部との連携はイベント駆動を第一選択にする、を索引へ追加（反映案。2026-12-06 13:40 JST 若松さん指示。委託元：汐見 遼）。マージと配布は確認後。
