#!/usr/bin/env python3
"""
cwv_speed.py — CIスライド HTML の表示速度（Core Web Vitals）仕上げ（v3.21.7・2026-12-12 若松さん指示・槙野経由）

何をするか（見た目の最終状態は変えない・冪等）:
  1. 表紙・ライトバリアントの巨大な背景 SVG（data URL・各 0.6〜1.2MB）を <head> から外し、
     </body> 直前の <style id="ci-cwv-deferred"> へ移す（文字とスライドの枠が先に描ける＝FCP/LCP 改善）。
     対象は kit が持つ 4 つのセレクタだけ（下の HEAVY_BG）。順序が変わっても詳細度・!important で結果が同じものに限る。
  2. そのデッキで使われない背景 SVG は削る（表紙が全部 cm-field＝depth で隠れる数字背景、light の無いデッキの
     ライト背景など）。クラスを JS で付け替えるデッキは削らない（安全側）。
  3. base64 の SVG を UTF-8 の percent-encoding に直す（同じ SVG・約 25% 小さい・"http://" は %3A%2F%2F に）。
  4. 表紙・ヘッダーの Oracle モーションの起動を「最初の描画の後」へ遅らせる（#static・印刷前・
     html.ci-static では従来どおり即時＝検査・PDF の状態は不変）。ロゴクリック停止・reduced-motion はそのまま。
  5. 動く資料（interactive）の組み上がり演出で 1 枚目（表紙）を opacity:0 で隠さない。
  6. 2 枚目以降の <img> に decoding="async"、1 枚目の <img> に fetchpriority="high"（無いときだけ付ける）。

使い方:
  python3 cwv_speed.py --apply deck.html [more.html ...]   # その場で書き換え（冪等）
  python3 cwv_speed.py --check deck.html                    # CWV? を出す（警告用・exit 0）／--strict で exit 1（ci-gates.sh「表示速度」）
  Python: import cwv_speed; html = cwv_speed.apply(html)
ビルダーは ci_head.apply_cover_motion(html) の最後で自動的に通る（cwv=False で外せる）。
"""
import base64, re, sys, urllib.parse
from pathlib import Path

MARK = 'id="ci-cwv-deferred"'
HEAVY_MIN = 16000  # これより長い data URL を「重い」とみなす

# kit 正典が持つ重い背景（セレクタ → 削ってよい条件の名前）
HEAVY_BG = {
    ".cover-full .numfield-full": "numfield",
    ".cover-full.pd-divider .numfield-full": "numfield_div",
    ".slide.cover-full.light": "cover_light",
    ".slide.light": "body_light",
}

_STYLE = re.compile(r'(<style\b[^>]*>)(.*?)(</style>)', re.S | re.I)
_RULE = re.compile(r'([^{}]+)\{([^{}]*)\}')
_DATA = re.compile(r'url\((["\']?)(data:image/svg\+xml[^)"\']*)\1\)')
_CLASS = re.compile(r'''\bclass=\\?["']([^"'\\]*)''')  # class="…"・class='…'・JS 文字列内の class=\"…\" も拾う


def svg_utf8(uri: str) -> str:
    """data:image/svg+xml;base64,... → data:image/svg+xml,<percent-encoded>（同じ SVG）。"""
    head, _, body = uri.partition(",")
    if ";base64" not in head:
        return uri
    try:
        svg = base64.b64decode(body).decode("utf-8")
    except Exception:
        return uri
    # ( ) ' も符号化する（url() の中で括弧が生のまま残らない＝後段の正規表現・検査が途中で切れない）
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe=" =;,.-_!*~@$&+?")


def _body_markup(html: str) -> str:
    """<body> 以降（<style> は除く・<script> は残す＝JS が書き出すマークアップの class も数える）。"""
    b = html.find("<body")
    s = html[b:] if b >= 0 else html
    return re.sub(r'<style\b.*?</style>', '', s, flags=re.S | re.I)


def _usage(html: str) -> dict:
    """各背景が要るか。迷うときは True（削らない）。"""
    scripts = " ".join(re.findall(r'<script\b[^>]*>(.*?)<\/script>', html, re.S | re.I))
    if re.search(r'''['"](?:light|cover-full|cm-field|numfield-full|pd-divider)['"]''', scripts):
        return {k: True for k in HEAVY_BG.values()}
    els = [set(c.split()) for c in _CLASS.findall(_body_markup(html))]
    cm_hides_bg = bool(re.search(r'\.cover-full\.cm-field\s*\{\s*background:[^}]*!important', html))
    depth_hides_num = ".cover-full.cm-field > .numfield-full { display: none !important; }" in html
    has_num = any("numfield-full" in e for e in els)
    covers = [e for e in els if "cover-full" in e]

    def shown(e):  # numfield が見える表紙か
        return not ("cm-field" in e and depth_hides_num)

    def bg_live(e):  # 表紙の背景画像が cm-field の !important で消されていないか
        return not ("cm-field" in e and cm_hides_bg)
    return {
        "numfield": has_num and any(shown(e) for e in covers),
        "numfield_div": has_num and any(shown(e) and "pd-divider" in e for e in covers),
        "cover_light": any({"slide", "cover-full", "light"} <= e and bg_live(e) for e in els),
        "body_light": any({"slide", "light"} <= e and "cover-full" not in e for e in els),
    }


def _split_rules(css: str, need: dict, moved: list) -> str:
    def rule(m):
        sel, decls = m.group(1), m.group(2)
        key = sel.strip().split("*/")[-1].strip()
        if key not in HEAVY_BG or not _DATA.search(decls) or len(decls) < HEAVY_MIN:
            return m.group(0)
        keep = need.get(HEAVY_BG[key], True)
        while True:
            dm = next((x for x in _DATA.finditer(decls) if len(x.group(2)) >= HEAVY_MIN), None)
            if not dm:
                break
            a = decls.rfind(";", 0, dm.start()) + 1  # 宣言の頭（url の前に data の ; は無い）
            e = decls.find(";", dm.end())
            e = len(decls) if e < 0 else e
            prop = decls[a:dm.start()].split(":", 1)[0].strip()
            if keep:
                moved.append(f'{key}{{background-image:url("{svg_utf8(dm.group(2))}")}}')
            if prop == "background-image":
                decls = decls[:a] + decls[e + 1 if e < len(decls) else e:]  # 本体は後ろへ（未使用なら削除）
            else:
                decls = decls[:dm.start()] + decls[dm.end():]  # 一括指定は色・位置・大きさを残し画像だけ外す
        return sel + "{" + decls + "}"
    return _RULE.sub(rule, css)


FIRST_SLIDE_CSS = ("/* cwv_speed: 1枚目は組み上がり演出で隠さない（LCP） */\n"
                   "html:not(.ci-static) .slide:first-of-type:not(.ci-built) [data-ci-step]"
                   "{opacity:1 !important; transform:none !important;}")

_MOUNT_TAILS = [
    ('if(d.readyState==="loading")d.addEventListener("DOMContentLoaded",mountAll,{once:true});else mountAll()', '"'),
    ("if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',mountAll,{once:true});else mountAll();", "'"),
]


def _after_paint(q: str) -> str:
    js = ('(function(f){var st=/(^|[#&])static\\b/.test(location.hash)||d.documentElement.classList.contains(Q);'
          'var done=0;function go(){if(done)return;done=1;f()}'
          'function later(){if(st)return go();w.addEventListener(Qbeforeprint,go);'
          '(w.requestAnimationFrame||setTimeout)(function(){setTimeout(go,0)});setTimeout(go,1000)}'
          'if(d.readyState===Qloading)d.addEventListener(QDOMContentLoaded,later,{once:true});else later()})(mountAll);'
          '/* cwv_speed: 最初の描画の後に起動（#static・印刷は即時） */')
    return (js.replace("contains(Q)", f"contains({q}ci-static{q})")
              .replace("Qbeforeprint", f"{q}beforeprint{q}")
              .replace("Qloading", f"{q}loading{q}")
              .replace("QDOMContentLoaded", f"{q}DOMContentLoaded{q}"))


def defer_mounts(text: str) -> str:
    for tail, q in _MOUNT_TAILS:
        text = text.replace(tail, _after_paint(q))
    return text


def _imgs(html: str) -> str:
    b = html.find("<body")
    if b < 0:
        return html
    body = html[b:]
    first_end = None
    m = re.search(r'<section\b[^>]*\bclass="[^"]*\bslide\b', body)
    if m:
        n = re.search(r'<section\b[^>]*\bclass="[^"]*\bslide\b', body[m.end():])
        first_end = m.end() + n.start() if n else len(body)

    def img(mm):
        t = mm.group(0)
        in_first = first_end is not None and mm.start() < first_end
        if in_first and "fetchpriority=" not in t:
            t = t[:4] + ' fetchpriority="high"' + t[4:]
        if not in_first and "decoding=" not in t:
            t = t[:4] + ' decoding="async"' + t[4:]
        return t
    return html[:b] + re.sub(r'<img\b[^>]*>', img, body)


def _finish(html: str) -> str:
    html = defer_mounts(html)
    if ("data-ci-step" in html or "ci-interactive" in html) and 'id="ci-cwv-first"' not in html:
        html = html.replace("</head>", f"<style id=\"ci-cwv-first\">\n{FIRST_SLIDE_CSS}\n</style>\n</head>", 1)
    return _imgs(html)


def apply(html: str) -> str:
    """冪等。印刷・#static・検査の最終状態は変えない。"""
    if MARK in html:  # 背景は移動済み。後から足された JS・画像・演出だけ直す（各工程は冪等）
        return _finish(html)
    need = _usage(html)
    moved: list = []
    hb = html.find("<body")
    head, rest = (html[:hb], html[hb:]) if hb >= 0 else (html, "")

    def st(m):
        css = _split_rules(m.group(2), need, moved)
        css = _DATA.sub(lambda d: f'url("{svg_utf8(d.group(2))}")' if len(d.group(2)) >= HEAVY_MIN else d.group(0), css)
        return m.group(1) + css + m.group(3)
    head = _STYLE.sub(st, head)
    html = head + rest
    html = _finish(html)
    block = (f'<style {MARK}>/* cwv_speed（v3.21.7）: 重い背景 SVG は本文の後に読む＝文字が先に出る。'
             f'見た目の最終状態・印刷は同じ */\n' + "\n".join(moved) + "\n</style>\n")
    i = html.rfind("</body>")
    html = html[:i] + block + html[i:] if i >= 0 else html + block
    return html


def check(html: str) -> list:
    """CWV? の理由（警告用）。"""
    issues = []
    hb = html.find("<body")
    head = html[:hb] if hb >= 0 else html
    big = [len(m.group(2)) for m in _DATA.finditer(head) if len(m.group(2)) >= HEAVY_MIN]
    if big:
        issues.append(f"CWV? <head> に重い背景 SVG {len(big)} 個（計 {sum(big)//1024} KB）→ cwv_speed.py --apply")
    if re.search(r'<link[^>]+fonts\.googleapis\.com', html) and "display=swap" not in html:
        issues.append("CWV? Google Fonts に display=swap が無い（V3.2_FORMAT.md「表示速度」）")
    if MARK in html:
        need = _usage(html)
        tail = html[html.find(MARK):]
        for sel, k in HEAVY_BG.items():
            if need.get(k) and f"{sel}{{background-image" not in tail:
                issues.append(f"CWV? {sel} の背景が使われているのに削られている（cwv_speed 後に class を足した？）→ ci_head で組み直す")
    if any(t in html for t, _ in _MOUNT_TAILS):
        issues.append("CWV? Oracle モーションが最初の描画の前に起動する → cwv_speed.py --apply")
    return issues


def main(argv):
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    strict = "--strict" in argv
    mode = "--apply" if "--apply" in argv else "--check"
    rc = 0
    for f in files:
        p = Path(f)
        src = p.read_text(encoding="utf-8")
        if mode == "--apply":
            out = apply(src)
            if out != src:
                p.write_text(out, encoding="utf-8")
            print(f"cwv_speed: {p.name} {len(src.encode())//1024} KB → {len(out.encode())//1024} KB"
                  + ("" if out != src else "（変更なし・適用済み）"))
        else:
            iss = check(src)
            for i in iss:
                print(f"{p.name}: {i}")
            if not iss:
                print(f"{p.name} 表示速度: OK")
            if iss and strict:
                rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
