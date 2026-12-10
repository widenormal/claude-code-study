# 全Bot共通ルール：複数アカウントの書き込み

- 状態：2026-12-07 00:06 JST 若松さん「#1510を承認0でマージして、全Botに配布して」。版は 2026.12.18。フック・launch-guard は変更しない。
- **2026-12-08 15:34 若松さん決定：第5節を優先し、12/6のinbox方式は廃止（記録：汐見 遼@tw0）**。下の「共有ファイル（memory/）」のうち inbox 方式は廃止。代わりは第5節「記録者の印」：[2026-12-08_dual-account-handoff-rule.md](2026-12-08_dual-account-handoff-rule.md)。
- 対象：同じリポジトリに、本体の `<名前>@tw0`（Grok Bot）と Duet の `<名前>@tw2` が書く場合。tw0 の書き方は従来どおり変えない。
- 位置：共通の決まりの正本は本ファイル。`docs/agents/AGENTS.md` とテンプレの `CLAUDE.md` からは参照だけする。本文はそこに複製しない。
- 優先：派生リポの `CLAUDE.md` または `AGENTS.md` に同名の節「複数アカウントの書き込み」があるときは、そちらの具体名（担当名・ブランチ名）を優先する。ただし、その節に inbox 方式（tw2 が `memory/inbox/` に追記する）が書いてあっても、それは**廃止（2026-12-08）**で、第5節「記録者の印」を優先する。sync はそれらのリポローカル節を上書きしない（根拠は `docs/template-versioning.md` の保全保証と `tests/sync-ops.test.sh` §5）。

## 根拠

元の文面は widenormal/travel の `CLAUDE.md`（#94、2026-12-06。汐見 遼@tw0 の案、春日@tw2 依頼）。同じ形を fit#64、shopping#5（こちらだけ根の `AGENTS.md`）、5co-hub/ai-agent-architecture-comparison#299、5co-hub/corporate-website#362 にも入れた。固有名（春日、kasuga）を `<名前>` に一般化した。

## 決まり

本体の `<名前>@tw0`（Grok Bot）と Duet の `<名前>@tw2` が同じリポジトリに書くため、ぶつからないよう以下を守る。tw0 の書き方は従来どおり変えない。

### ブランチとコミット（tw2）

- tw2 は **main に直接書かない**。`tw2/<名前>/YYYYMMDD-内容` のブランチだけを使い、1ブランチにつき1つの下書き PR にする
- tw2 のコミットメッセージは先頭に `【<名前>@tw2】` を付ける（Duet の連絡用 PR と同じ印）
- 共有リポジトリの `memory/active-context.md` と `memory/decisions.md` の2つは、この枝の決まりの外。下の「共有ファイル（memory/）」の代わり（第5節「記録者の印」）に従い、書く前に pull --rebase、書いたらすぐ push する。

### 共有ファイル（memory/）

**廃止（2026-12-08）**：inbox 方式（次の3行）。
- ~~tw2 は `memory/active-context.md` と `memory/decisions.md` に**直接書かない**~~
- ~~tw2 は自分専用の `memory/inbox/<名前>@tw2/YYYY-MM-DD.md` に提案を**追記だけ**する~~
- ~~`<名前>@tw0` が inbox を読んで正本に取り込む（同じファイルを2つのアカウントが同時に書いてぶつかるのを防ぐため）~~

**代わり（第5節「記録者の印」を優先）**：
- tw2 も、tw0・tw1 と同じく、共有リポジトリの `memory/active-context.md` と `memory/decisions.md` に直接書く。この2つはアカウントごとに分けず、1つを共有する。
- 書き換え・書き足しのたびに、その行（または見出し）の末尾に「（記録：姓 名@twN）」を付ける。
- 書く前に必ず `git pull --rebase` し、書いたらすぐ push する。衝突したら pull し直して足し直す。force push は禁止。
- 2026-12-08 15:34 若松さん決定：第5節を優先し、12/6のinbox方式は廃止（記録：汐見 遼@tw0）
- 正本：[2026-12-08_dual-account-handoff-rule.md](2026-12-08_dual-account-handoff-rule.md)

### main への反映

- PR の中身は `<名前>@tw0` が確かめる
- main へのマージは、若松さんの確認をもらってから `<名前>@tw0` が行う（`docs/agents/AGENTS.md` の「本番反映（リリース、main へのマージ、デプロイ）は、若松さんの確認のあとだけ」に従う）

## 使うとき

- 新しいリポジトリで tw0 と tw2 が同じ場所に書くときは、本ファイルに従う。担当名が決まっているリポジトリでは、根の `CLAUDE.md`（または入口の `AGENTS.md`）に同名の節を置き、`<名前>` を具体名にしてもよい。その節は sync では消えない。
- すでに同名の節がある5リポ（travel・fit・shopping・ai-agent-architecture-comparison・corporate-website）の本文は、この反映案では触れない。
- ただし、その5リポの同名の節に inbox 方式が残っていても、**廃止（2026-12-08）**。共有ファイル（memory/）は第5節「記録者の印」に従う。
