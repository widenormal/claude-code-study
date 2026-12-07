#!/usr/bin/env python3
"""手元確認用 PDF（ダウンロードボタン用）を作り、HTML に埋め込む。ci-pdf-save-btn v7（取扱注意の下に同意+PDF中央・ボタン1.5×・agree-stack bottom:48・pad:320・2026-10-28）

**PDF の依頼があったときだけ使う**（2026-12-07 若松さん決定「頼まれたときだけ」・PDF_OUTPUT_RULE.md §3）。
依頼が無いデッキでは引数なしのフル生成を回さない。取扱注意だけ入れるときは --notice-only。

使い方:
  python3 5co-CI-kit/make_handout_pdf.py <deck.html> [...]                 # PDF 依頼時：ボタン＋手元確認用 PDF＋埋め込み
  python3 5co-CI-kit/make_handout_pdf.py --notice-only <deck.html> [...]   # 依頼なし：取扱注意だけ（PDF・埋め込み・ボタンなし）

フル生成（引数なし＝明示実行した＝PDF の依頼ありとみなす・従来どおり）:
 1) 最終ページの BLOCK / STYLE / SCRIPT を v3 に差し替え（window.print() は使わない）
 2) Chrome ヘッドレスで #static を印刷→ <stem>_手元確認用.pdf（同じフォルダ）
 3) その PDF を base64 で HTML に埋め込み、ボタンは Blob ダウンロード（file:// でもメール添付でも動く）
    埋め込みが無い／失敗時は <a href=隣のPDF download> にフォールバック。
--notice-only（v3.21.6 提案）:
 最終ページ中央下部に取扱注意アンバーだけを置く（.ci-agree-stack.ci-notice-only の中は .ci-conf-block だけ）。
 「上記に同意して」・「PDFをダウンロード」・ダウンロード用 SCRIPT・base64 埋め込みは入れない（既にあれば外す）。
 Chrome を起動しない・PDF を作らない。隣に古い _手元確認用.pdf があっても消さない（警告だけ出す）。
共通: 既存のブロックが無ければ最後の </section> の直前に、STYLE が無ければ </head> の直前に差し込む。
※ これはメール送付用の正式 PDF ではない（正式版は承認後 ci-finalize.sh --pdf）。"""
import base64, os, re, subprocess, sys, urllib.parse

CONF_L1 = "複数社の機密保持契約の対象・社外秘。許可なき転送・再配布・数値の抽出転載を禁じます。"
CONF_L2 = "漏洩時は契約違反として請求・是正の対象になり得ます。使用後は必ずシュレッダーにかけてください。"
CAP = "上記に同意して"

def conf_block():
    return ('<aside class="ci-conf-block" role="note" aria-label="取扱注意">'
            '<span class="ci-conf-k">取扱注意</span>'
            f'<p class="ci-conf-body">{CONF_L1}<br>{CONF_L2}</p></aside>')


def notice_block():
    """PDF の依頼が無いとき：取扱注意アンバーだけ（ボタン行は置かない）。"""
    return f'<div class="ci-agree-stack ci-notice-only">{conf_block()}</div>'


def block(pdfname):
    conf = conf_block()
    pdf = ('<div class="ci-pdf-save-wrap"><div class="ci-pdf-save-row">'
           f'<span class="ci-pdf-save-cap">{CAP}</span>'
           f'<a class="ci-pdf-save" href="{urllib.parse.quote(pdfname)}" download="{pdfname}" data-ci-pdf-save '
           'aria-label="手元確認用PDFをダウンロード" title="手元確認用PDF（正式版ではありません）をダウンロードします">PDFをダウンロード</a></div></div>')
    return f'<div class="ci-agree-stack">{conf}{pdf}</div>'



STYLE = """<style id="ci-pdf-save-btn-css">
/* ci-pdf-save-btn v7 — 取扱注意の下に同意キャプションとPDFボタン（中央）；ボタン1.5×；footer空き≥16px（2026-10-28） */
:root{ --insight:#f6b44a; --insight-ink:#5a3500; --insight-line:#d97706; --insight-bg:#fdeacb; }
/* 画面でも底を確保：agree-stack（アンバー+PDF行）全体ぶん */
section.slide:has(> .ci-agree-stack){padding-bottom:320px;}
/* 取扱注意だけ（PDF 依頼なし・--notice-only・v3.21.6 提案）：ボタン行が無いぶん底を詰める（印刷と同じ 180px） */
section.slide:has(> .ci-agree-stack.ci-notice-only){padding-bottom:180px;}
.ci-agree-stack{
  position:absolute; left:50%; bottom:48px; transform:translateX(-50%); z-index:5;
  width:min(860px, calc(100% - 72px)); box-sizing:border-box;
  display:flex; flex-direction:column; align-items:center; gap:16px;
}
.ci-conf-block{
  position:relative; left:auto; bottom:auto; transform:none; z-index:auto;
  width:100%; box-sizing:border-box;
  display:flex; flex-direction:column; align-items:center; gap:6px;
  padding:8px 20px 8px;
  background:var(--insight-bg); border:2.5px solid var(--insight); border-radius:10px;
  text-align:center; color:var(--insight-ink);
  box-shadow:0 0 0 4px rgba(246,180,74,.18);
}
.ci-conf-block .ci-conf-k{
  display:inline-block; margin:0; padding:3px 14px;
  background:var(--insight); color:var(--insight-ink);
  border:1px solid var(--insight-line); border-radius:4px;
  font-family:var(--sans-ja, inherit); font-size:13px; font-weight:700;
  letter-spacing:.14em;
}
.ci-conf-block .ci-conf-body{
  margin:0; font-family:var(--serif-ja, inherit); font-size:13.5px; line-height:1.55;
  font-weight:600; color:var(--insight-ink); text-align:center; max-width:52em;
}
/* PDF行＝アンバー直下・中央（1.5× pill: 12→18 / 4 14→6 21 / dot 7→10.5） */
.ci-pdf-save-wrap{position:relative; right:auto; bottom:auto; left:auto; z-index:auto;
  display:flex; justify-content:center; width:100%;}
.ci-pdf-save-row{display:flex; align-items:center; gap:16px;}
.ci-pdf-save-cap{font-family:var(--serif-ja); font-size:14px; line-height:1.4; color:var(--ink-60); white-space:nowrap;}
.ci-pdf-save{display:inline-flex; align-items:center; gap:.4em; text-decoration:none;
  border:1px solid var(--ink-14); background:var(--white); color:var(--ink);
  border-radius:999px; padding:6px 21px; font-size:18px; line-height:1.4;
  font-family:var(--sans-ja, inherit); letter-spacing:.04em; cursor:pointer; white-space:nowrap;
  transition:border-color .15s, background .15s;}
.ci-pdf-save::before{content:""; width:10.5px; height:10.5px; border-radius:50%; background:var(--crystal);}
.ci-pdf-save:hover,.ci-pdf-save:focus-visible{border-color:var(--ink); background:var(--crystal-25); outline:none;}
.slide.dark .ci-pdf-save{background:transparent; color:var(--crystal); border-color:rgba(195,215,238,.45);}
.slide.dark .ci-pdf-save-cap{color:rgba(195,215,238,.75);}
@media print{
  .ci-pdf-save-row{display:none !important;}
  .ci-agree-stack{gap:0;}
  section.slide:has(> .ci-agree-stack){padding-bottom:180px;}
  .ci-conf-block{box-shadow:none; -webkit-print-color-adjust:exact; print-color-adjust:exact;}
}
</style>"""


SCRIPT = """<script>
/* ci-pdf-save-btn v3: 印刷ダイアログは開かない。埋め込みの手元確認用PDFを Blob にしてブラウザのダウンロードを開始。
   埋め込みが無いときは <a download>（隣の PDF）にそのまま任せる。 */
(function(){
  document.addEventListener("click", function(e){
    var a = e.target && e.target.closest && e.target.closest("[data-ci-pdf-save]");
    if (!a) return;
    var src = document.getElementById("ci-handout-pdf");
    if (!src || !window.Blob || !window.URL) return;
    try {
      var b64 = src.textContent.replace(/\\s+/g, ""), bin = atob(b64), n = bin.length, u8 = new Uint8Array(n);
      for (var i = 0; i < n; i++) u8[i] = bin.charCodeAt(i);
      var url = URL.createObjectURL(new Blob([u8], {type: "application/pdf"}));
      var t = document.createElement("a");
      t.href = url; t.download = src.getAttribute("data-name") || a.getAttribute("download") || "handout.pdf";
      t.style.display = "none"; document.body.appendChild(t);
      e.preventDefault(); e.stopPropagation();
      t.click();
      setTimeout(function(){ URL.revokeObjectURL(url); t.remove(); }, 4000);
    } catch (err) { /* 失敗時は <a download> の既定動作 */ }
  }, true);
})();
</script>"""

PRINT_CSS = ('<style id="ci-finalize-print">@media print{@page{size:297mm 210mm;margin:0} .slide{page-break-after:always;'
             'break-after:page;box-shadow:none!important;margin:0!important} .slide:last-child{page-break-after:auto}}</style>')

def chrome_pdf(html_path, pdf_path):
    d = os.path.dirname(os.path.abspath(html_path)); stem = os.path.basename(html_path)[:-5]
    inj = os.path.join(d, f".ci-handout.{stem}.html")
    s = open(html_path, encoding="utf-8").read()
    s = re.sub(r'<script type="application/pdf;base64" id="ci-handout-pdf".*?</script>', "", s, flags=re.S)
    s = s.replace("</head>", PRINT_CSS + "</head>", 1)
    open(inj, "w", encoding="utf-8").write(s)
    try:
        url = "file://" + urllib.parse.quote(inj) + "#static"
        subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                        "--virtual-time-budget=8000", f"--print-to-pdf={pdf_path}", url],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    finally:
        os.remove(inj)
    assert os.path.getsize(pdf_path) > 10000, pdf_path

STACK_RE = re.compile(r'<div class="ci-agree-stack(?: ci-notice-only)?">')
DIV_TAG_RE = re.compile(r'<(/?)div\b[^>]*>', re.I)
# STYLE（＋ボタン用 SCRIPT）: id付き（現行）・旧コメント付き・notice-only（SCRIPT なし）のどれでも1つ差し替える
ASSETS_RE = re.compile(
    r'(?:<!-- ci-pdf-save-btn v\d+[^>]*-->\s*)?<style(?: id="ci-pdf-save-btn-css")?>\s*/\* ci-pdf-save-btn v\d+.*?</style>'
    r'(?:\s*<script>\s*/\* ci-pdf-save-btn v3:.*?</script>)?', re.S)
EMBED_RE = re.compile(r'<script type="application/pdf;base64" id="ci-handout-pdf".*?</script>\n?', re.S)


def div_end(s, start):
    """s[start:] が <div で始まるとき、対応する </div> の直後の位置を返す（入れ子を数える）。
    旧実装の正規表現 `.*?</div>\\s*</div>` は agree-stack の外側の </div> を取り残し、
    再実行のたびに </div> が1つずつ余っていた（v3.21.6 提案で修正）。"""
    depth = 0
    for m in DIV_TAG_RE.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError("agree-stack の閉じタグが見つかりません")


def replace_stack(s, new):
    """最終ページのブロックを new に差し替える。無ければ最後の </section> の直前に差し込む。"""
    m = STACK_RE.search(s)
    if m:
        return s[:m.start()] + new + s[div_end(s, m.start()):], 1
    # 旧形式：conf+pdf-wrap / pdf-only
    s2, n = re.subn(
        r'(?:<aside class="ci-conf-block"[^>]*>.*?</aside>\s*)?<div class="ci-pdf-save-wrap">.*?</div></div>',
        lambda _m: new, s, count=1, flags=re.S)
    if n:
        return s2, 1
    # 旧形式：取扱注意だけ（aside 単独）
    s2, n = re.subn(r'<aside class="ci-conf-block"[^>]*>.*?</aside>', lambda _m: new, s, count=1, flags=re.S)
    if n:
        return s2, 1
    i = s.rfind("</section>")
    if i < 0:
        return s, 0
    return s[:i] + new + "\n" + s[i:], 1


def replace_assets(s, assets):
    """STYLE（＋SCRIPT）を差し替える。無ければ </head> の直前に差し込む（</head> は単独行のまま）。"""
    s, n = ASSETS_RE.subn(lambda _m: assets, s, count=1)
    if n:
        return s, 1
    if "</head>" in s:
        return s.replace("</head>", assets + "\n</head>", 1), 1
    return s, 0


def process_notice_only(path):
    """PDF の依頼が無いとき：取扱注意だけを置く（PDF 生成・base64 埋め込み・ボタンなし）。"""
    d = os.path.dirname(os.path.abspath(path)); stem = os.path.basename(path)[:-5]
    s = open(path, encoding="utf-8").read()
    s, n1 = replace_stack(s, notice_block())
    s, n2 = replace_assets(s, "<!-- ci-pdf-save-btn v7 notice-only -->\n" + STYLE)
    s = EMBED_RE.sub("", s)
    assert n1 == 1 and n2 == 1, (path, n1, n2)
    # STYLE には .ci-pdf-save-row 等のセレクタが残る（ボタンが無ければ効かない）ため、マークアップだけを見る
    for bad in ('class="ci-pdf-save-row"', 'class="ci-pdf-save"', 'id="ci-handout-pdf"', "ci-pdf-save-btn v3:"):
        assert bad not in s, (path, bad)
    open(path, "w", encoding="utf-8").write(s)
    old = os.path.join(d, f"{stem}_手元確認用.pdf")
    note = f"  ⚠ 前回の {old} が残っています（配布物に含めない・不要なら削除）" if os.path.exists(old) else ""
    print(f"{path}\n  取扱注意のみ（PDF・ボタン・埋め込みなし）  HTML: {os.path.getsize(path):,} B" + ("\n" + note if note else ""))


def process(path):
    d = os.path.dirname(os.path.abspath(path)); stem = os.path.basename(path)[:-5]
    pdfname = f"{stem}_手元確認用.pdf"; pdf = os.path.join(d, pdfname)
    s = open(path, encoding="utf-8").read()
    # BLOCK: agree-stack（notice-only を含む）優先、なければ旧 conf+pdf / pdf-only / conf のみ、どれも無ければ差し込み
    s, n1 = replace_stack(s, block(pdfname))
    # STYLE+SCRIPT: id付き（現行）・旧コメント付き・notice-only を差し替え（無ければ </head> の直前）
    s, n2 = replace_assets(s, "<!-- ci-pdf-save-btn v7 -->\n" + STYLE + "\n" + SCRIPT)
    s = EMBED_RE.sub("", s)
    assert n1 == 1 and n2 == 1, (path, n1, n2)
    assert "window.print()" not in s.split("ci-pdf-save-btn v3", 1)[1]
    open(path, "w", encoding="utf-8").write(s)
    chrome_pdf(path, pdf)
    b64 = base64.b64encode(open(pdf, "rb").read()).decode()
    emb = f'<script type="application/pdf;base64" id="ci-handout-pdf" data-name="{pdfname}">{b64}</script>\n'
    s = s.replace("</body>", emb + "</body>", 1)
    open(path, "w", encoding="utf-8").write(s)
    print(f"{path}\n  PDF: {pdf} ({os.path.getsize(pdf):,} B)  HTML: {os.path.getsize(path):,} B")

if __name__ == "__main__":
    args = sys.argv[1:]
    if any(a in ("-h", "--help") for a in args):
        print(__doc__); sys.exit(0)
    notice_only = "--notice-only" in args
    paths = [a for a in args if a != "--notice-only"]
    unknown = [a for a in paths if a.startswith("-")]
    if unknown or not paths:
        sys.exit("使い方: make_handout_pdf.py [--notice-only] <deck.html> [...]"
                 + (f"（知らないオプション: {' '.join(unknown)}）" if unknown else ""))
    for p in paths:
        process_notice_only(p) if notice_only else process(p)
