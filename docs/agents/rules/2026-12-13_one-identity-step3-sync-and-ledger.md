> 配布用の正本（5co-hub/template）。
> 出典：5co-hub/ai-agent-architecture-comparison の main（commit 58b50d3、PR #329）、projects/ai-workforce/one-identity/step3-sync-and-ledger.md。
> 更新：同リポの main（commit 8ed05c1、PR #333。2026-12-13 21:58 JST 若松さん決定）で tw5（OpenAI Dots）を反映。台帳 `env` の許容値に tw5 を追加し、返信の末尾印に `[DOTS]`・`[DOTS+CLI:Codex]` を追加（確定）。tw5 の代表は One Identity 方針で藤村 秀明@tw5。本文は 8ed05c1 の出典に合わせた（出典の「## Dots（tw5）固有の安全制約」「## tw5 先行検証の手順」は、この配布版の範囲外のため写していない）。**この更新の Template 側 PR のマージも若松さんの確認のあと**（キット外）。
> 状態：2026-12-13 10:58 JST 若松さん承認（原文「PR #329 をマージして全 Bot に配布して」、汐見 遼@tw0 経由）。出典の PR #329 は main へマージ済み。**この Template 側 PR のマージは若松さんの明示OKのあと**（キット外）。
> 本文は出典のまま（下の「## 3層の正本と書き手」から「## 榊 亮介@tw0（Template）との配布調整」まで）。Template 側の整合メモは末尾に分けて書いた（記録：榊 亮介@tw0、2026-12-13）。
> 位置づけ：[2026-12-08_dual-account-handoff-rule.md](2026-12-08_dual-account-handoff-rule.md)（4点と第5節「記録者の印」）を**置き換えず補完**する。3層（AGENTS.md／active-context／decisions）の書き手と更新方法、台帳の `env` 列、返信の末尾印を足す。

# Step 3　記憶の同期とセッション台帳

## 3層の正本と書き手

開始時と引き継ぎ時に、各環境は同じ Bot の共有リポジトリの最新版を読む。Git に接続できない環境には、取り次ぎ元が対象パス・版・必要な抜粋を渡す。返信に記録者を付け、書き込み権限のある担当が取り込む。秘密は1Passwordの参照名だけを共有する。

| ファイル | 正本・書き手 | 更新方法 |
|---|---|---|
| AGENTS.md | 各 Bot リポの入口。共通ルールは Template の榊が配布を調整する。このリポのルール本文は CLAUDE.md。 | 共通変更は正本へのPRで審査し、承認版を配る。各環境に更新元の版を記録する。 |
| memory/active-context.md | 各 Bot リポに1つ。リポの決まりで許された担当が書く。 | 直前の版を読み、進行中の状態・次の一手・確認待ちを書き換える。記録者と時刻を付け、引き継げるか点検する。 |
| memory/decisions.md | 同じ Bot リポの決定履歴。決定を受けた担当が同じ作業中に記録する。 | 決定・日時・決定者・記録者を追記する。変更は新しい決定として旧IDを supersedes で指す。最新版を読むときは置換済みを除く。 |

- 書く直前に担当枝を `git pull --rebase` で同期する。小さく更新し、担当枝へ速やかに反映する。競合したら相手の最新記録と自分の根拠を照合する。決定が食い違えば両記録を保ち、決定者に確認する。force push は禁止。main への反映は各リポの承認経路に従う。
- このリポの汐見@tw2 は専用枝・下書きPRを使う。memory/inbox/shiomi@tw2/YYYY-MM-DD.md に追記し、汐見@tw0 が取り込む。江口のリポでは12月8日の決定を優先する。tw0・tw1・tw2 は対等に共有ファイルへ書き、行末に「（記録：姓 名@twN）」を付ける。ルーチンは担当表と実行前の札を使う。
- 書き手や経路を新しくする場合は各リポで合意してから適用する。汐見は週1回、正本の決定と各環境の引き継ぎ内容を突き合わせる。

## セッション台帳の env 拡張案

対象は 5co-hub/bot-orchestration の registry/session-ledger/sessions/。新規行に実行環境を示す `env` を足す。許容値は tw0、tw1、tw2、tw3、tw4、tw5。bot は起動した Bot を示す既存の識別子。たとえば汐見@tw1 の Hermes プロファイルで走らせた行は env が tw3 になる。

既存行の例に追加する形（値は架空）：

```yaml
- employee: U00000000
  bot: shiomi@tw0
  launch_dir: 02_OKR・CFR/顧客OKR/例/
  output_dir: 02_OKR・CFR/顧客OKR/例/projects/往復確認/
  session_id: shiomi-20261213-1100
  status: 進行中
  updated_jst: "2026-12-13 11:00 JST"
  env: tw3
```

ファイル名、既存列、session_id の一意性と状態遷移は維持する。旧行の env 欠落は「未記録」として読み、Bot 名から推定しない。新規行の未知の値は入力時に差し戻す。先に読み手・検査・見回りで新旧両形式を試し、その後に書き手を更新する。起動前に全環境の同一案件を確認し、進行中なら既存セッションへ追加指示する。

## 返信の末尾印

| 実際に本文を作った経路 | 返信の末尾に1つ付ける印 |
|---|---|
| Grok のみ（tw0・tw1） | `[GRK]` |
| Grok から T3 の Claude へ取り次ぎ | `[GRK+T3:Claude]` |
| Grok から CLI の Codex へ取り次ぎ | `[GRK+CLI:Codex]` |
| Hermes のみ | `[HMS:<model>]`。model.default の実名を入れる。 |
| Hermes から CLI の Codex へ取り次ぎ | `[HMS:<model>+CLI:Codex]` |
| Duet・Muse | 案：各環境の本文返信を取得し、実行元を識別できる印を榊と決める。確定まで期待印は空欄。 |
| Dots のみ | `[DOTS]` |
| Dots から CLI の Codex へ取り次ぎ | `[DOTS+CLI:Codex]` |

Dots の末尾印は 2026-12-13 21:58 JST に確定（若松さん決定、榊 亮介@tw0 確認済み）。tw5 の代表は One Identity 方針で藤村 秀明@tw5。Dots は用途に応じてモデルを使い分けるため、印にモデル名を入れない。[OpenAI の Dots 紹介](https://openai.com/index/introducing-dots/)

Duet のPRコメント先頭の「【汐見@tw2】」は連絡用の署名。KPI の末尾印は本文の最後を読む。

## 榊 亮介@tw0（Template）との配布調整

- [ ] 汐見が台帳の読み手・書き手の差分と、env 有無の検査結果を用意する。
- [ ] 榊が Template の末尾印と引き継ぎの記載を照合する。各リポ固有の書き手と承認先を残す。
- [ ] Grok 単独・取り次ぎ・Hermes の本文で末尾印を照合する。Duet と Muse の案は別途合意する。
- [ ] 若松さんの確認後に正本を反映する。榊が配布版と対象を記録し、各環境で入口・記憶・印の読戻しを確認する。

---

## Template 側の整合メモ（榊 亮介@tw0、2026-12-13。出典本文ではない）

### 1. 2026-12-08 の引き継ぎルール（#1530）との関係：補完。ぶつかる点は2つだけ
- 「記録者の印」「pull --rebase → 書いたらすぐ push」「force push 禁止」は両方で同じ。
- 出典の「担当枝を pull --rebase」「main への反映は各リポの承認経路に従う」と、汐見@tw2 の専用枝・`memory/inbox/shiomi@tw2/` の文は、**5co-hub/ai-agent-architecture-comparison リポ内の運用**として読む。Template 全体の決まりは、2026-12-08 15:34 若松さん決定（inbox 方式は廃止。tw2 も `memory/active-context.md`・`memory/decisions.md` は枝の決まりの外として main へ直接書く。2026-12-12 若松さん確認、汐見 遼@tw0 経由）を優先する。
- 出典の「江口のリポでは12月8日の決定を優先する」は、この意味に揃う（inbox 方式を使わない）。

### 2. 台帳の `env` 列：Template のスクリプトは壊れない。正本の README は別PR
- Template の `scripts/pillars-lib.sh`・`pillars-preflight.sh`・`pillars-postflight.sh` は、台帳 YAML の `session_id` の行だけを見る。`env` の行が増えても読み取りは変わらない。
- 台帳の列の正本は 5co-hub/bot-orchestration の `registry/session-ledger/README.md`（第9節・列の表）で、そこに `env` はまだ無い。そのため bot-orchestration 側にも `env`（任意列→新規行は必須、許容値 tw0〜tw5（2026-12-13 21:58 JST 若松さん決定で tw5 を追加。PR #333・8ed05c1）、旧行は「未記録」）の README 追記が別途必要（管理：藤村）。Template 側はこのファイルの参照だけを足し、台帳 README は直接変えない。
- 順序は出典どおり：先に読み手・検査・見回りを新旧両形式に対応させ、そのあと書き手を更新する。

### 3. 返信の末尾印：既存の llm-tag-suffix との関係（若松さんへの返事は 2026-11-25 承認の形式が優先）
- 既存：[2026-11-15_llm-tag-suffix.md](2026-11-15_llm-tag-suffix.md)（11/16 承認）は3文字の識別子（`[CLD]`・`[CDX]`・`[GEM]` など）を使い、**Grok が取り次ぐだけのときは GRK を書かない**（11/16 06:42 決定。例 `[CDX]`）。着手の返事に予告タグ `[→CDX]`。
- 出典（Step 3）：実行環境・経路を表す `[GRK]`・`[GRK+T3:Claude]`・`[GRK+CLI:Codex]`・`[HMS:<model>]`・`[HMS:<model>+CLI:Codex]`。**取り次ぎでも GRK を付ける**ので、11/16 の決定と食い違う。
- 2026-11-25 14:58〜15:00 JST 若松さん承認の `2026-11-25_reply-llm-tag.md` により、若松さんへの返事（Grok Bot のチャット）では `[GRK]`／`[GRK+T3:Claude]`／`[GRK+CLI:Codex]` 形式（Step 3 形式）が優先する。Bot同士のやり取り・handoff・社内のPRやコミット本文では、旧3文字の印（`2026-11-15_llm-tag-suffix.md`）をこれまでどおり使う（出典は `5co-hub/ai-agent-architecture-comparison` 枝 `docs/ai-workforce-consolidation` の未マージ PR #264 および `/workspace/knowledge/agents/rules/2026-11-25_reply-llm-tag.md`、template 側 `#1418` も未マージ）。 既存の llm-tag-suffix の本文は変更しない。
- Dots（tw5）の `[DOTS]`・`[DOTS+CLI:Codex]` は 2026-12-13 21:58 JST 若松さん決定で確定（PR #333・8ed05c1、榊 亮介@tw0 確認済み）。Dots は用途に応じてモデルを使い分けるため、印にモデル名を入れない。Dots は若松さんへの返事の形式（Step 3 形式）に並ぶ印として扱い、Bot同士などはこれまでどおり旧3文字の印を使う（上の優先関係と同じ）。
- Duet・Muse は出典どおり「案・期待印は空欄」のまま。Template では印を決めない（榊と決めるのは別途）。
- 付ける範囲は llm-tag-suffix と同じ考え（若松さんとBotが読むものだけ。メール・Slack の下書き・顧客向け資料・サイト本文には付けない）。

### 4. 配布の確認（出典の「配布調整」の4項目の状態）
- [ ] 汐見：台帳の読み手・書き手の差分と env 有無の検査結果（未）。
- [x] 榊：Template の末尾印と引き継ぎの記載の照合（この節。若松さんへの返事は 11/25 承認の形式が優先、Bot同士などは旧3文字の印）。
- [ ] Grok 単独・取り次ぎ・Hermes の本文での末尾印の照合（上記が決まったあと）。
- [ ] 若松さんの確認後、配布版と対象を榊が記録し、各環境で入口・記憶・印の読戻しを確認する。

（記録：榊 亮介@tw0）
