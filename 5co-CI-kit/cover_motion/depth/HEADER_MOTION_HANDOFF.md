# 本文ヘッダーの数字の帯（v3.17.0 試作・2026-11-05）

モーションディレクター仕様 rev4・バリアントB（速さ1.0倍・数字126個）。若松さん承認 2026-11-05 12:29 JST。

## 使い方
- Python: `html, n = ci_head.apply_header_motion(html)`（apply_cover_motion の後でも前でもよい・冪等）
- CLI: `python3 ci_head.py --apply-header-motion deck.html [-o out.html]`
- 帯を付けない本文ページ: `<section class="slide" data-hb="off" data-hb-reason="理由">`（目次・静的な資料など）
- **v3.18.1〜 必須**: 版スタンプ v3.17.0 以上のデッキは対象の本文ページに帯が必要（オプトインは廃止）。ビルダーの最後に apply_cover_motion と並べて呼ぶ。検品＝`header_band_check.py`（ci-gates「ヘッダーの帯」・HB_MISSING は落とす／理由の無い data-hb="off" は HB_REASON? 警告）

## 形
- 帯: 上0〜118px・全幅・端はぼかさず切る（edgeFade 0・overflow:hidden）。z-index 0、ヘッダー（.hdr / h2.title / .accent-bar / .corner）は z-index 1。
- 静かな範囲: タイトルと青い線の上（calm x .05 y .50 w .76 h .50）。5co ロゴの周りは楕円（95×58px @1036,66）で 0.35 に薄める。
- 帯のあるページだけヘッダーの余白を詰める: `.hdr` margin-top −30px・下0／`h2.title` 下0／`.accent-bar` 上5px・下16px。文字の大きさは不変（ロゴ34px・キッカー13px・タイトル27px）。
- 実測（A4横 1122.5×793.7px）: ロゴ行 30.5・タイトル 64.5〜105・青い線の下端 113.0・本文の開始 129.0（v3.16.0 は 176.0・202.0）。

## 動き
- エンジンは表紙と同じ `oracle-school-depth.min.js`（変更しない）。取り付けは `header_mount.js`（オプションだけ渡す）。
- 見えているページだけ動く。reduced-motion・印刷・`#static`／`html.ci-static` は t=6 の決まった静止画。

## v3.21.3 本文ヘッダーflex対応（2026-11-19）
`.hdr-row` 内の `.hdr-main`（キッカー＋タイトル＋補助行）と102pxの `.corner` を天地中央に置く。
ヘッダー帯の前面指定は `.hdr-row` にも適用。従来 `.hdr` の上側 -30px は外側の行へ移す。
アクセント線は行の外に残し、帯の下端測定は従来どおり。エンジンJSと `.cf-corner` は変更しない。
移行手順・余白解除・旧digest再注入は `SLIDE_DESIGN_GUIDELINES.md`「本文ヘッダーのロゴ中央揃え」を参照。
出典：若松さん決定 採用経由（2026-11-19 16:42 JST）。

## v3.21.5 提案：本文ロゴで一括停止・再生
本文右上のロゴをクリック、またはフォーカスして Enter／Space を押すと、全ページのOracleヘッダーを一括で停止／再生する。
印刷・prefers-reduced-motion: reduce・#static・html.ci-static では静止し、ボタンは disabled。印刷前に手動停止していれば印刷後も停止を保つ。
既存の svg.corner は取り付け時に一度だけ button.corner で包む。表紙の .cf-corner と ciBoid は対象外。
既存デッキへの反映は再ビルド、または埋め込んだヘッダーJSと対応CSSの更新が必要。
出典：若松さん 2026-12-04 t776u。v3.21.4（#1417）の次の版として提案、採番は榊さん判断。

用語一覧（言葉／意味／出典）
- Oracle／数字背景／5co-CI-kit/CI_KICKOFF.md
- 本文ヘッダー／本文上部の数字の帯と見出し／5co-CI-kit/cover_motion/depth/HEADER_MOTION_HANDOFF.md
- 一括停止・再生／本文ロゴで全ページの帯を操作／若松さん 2026-12-04 t776u
