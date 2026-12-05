# 決定履歴の書き方

`memory/decisions.md` の書式の正本。読む順番は [記憶3層の読み方](2026-11-16_context-layer1-common.md) を参照する。

- 決定には識別子 `DEC-YYYYMMDD-NNN`（決定日と同日内の連番）と日時 `decided_at`（`YYYY-MM-DD HH:MM JST`）を付ける。
- 古い決定は消さず、本文も直さない。
- 置き換えるときは新しい決定の行を足し、古い決定に `superseded_by: DEC-YYYYMMDD-NNN`（新しい決定の識別子）を付ける。

既存の `memory/decisions.md` は同期で上書きしない。
