# CI スライド PDF 出力ルール（5co-CI-kit 正本）

**Status: APPROVED 2026-12-07 by 若松さん**（**PDF は個別に依頼があったときだけ作る**。HTML 最終ページの「PDFをダウンロード」ボタンと手元確認用 PDF も **PDF の依頼があったときだけ**付ける。取扱注意はボタンが無くても最終ページに残す。印刷ダイアログは使わない）
- 経緯: 2026-10-28 の承認（PDF は承認制＋最終ページにボタン常設）を、2026-12-07 15:58 JST の若松さん決定（チャット t790u「頼まれたときだけ」・12/4 の指示の再確認）で更新した。共有ドライブで社員が Claude Code から作るときも同じ。社員が自分でブラウザの印刷（⌘P →「PDFに保存」）をする案内は残す。

- 正本: 本ファイル（`5co-CI-kit/PDF_OUTPUT_RULE.md`）。実装＝`make_handout_pdf.py`／`pdf_save_button_snippet.html`（どちらも PDF 依頼時のみ使う。取扱注意だけ入れるときは `make_handout_pdf.py --notice-only`）。
- 適用対象: すべての CI HTML デッキ（CIスライドBot 制作分・社員が Claude Code で作る分）。

## 0. 早見表（2026-12-07〜）
| 依頼 | 作る物 | コマンド |
|---|---|---|
| PDF の依頼なし（既定） | HTML のみ。最終ページに取扱注意だけ（ボタン・`_手元確認用.pdf` なし） | `ci-finalize.sh <deck.html>`（フラグなし＝検査＋HTML）／取扱注意＝`make_handout_pdf.py --notice-only <deck.html>` |
| 手元確認用 PDF の依頼あり | 上記＋「上記に同意して」＋「PDFをダウンロード」ボタン＋`<stem>_手元確認用.pdf` | `make_handout_pdf.py <deck.html>` |
| 配布用 PDF の依頼（若松さん承認）あり | 検査済み PDF | `ci-finalize.sh <deck.html> --pdf` |

## 1. 既定 = HTML のみ
- `*.ci-options.json`（および `.ci-options.json`）は `"pdf": false`。
  - 例: `ci_options.py write <deck.html> --interactive --no-pdf --no-pptx`
- 仕上げは `ci-finalize.sh <deck.html>`（フラグなしの既定＝検査＋HTML。PDF・PPTX は作らない）。明示したいときは `--no-pdf`。
- 最終ページには取扱注意だけを置く（下記 §3b）。「PDFをダウンロード」ボタンと `_手元確認用.pdf` は作らない（§3）。
- `interactive: true` の既定は**変えない**。pptx はデッキごとの決定のまま。
- ※ `ci_options.py` は未知キーを拒否するため、JSON に注記キーは足さない。
- 目視確認は HTML（ブラウザ表示またはスクリーンショット）で行う。PDF が無いのに PDF を作って目視しない。

## 2. PDF を作るのは依頼があったときだけ（配布用は若松さんが明示承認したときだけ）
- 2026-12-07 決定：すべての CI スライド作成依頼で、PDF は**個別に依頼があったときだけ**作る（12/4 の指示の再確認）。依頼文に PDF の指定が無ければ作らない。
- 対象: メール送付・社外/社内配布など、配布品質 PDF が要るとき。
- 承認があったら、そのデッキだけ `"pdf": true` にして `ci-finalize.sh --pdf` を回す（フォント埋め込み・#static 最終状態）。
- 承認の記録（いつ・誰に・どの用途）をデッキのフォルダのメモに1行残す。

## 3. HTML 最終ページに「PDFをダウンロード」ボタン（v3・2026-10-28 若松さん確定／2026-12-07 PDF 依頼時のみに更新）
- **ボタンと手元確認用 PDF（`<stem>_手元確認用.pdf` の生成と HTML への埋め込み）は、PDF の依頼があったときだけ付ける**（2026-12-07 若松さん決定）。依頼が無いデッキには `make_handout_pdf.py`（引数なしのフル生成）を回さない。取扱注意だけ入れるときは `make_handout_pdf.py --notice-only <deck.html>`（PDF 生成・base64 埋め込み・ボタンなし）。
- 以下はボタンを付けるとき（PDF 依頼時）の規定。
- 最後の本文／クロージング（出典）ページの section 内、**取扱注意アンバーの直下・中央**に置く（`.ci-agree-stack`：アンバー → 「上記に同意して」+「PDFをダウンロード」）。スタック全体 `bottom:48px`（フッター版スタックと ≥16px）。ボタンは 1.5×（font 18px / padding 6px 21px / dot 10.5px）。
- **押すとブラウザのダウンロードが始まる。`window.print()`（印刷ダイアログ）は使わない**（若松さん：印刷ダイアログ不可）。
  - 中身 = 手元確認用 PDF `<stem>_手元確認用.pdf`（Chrome ヘッドレスで #static を印刷したもの・デッキと同じフォルダ）。
  - その PDF を HTML 内に base64 で埋め込み（`<script type="application/pdf;base64" id="ci-handout-pdf">`）、クリックで Blob → `a.download`。
    file:// で開いても、HTML 単体で渡しても動く。埋め込みが無いときは `<a href=隣のPDF download>` にフォールバック。
  - HTML のサイズは PDF 分（約 +2.7MB）増える。
- 作り方は手で貼らず `python3 5co-CI-kit/make_handout_pdf.py <deck.html>`（BLOCK/STYLE/SCRIPT 差し替え → PDF 生成 → 埋め込みを一括）。スクリプトを引数なしのフル生成で明示実行した＝PDF の依頼ありとみなす。
  **ボタンを付けたデッキを直したら必ず再実行**（PDF と HTML の中身をそろえる）。
- 印刷ダイアログ禁止（`window.print()` を使わない）は、ボタンを付けるときのルール。社員が自分で ⌘P →「PDFに保存」する案内は禁止しない。
- 色は CI 正典トークンのみ（`--ink` / `--crystal` / `--crystal-25` / `--ink-14` / `--ink-60`）。目立たせない丸ボタン。
- 部品: `5co-CI-kit/pdf_save_button_snippet.html`（v7）、生成: `5co-CI-kit/make_handout_pdf.py`。
- ヘッダー・フッター・グリッドは触らない。追加後に `ci-gates.sh` を回し、追加前と結果が同じことを確かめる。

## 3b. ボタン左の説明文と取扱注意（若松さん確定・2026-10-28／2026-12-07 ボタン無しでも取扱注意を残すに更新）
- **取扱注意はボタンが無くても残す**（2026-12-07）。理由：取扱注意は資料そのものの機密（複数社の機密保持契約の対象・社外秘・許可なき転送・再配布・数値の抽出転載の禁止・漏洩時の請求・是正・使用後のシュレッダー）を伝えるもので、PDF の有無に依存しない。HTML だけ渡すときこそ画面上の注意が要る。
  - ボタンが無いとき：最終ページ**中央下部**に取扱注意アンバーだけを置く（`.ci-agree-stack` の中は `.ci-conf-block` だけ。`.ci-pdf-save-row`／`.ci-pdf-save-wrap` は置かない）。画面にも印刷にも残す。文言は下記の確定文のまま。
  - 入れ方：`python3 5co-CI-kit/make_handout_pdf.py --notice-only <deck.html>`。`ci-finalize.sh` の既定は取扱注意を自動で足さない（既存 HTML を黙って変えないため）。
- ボタンの**左**に説明文（画面だけ・PDF には出さない。**ボタンがあるときだけ**）:
  「上記に同意して」（ボタンラベルは「PDFをダウンロード」のまま。旧・手元確認用／メール送付用の長文キャプションは使わない）。「上記に同意して」＋「PDFをダウンロード」は手元確認用 PDF を渡す行為への同意なので、PDF の依頼が無いときは付けない。
- 取扱注意はボタン行の**上**（ボタンがあるとき）。画面にも、PDF を作ったときはその最終ページにも残す。2行:
  「[取扱注意] 複数社の機密保持契約の対象・社外秘。許可なき転送・再配布・数値の抽出転載を禁じます。
   漏洩時は契約違反として請求・是正の対象になり得ます。使用後は必ずシュレッダーにかけてください。」
  - 必須要素: 複数社の機密保持契約／社外秘・許可なき転送・再配布・数値の抽出転載の禁止・漏洩時は契約違反として請求・是正の対象・必ずシュレッダー。
  - 使わない言葉: 「訴訟」「刑事」、ベンダー名。「推奨」「など」の弱い表現にしない。これ以上長くしない。
- 印刷 CSS: `@media print { .ci-pdf-save-row{display:none} .ci-conf-note{color:var(--ink)} }`

## 4. 2つの PDF の違い
| | ボタン（手元確認用 PDF をダウンロード） | 承認済み finalize |
|---|---|---|
| 用途 | 手元確認・ちょっと渡す | メール送付・配布 |
| いつ | **PDF の依頼があったときだけ**（2026-12-07） | 若松さん承認後のみ |
| 作り方 | `make_handout_pdf.py` で事前生成 → ボタンでダウンロード | `ci-finalize.sh --pdf`（若松さん承認後のみ） |
| 品質 | Chrome ヘッドレス出力（フォント埋め込み・ゲート未通過でも作る＝確認用） | フォント埋め込み・検査済み |

## 実装記録
- 2026-12-07 JST（提案版 v3.21.6・採番は榊さん判断）: 若松さん決定 2026-12-07 15:58（t790u「頼まれたときだけ」）に合わせ、ボタンと `_手元確認用.pdf` を PDF 依頼時のみに変更。取扱注意はボタン無しでも最終ページ中央下部に残す。`make_handout_pdf.py --notice-only` を追加（取扱注意だけ・PDF 生成／埋め込み／ボタンなし）。`ci-finalize.sh` の既定（PDF・PPTX なし）は不変。10/28 の記録は下に残す。
- 2026-10-28 15:20 JST: v7。取扱注意の**下**に「上記に同意して」+PDFを**中央**配置（`.ci-agree-stack`）。ボタン 1.5×（18px / 6×21 / dot 10.5）。pad:320 / stack bottom:48 / gap:16。digest フッター左ボタン CSS は非干渉。
- 2026-10-28 15:10 JST: v6。キャプション「上記に同意して」。conf bottom:48 / pdf:175 / pad:232。フッター版スタックとアンバーの衝突解消（≥16px）。
- 2026-10-28 14:45 JST: v5 重なり修正。SCREEN で padding-bottom:196px、PDF wrap bottom:152px（アンバー上≥12px）。near_miss(ci-conf×ci-pdf)解消。
- 2026-10-28: Amazon全体補正 要因グループ図解 CI（本番・digest_trial）の p18（出典ページ・21/21 枚目）に追加。options は pdf:false に変更。
- 2026-10-28: 同 p18 に説明文（ボタン左）と印刷時の機密注意（印刷に残す）を追加（snippet v2）。
- 2026-10-28 14:10 JST: v3 に変更（若松さん確定）。ボタン＝手元確認用 PDF のダウンロード（Blob・埋め込み）、window.print() 廃止。取扱注意を2行版（転送・再配布・抽出転載禁止／漏洩時は請求・是正の対象）に。本番・digest_trial の両方に適用、`*_手元確認用.pdf` を生成。

## 取扱注意ブロック（2026-10-28 確定）

- 最終ページ**中央下部**に**1ブロック**で置く（右下の小さくない）。
- 文言は確定文のまま2行。色は**アンバー**（`--insight` / `--insight-bg` / `--insight-ink`）。
- PDFダウンロードボタン行とは分離。印刷時も取扱注意は残す。
- **ボタンが無いとき（PDF の依頼なし・2026-12-07〜）も、このブロックだけを置く**（`make_handout_pdf.py --notice-only`）。上から 取扱注意アンバー → 空き → フッター版スタック。
- 配置（v7・取扱注意の下に同意+PDF中央・ボタン1.5×）: 上から 取扱注意アンバー → 「上記に同意して」+PDF行（中央） → 空き → フッター版スタック。`.ci-agree-stack{bottom:48px; gap:16px}`；`section.slide:has(> .ci-agree-stack){padding-bottom:320px}` を**画面でも**適用。印刷時は PDF行非表示・pad 180px。
- 取扱注意だけのとき（`.ci-agree-stack.ci-notice-only`）は画面でも pad 180px（ボタン行が無いぶん詰める・印刷と同じ）。

## 用語一覧
| 言葉 | 意味 | 出典 |
|---|---|---|
| 手元確認用 PDF | `make_handout_pdf.py` が Chrome ヘッドレスで作る `<stem>_手元確認用.pdf`。正式な配布用ではない | 本ファイル §3・§4 |
| 取扱注意（アンバー） | 最終ページ中央下部の機密注意ブロック（`.ci-conf-block`）。確定文2行 | 本ファイル §3b・「取扱注意ブロック」 |
| `--notice-only` | `make_handout_pdf.py` の指定。取扱注意だけを置き、PDF 生成・埋め込み・ボタンをしない | 本ファイル §3・§3b（v3.21.6 提案） |
| 既定（ci-finalize.sh） | フラグも `<デッキ名>.ci-options.json` も無いときの動き＝検査＋HTML（PDF・PPTX なし） | `ci-finalize.sh` 先頭コメント・`V3.2_FORMAT.md`「出力オプション」 |
| `#static` | URL 末尾に付けると、動く資料を組み上がった最終状態で表示する。検査・PDF 印刷はこの状態を使う | `V3.2_FORMAT.md`「静止状態」 |
| `a.download` / Blob | ブラウザでファイルをダウンロードさせる仕組み（`<a download>` 属性／データの塊を表す Blob） | MDN https://developer.mozilla.org/ja/docs/Web/HTML/Element/a ・ https://developer.mozilla.org/ja/docs/Web/API/Blob |
| `window.print()` | ブラウザの印刷ダイアログを開く関数。ボタン経路では使わない | MDN https://developer.mozilla.org/ja/docs/Web/API/Window/print |
