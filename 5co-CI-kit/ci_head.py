#!/usr/bin/env python3
"""
ci_head.py — 正典CSS連結の唯一の標準方式（共通HEAD）

案件ビルダー（NatureLab build_html_monthly.py / WELLA 等）が、正典フォーマットCSSを
**コピー・inline再実装せずに**デッキHTMLへ注入するための共有ヘルパ。

なぜ存在するか（2026-07-07 WELLA 世代遅れ事故・共通HEAD化依頼）:
  各案件が正典CSSを手元へコピー／自前再実装すると、正典の改定（#642 Hoefler化・
  #709 縦罫撤去 等）が自動では届かず、案件ごとに「連結方式の即興実装」が新たな
  ドリフト源になる。連結方式を正典側で1つに固定し、全案件が同一方式で消費する。

設計原則:
  - **VERSION が唯一の宣言源**。連結対象CSSは本スクリプトにハードコードせず、
    VERSION の `format:` 行から読む（版上げ時は VERSION 更新だけで全案件に追従）。
  - 本スクリプトは kit 内に置かれ、自分の場所（__file__）から kit を特定する
    （git派生リポでも Drive 案件コピーでも、kit ごと配布されるためパス設定不要）。
  - 出力の先頭に版スタンプコメントを焼き込む（「ci_head 経由で組まれたか」を
    parity 検査・監査で機械判定できるマーカー）。

使い方（案件ビルダー側・これ以外の連結方式は禁止）:
  # Python から（推奨）
  import sys; sys.path.insert(0, "<kitへのパス>")   # 例: "5co-CI-kit"
  import ci_head
  html = template.replace("<!--CI_HEAD-->", ci_head.style_block())

  # subprocess / シェルから
  python3 5co-CI-kit/ci_head.py            # <style>…</style> ブロックを stdout へ
  python3 5co-CI-kit/ci_head.py --css      # 生CSSのみ（<style>タグなし）
  python3 5co-CI-kit/ci_head.py --files    # 連結対象ファイル一覧
  python3 5co-CI-kit/ci_head.py --version  # 現行版タグ（例: v3.3）
  python3 5co-CI-kit/ci_head.py --footer-stack  # フッター版スタック1行（CI / Shelpha / Template）
  python3 5co-CI-kit/ci_head.py --created "2026-12-22 15:40"
  python3 5co-CI-kit/ci_head.py --apply-created deck.html [-o out.html] [--created "YYYY-MM-DD HH:MM"]
  python3 5co-CI-kit/ci_head.py --no-shelpha    # 版スタックから Shelpha 版を外す（伏せると決めた案件だけ）
                                                #   --internal は v3.14.1 の名残の別名＝既定と同じ（何も変えない）
  python3 5co-CI-kit/ci_head.py --cover-ci # 表紙CIコンセプトブロック（.cover-ci・全表紙必須）
  python3 5co-CI-kit/ci_head.py --lang en  # 英語版（多言語版）の級数スケールを連結（既定0.85倍）
  python3 5co-CI-kit/ci_head.py --lang en --lang-scale 0.8   # 実測で足りなければ段階的に下げる
  python3 5co-CI-kit/ci_head.py --interactive  # 動く資料（根拠パネル・1枚1操作・組み上がり）を連結（v3.9）
  python3 5co-CI-kit/ci_head.py --no-mobile-fit    # スマホ幅の縮小（既定 ON・v3.12.6）を付けない
  python3 5co-CI-kit/ci_head.py --no-cover-motion  # 表紙モーションの CSS（既定 ON・v3.12.6）を付けない
  python3 5co-CI-kit/ci_head.py --apply-cover-motion deck.html [-o out.html]
  python3 5co-CI-kit/ci_head.py --apply-cwv deck.html [-o out.html]
      # 表示速度の仕上げだけ（cwv_speed.py・v3.21.7。--apply-cover-motion は最後に自動で通す）
  python3 5co-CI-kit/ci_head.py --fill-whitespace-photo deck.html -o out.html [--ws-category nail] [--ws-audience "female 20-59"] [--ws-pages p02,p06] [--ws-assets ledger.json] [--external]
      # 余白に人物写真（オプトイン・ws_photo/WS_PHOTO_RULE.md）。社外版は台帳で external_ok の素材だけ
                                               # 組み上がったデッキの表紙・中扉に cm-field＋数字断片を足す（v3.12.6）
  python3 5co-CI-kit/ci_head.py --cover-motion-engine euclid --apply-cover-motion deck.html
                                               # 数字背景を従来の Euclidean に戻す（既定は depth・2026-11-05）
  python3 5co-CI-kit/ci_head.py --cover-motion-engine boid --apply-cover-motion deck.html
                                               # 数字背景を v3.15.0 の Boid に戻す

スマホ幅の縮小（MOBILE_FIT・v3.12.6・既定 ON）:
  画面幅がスライド幅（297mm）より狭いときだけ、.slide を CSS zoom で幅に合わせて縮める
  （スマホ 390px で横スクロールさせない）。デスクトップ幅・印刷/PDF（zoom:1 に戻す）・
  動く資料の発表/一覧モード・URL の #static（検査スクリプトが開く状態）では何もしない。
  style_block(mobile_fit=False) か --no-mobile-fit で外す。

表紙モーション（COVER_MOTION・v3.12.6・既定 ON）:
  style_block は cover_motion/cover_motion.css を既定で連結する（.cm-field にしか効かない＝
  付けない表紙の見た目は不変）。表紙（.cover-full）と中扉（.cover-full.pd-divider）に cm-field と
  数字断片を足すのは apply_cover_motion(html)（ビルダーの最後に1回）。足し忘れは
  ci-gates.sh の COVER_MOTION? 警告で分かる。正＝cover_motion/COVER_MOTION_HANDOFF.md。
  数字背景の実装は3つ: engine="depth"（既定・2026-11-05・Oracle 実験#4「奥行きの層」の canvas を
  インライン埋め込み）、engine="boid"（v3.15.0・群れの canvas）、engine="euclid"（従来の CSS keyframes＋
  SVG 620桁）。色・レイアウト・重なり順は同じ。正＝cover_motion/depth/DEPTH_COVER_HANDOFF.md。

動く資料（v3.9・任意）:
  会議で「その内訳は？」に、押せば根拠が開く資料で答えるための層。VERSION の interactive: 行が
  宣言する CSS＋JS を、--interactive（Python からは style_block(interactive=True)）のときだけ
  <style>／<script> として足す。**付けない出力は v3.8 と1バイトも変わらない**。
  書き方と6構造→操作の対応は V3.2_FORMAT.md「動く資料」、見本は python3 ci_interactive.py --demo。

多言語版（v3.8・B-8）:
  英語は同じ内容でも和文より2〜3割長く、v3.7 の級数のままでは英語版が 23枚中20枚はみ出した。
  縮め方を正典に置き（ci-lang-v3.8.css・VERSION の lang: 行）、--lang を指定したときだけ連結する。
  **--lang を付けない出力は v3.7 以前と1バイトも変わらない**（日本語版の見た目は不変）。
  インラインの font-size は CSS では縮められないので scale_inline_font_sizes() を通すこと。

終了コード: 0=成功 / 1=VERSION不在・宣言CSS欠落（fail-closed: 欠けたまま黙って
組ませない）
"""
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

KIT = Path(__file__).resolve().parent



def apply_header_corner_flex(html: str) -> str:
    """Opt in legacy body headers to flex, preserving all untouched source bytes.

    Direct .hdr (including its full contents) + following h2.title become the
    left block. A direct .kicker + h2.title is also supported. Extra status
    rows must be inside .hdr or an explicit .hdr-main. Covers/dividers and
    ambiguous structures are left unchanged. Repeated calls are idempotent.
    """
    from html.parser import HTMLParser

    class Nodes(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.lines = [0]
            for match in re.finditer("\n", html):
                self.lines.append(match.end())
            self.nodes, self.stack = [], []

        def byte_pos(self):
            line, col = self.getpos()
            return self.lines[line - 1] + col

        def handle_starttag(self, tag, attrs):
            start = self.byte_pos()
            node = dict(tag=tag, attrs=dict(attrs), start=start,
                        end=start + len(self.get_starttag_text()),
                        parent=self.stack[-1] if self.stack else None, children=[])
            if self.stack:
                self.stack[-1]['children'].append(node)
            self.nodes.append(node)
            if tag not in {'area','base','br','col','embed','hr','img','input',
                           'link','meta','param','source','track','wbr'}:
                self.stack.append(node)

        def handle_startendtag(self, tag, attrs):
            self.handle_starttag(tag, attrs)
            if self.stack and self.stack[-1]['start'] == self.byte_pos():
                self.stack.pop()

        def handle_endtag(self, tag):
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i]['tag'] == tag:
                    self.stack[i]['end'] = html.index('>', self.byte_pos()) + 1
                    del self.stack[i:]
                    break

    def has(node, cls):
        return cls in (node['attrs'].get('class') or '').split()

    parser = Nodes()
    parser.feed(html)
    edits = []
    for slide in parser.nodes:
        if slide['tag'] != 'section' or not has(slide, 'slide'):
            continue
        if any(has(slide, c) for c in ('cover-full', 'divider', 'pd-divider')):
            continue
        children = slide['children']
        if any(has(c, 'hdr-row') for c in children):
            continue
        corners = [c for c in children if has(c, 'corner')]
        headers = [c for c in children if has(c, 'hdr') or has(c, 'hdr-main')]
        if not headers:
            headers = [c for c in children if has(c, 'kicker')]
        if len(corners) != 1 or len(headers) != 1:
            continue
        corner, header = corners[0], headers[0]
        hi = children.index(header)
        end = header['end']
        if hi + 1 < len(children):
            title = children[hi + 1]
            if title['tag'] == 'h2' and has(title, 'title'):
                end = title['end']
        if has(header, 'kicker') and end == header['end']:
            continue
        if header['start'] <= corner['start'] < end:
            continue
        left = html[header['start']:end]
        replacement = ('<div class="hdr-row"><div class="hdr-main">' + left +
                       '</div>' + html[corner['start']:corner['end']] + '</div>')
        edits.extend([(header['start'], end, replacement),
                      (corner['start'], corner['end'], '')])
    if not edits:
        return html
    for start, end, replacement in sorted(edits, reverse=True):
        html = html[:start] + replacement + html[end:]
    # Migrated legacy decks may embed old CSS. Inject only the canonical block.
    if 'id="ci-header-corner-flex"' not in html:
        css = (KIT / 'ci-format-v3.2.css').read_text(encoding='utf-8')
        block = re.search(r'/\* header-corner-flex BEGIN.*?/\* header-corner-flex END \*/',
                          css, re.S).group(0)
        style = '<style id="ci-header-corner-flex">' + block + '</style>'
        html = html.replace('</head>', style + '</head>', 1) if '</head>' in html else style + html
    return html


def _version_text() -> str:
    vf = KIT / "VERSION"
    if not vf.exists():
        raise FileNotFoundError(
            f"VERSION が見つかりません: {vf}（kit コピーが不完全。正典から再取得してください）"
        )
    return vf.read_text(encoding="utf-8")


def version_tag() -> str:
    """VERSION 先頭行の版タグ（例: 'v3.3'）。"""
    return _version_text().splitlines()[0].strip()


def css_files() -> list:
    """VERSION の format: 行に宣言された CSS ファイル群（宣言順・kit相対）。"""
    m = re.search(r"^format:\s*(.+)$", _version_text(), re.MULTILINE)
    if not m:
        raise ValueError("VERSION に format: 行がありません（正典の宣言形式が変わった場合は本ヘルパも追従させること）")
    names = re.findall(r"[\w][\w.-]*\.css", m.group(1))
    if not names:
        raise ValueError("VERSION の format: 行に .css 宣言がありません")
    missing = [n for n in names if not (KIT / n).exists()]
    if missing:
        raise FileNotFoundError(
            f"VERSION 宣言のCSSが kit に見つかりません: {', '.join(missing)}（kit コピーが不完全）"
        )
    return names


def head_css() -> str:
    """現行フォーマットCSS（VERSION宣言・宣言順）を連結して返す（生CSS）。"""
    parts = []
    for name in css_files():
        body = (KIT / name).read_text(encoding="utf-8")
        parts.append(f"/* ==== {name}（正典 5co-CI-kit・編集禁止） ==== */\n{body}")
    return "\n\n".join(parts)


# ---------------------------------------------------------------- フッター版スタック（2026-10-06／2026-11-03改）
# コピーライトの左側に CIキット版・Shelpha版・Template版を出す（SLIDE_DESIGN_GUIDELINES §5.5）。
# 実値はここで解決し、style_block / --css の末尾で .slide::before の content を上書きする。
# 静的CSS単体（ci_head 未経由）は copyright のみ＝意図的フォールバック。
# 2026-11-03（若松さん決定・v3.14.2）: 「Shelpha の表記は出していい」「版も確認する必要がある」＝
# 顧客向けデッキも含めて Shelpha 版ラベルを**既定で出す**（11-02 に外した v3.14.1 を戻した）。
# 仕入れ先名（DMT・Acorn-i・Ignite・AMZ-POS）と推計のしかたは引き続きどこにも書かない。
# 案件側の引き継ぎで Shelpha も伏せると決めた資料だけ shelpha=False（CLI は --no-shelpha）で外す
# （その資料は ci-gates.sh --ban-shelpha と対で使う）。--internal / internal=True は v3.14.1 の名残で、
# 既定（Shelpha を出す）と同じ＝受け付けるが何も変えない。


def shelpha_version() -> str:
    """5co-CI-kit/SHELPHA_VERSION 先頭の非コメント行。無ければ／空なら '—'。"""
    vf = KIT / "SHELPHA_VERSION"
    if not vf.is_file():
        return "—"
    for line in vf.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        return s
    return "—"


def template_version() -> str:
    """template-manifest.json の template_version。無ければ版マーカー、それも無ければ '—'。"""
    import json

    for base in [KIT.parent, *KIT.parent.parents]:
        mf = base / "template-manifest.json"
        if mf.is_file():
            try:
                v = json.loads(mf.read_text(encoding="utf-8")).get("template_version")
                if v:
                    return str(v).strip()
            except (json.JSONDecodeError, OSError):
                pass
        marker = base / ".claude" / ".template-state.json"
        if marker.is_file():
            try:
                v = json.loads(marker.read_text(encoding="utf-8")).get("template_version")
                if v:
                    return str(v).strip()
            except (json.JSONDecodeError, OSError):
                pass
        if (base / ".git").exists() or base == base.parent:
            break
    return "—"


def footer_stack_label(shelpha: bool = True, internal: bool = None) -> str:
    """フッター左に出す版スタック1行（例: 'CI v3.14.2 · Shelpha 9.1.0 · Template 2026.11.5'）。

    shelpha=False（CLI は --no-shelpha）のときだけ Shelpha 版を落とす（伏せると決めた案件だけ）。
    internal は v3.14.1 の名残の別名＝True でも既定と同じ（受け付けるが何も変えない）。
    """
    if internal:
        shelpha = True
    mid = f" · Shelpha {shelpha_version()}" if shelpha else ""
    return f"CI {version_tag()}{mid} · Template {template_version()}"


_CREATED = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?: [0-9]{2}:[0-9]{2}(?: JST)?)?")


def created_datetime(created=None) -> tuple[str, str]:
    """引数、CI_CREATED、ビルド時点の順で作成日と時刻（JST）を決める。"""
    value = os.getenv("CI_CREATED") if created is None else created
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    if value is None:
        return now.date().isoformat(), now.strftime("%H:%M")
    if not isinstance(value, str) or not _CREATED.fullmatch(value):
        raise ValueError("作成日は YYYY-MM-DD または YYYY-MM-DD HH:MM（末尾の JST は任意）")
    stamp = datetime.fromisoformat(value.removesuffix(" JST"))
    return stamp.date().isoformat(), (now if len(value) == 10 else stamp).strftime("%H:%M")


CM_FOOTER_Z = ".slide.cm-field::before{z-index:2;}"
_STYLE = re.compile(r"<style\b[^>]*>(.*?)</style\s*>", re.I | re.S)
_FOOTER = re.compile(
    r"""(?<![\w.-])\.slide::before\s*\{[^{}]*?\bcontent\s*:\s*(["'])(?P<label>[^{}]*?)\1[^{}]*\}""",
    re.S)


def _styles(text):
    # HTML 内のスクリプトや本文は対象外。生 CSS も受け付ける。
    styles = list(_STYLE.finditer(text))
    return [m.span(1) for m in styles] or ([(0, len(text))] if "<" not in text else [])


def _footer_rules(text):
    # 注入済みなら先頭の静的 CSS のコピーライトはそのまま残す。
    rules = [m for start, end in _styles(text) for m in _FOOTER.finditer(text, start, end)]
    stack = [m for m in rules if "CI " in m["label"] and "Template " in m["label"]]
    return stack or [m for m in rules if "©" in m["label"]]


def footer_contents(text):
    return [m["label"] for m in _footer_rules(text)]


def footer_created(label: str):
    """作成日の値だけを取り出し、後続の区切り・コピーライトは残す。"""
    if "作成日" not in label:
        return None
    match = re.search(rf"作成日 (?P<value>{_CREATED.pattern})(?=\s*(?:·\s*©|$))", label)
    if label.count("作成日") != 1 or not match:
        raise ValueError("フッターの作成日を確認してください")
    created_datetime(match["value"])
    return match


def has_cm_footer_z(text):
    rule = r"\.cm-field::before\s*\{[^{}]*\bz-index\s*:\s*[1-9]\d*\s*(?:!important\s*)?[;}]"
    return any(re.search(rule, text[start:end]) for start, end in _styles(text))


def apply_created(html: str, created=None) -> str:
    """既存の日付は時刻だけ補い、日時が揃っていれば明示指定時だけ更新する。"""
    rules = _footer_rules(html)
    if not rules:
        raise ValueError("フッターの .slide::before が見つかりません")
    if not has_cm_footer_z(html):
        pos = rules[-1].end()
        html = html[:pos] + "\n" + CM_FOOTER_Z + html[pos:]
    stamp = None
    for rule in reversed(rules):
        match = footer_created(rule["label"])
        if match and created is None and match["value"].endswith(" JST"):
            continue
        if stamp is None:
            stamp = created_datetime(created)
        day, clock = stamp
        start = end = rule.end("label")
        prefix = "  ·  作成日 "
        if match:
            old = match["value"]
            start = rule.start("label") + match.start("value")
            end = start + len(old)
            prefix = ""
            if len(old) == 10:
                day = old
            elif created is None:
                day, clock = created_datetime(old)
        html = html[:start] + f"{prefix}{day} {clock} JST" + html[end:]
    return html


def footer_stack_css(shelpha: bool = True, internal: bool = None, created=None) -> str:
    """版スタック＋copyright を .slide::before に焼き込む上書きCSS。"""
    label = footer_stack_label(shelpha, internal)
    if '"' in label or "\\" in label or "\n" in label:
        raise ValueError(f"footer stack label に CSS content で使えない文字: {label!r}")
    copy = "© 2026 5co. All rights reserved."
    day, clock = created_datetime(created)
    copy += f"  ·  作成日 {day} {clock} JST"
    return "\n".join([
        "/* ==== footer stack（ci_head 注入・§5.5） ==== */",
        f'.slide::before{{content:"{label}  ·  {copy}"; position:absolute; left:36px; bottom:15px;'
        f' font-family:var(--serif-en); font-size:10px; letter-spacing:.04em; color:var(--ink-60);}}',
        ".slide:has(.period)::before,.slide:has(.ci-stack)::before{left:auto; right:230px;}",
        ".slide.dark::before{color:rgba(195,215,238,.65);}",
        CM_FOOTER_Z,
    ])


def footer_stack_html(shelpha: bool = True, internal: bool = None) -> str:
    """任意: 各 .slide に置く HTML 版（CSS content 注入と併用しない）。"""
    return f'<div class="ci-stack" aria-hidden="true">{footer_stack_label(shelpha, internal)}</div>'



# ---------------------------------------------------------------- 多言語版の級数（v3.8・B-8）
# 英語は同じ内容でも和文より2〜3割長く、v3.7 の級数のままだと英語版は 23枚中20枚が
# はみ出した（実測 2026-09-07）。案件ごとに違う縮め方をするとドリフトになるため、
# 縮め方を正典に置き、`--lang` を指定したときだけ連結する（日本語版の出力は不変）。
DEFAULT_LANG_SCALE = {"ja": 1.0, "en": 0.85}


def lang_css_file() -> str:
    """VERSION の lang: 行が宣言する多言語CSS（無ければ空文字）。"""
    m = re.search(r"^lang:\s*(.+)$", _version_text(), re.MULTILINE)
    if not m:
        return ""
    names = re.findall(r"[\w][\w.-]*\.css", m.group(1))
    if not names:
        return ""
    if not (KIT / names[0]).exists():
        raise FileNotFoundError(f"VERSION 宣言の多言語CSSが kit に見つかりません: {names[0]}（kit コピーが不完全）")
    return names[0]


def lang_css(lang: str, scale: float = None) -> str:
    """多言語CSS＋スケール確定値。lang='ja'（既定）なら空文字＝何も足さない。"""
    if not lang or lang == "ja":
        return ""
    name = lang_css_file()
    if not name:
        raise ValueError("VERSION に lang: 行がありません（多言語版の級数を宣言してください）")
    if scale is None:
        scale = DEFAULT_LANG_SCALE.get(lang, DEFAULT_LANG_SCALE["en"])
    body = (KIT / name).read_text(encoding="utf-8")
    # スケール確定値を後段で焼き込む＝html の lang 属性に依存せず決定論的にする。
    # 詳細度に注意（Codex astra 指摘・2026-09-09）: CSS 側の保険 `:root[lang="en"]` は (0,1,1) で、
    # 素の `:root{}` (0,1,0) より強い。<html lang="en"> のデッキで --lang-scale 0.8 を指定しても
    # 0.85 に固定されてしまうため、同じ詳細度以上のセレクタで、かつ後段に出す。
    return (f"/* ==== {name}（正典 5co-CI-kit・編集禁止） ==== */\n{body}\n"
            f"/* lang={lang} のスケール確定値（ci_head.py が焼き込み・CSS側の保険より優先） */\n"
            f":root, :root[lang], .lang-en{{--lang-scale:{scale:g};}}")


_INLINE_FS = re.compile(r"(font-size\s*:\s*)([\d.]+)px")


def scale_inline_font_sizes(html: str, scale: float) -> str:
    """HTML 内のインライン `font-size:NNpx` を同率で縮める（CSSでは縮められないため）。

    英語版で実際に必要だった処理。ビルダー側で最後に1回通す。
    `<style>` ブロックは対象外（正典CSSを書き換えないため）。
    """
    def repl(m):
        return f"{m.group(1)}{round(float(m.group(2)) * scale, 2):g}px"
    out, last = [], 0
    for m in re.finditer(r"<style\b.*?</style>", html, re.S | re.I):
        out.append(_INLINE_FS.sub(repl, html[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(_INLINE_FS.sub(repl, html[last:]))
    return "".join(out)


# ---------------------------------------------------------------- 動く資料（v3.9・任意）
def interactive_files() -> list:
    """VERSION の interactive: 行が宣言する CSS / JS（宣言順・kit相対）。無ければ空リスト。"""
    m = re.search(r"^interactive:\s*(.+)$", _version_text(), re.MULTILINE)
    if not m:
        return []
    names = re.findall(r"[\w][\w.-]*\.(?:css|js)", m.group(1))
    missing = [n for n in names if not (KIT / n).exists()]
    if missing:
        raise FileNotFoundError(
            f"VERSION 宣言の動く資料ファイルが kit に見つかりません: {', '.join(missing)}（kit コピーが不完全）"
        )
    return names


def interactive_block() -> str:
    """動く資料の <style>＋<script>。VERSION に interactive: 行が無ければ ValueError（黙って静的にしない）。"""
    names = interactive_files()
    css = [n for n in names if n.endswith(".css")]
    js = [n for n in names if n.endswith(".js")]
    if not css or not js:
        raise ValueError("VERSION の interactive: 行に CSS と JS の両方を宣言してください")
    tag = version_tag()
    css_body = "\n\n".join(f"/* ==== {n}（正典 5co-CI-kit・編集禁止） ==== */\n" + (KIT / n).read_text(encoding="utf-8") for n in css)
    js_body = "\n\n".join(f"/* ==== {n}（正典 5co-CI-kit・編集禁止） ==== */\n" + (KIT / n).read_text(encoding="utf-8") for n in js)
    if re.search(r"</script", js_body, re.I) or re.search(r"</style", css_body, re.I):
        # コメント内でも閉じタグがあると HTML パーサがそこで <script>/<style> を閉じ、JS 全体が壊れる
        raise ValueError("動く資料の CSS/JS に </script> か </style> が含まれています（コメント内も不可）")
    return (f"<style>\n/* 5co-CI ci_head {tag} interactive — {' + '.join(css)} */\n{css_body}\n</style>\n"
            f"<script>\n/* 5co-CI ci_head {tag} interactive — {' + '.join(js)} */\n{js_body}\n</script>")


# ---------------------------------------------------------------- スマホ幅の縮小（v3.12.6・既定 ON）
# 2026-10-30 CIスライド依頼: 案件ビルダーが個別に足していた MOBILE_FIT を正典化（既定 ON）。
# 画面幅 < スライド幅のときだけ .slide を zoom で縮める。印刷・PDF は zoom:1（@media print＋beforeprint）。
MOBILE_FIT_CSS = (
    "/* ==== mobile fit（ci_head 注入・v3.12.6・画面幅 < スライド幅のときだけ縮める） ==== */\n"
    "html.ci-mfit:not(.ci-present):not(.ci-overview) .slide{zoom:var(--ci-mfit,1);}\n"
    "@media print{html.ci-mfit .slide{zoom:1 !important;}}"
)
MOBILE_FIT_JS = """/* ==== mobile fit（ci_head 注入・v3.12.6） ==== */
(function(){
  var R = document.documentElement;
  function fit(){
    var s = document.querySelector(".slide"); if (!s || !document.body) return;
    if (document.getElementById("deck-mobile-fit-js")) return;  // 案件側の旧 MOBILE_FIT があればそちらに任せる（二重に測らない）
    R.classList.remove("ci-mfit"); R.style.removeProperty("--ci-mfit");
    if (window.matchMedia && window.matchMedia("print").matches) return;
    // #static（検査・PDF の状態）は原寸で測る＝縮めない（検査スクリプトの px 判定を変えない）
    if (/(^|[#&])static\\b/.test(location.hash)) return;
    var vw = R.clientWidth, sw = s.offsetWidth; if (!sw) return;
    var bs = getComputedStyle(document.body);
    var pad = (parseFloat(bs.paddingLeft) || 0) + (parseFloat(bs.paddingRight) || 0)
            + (parseFloat(bs.marginLeft) || 0) + (parseFloat(bs.marginRight) || 0);
    var k = (vw - pad) / sw;
    if (!(k > 0) || k >= 1) return;
    R.style.setProperty("--ci-mfit", String(Math.floor(k * 1000) / 1000)); R.classList.add("ci-mfit");
  }
  window.addEventListener("resize", fit);
  window.addEventListener("beforeprint", function(){ R.classList.remove("ci-mfit"); });
  window.addEventListener("afterprint", fit);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fit); else fit();
})();"""


def mobile_fit_block() -> str:
    """スマホ幅の縮小の <style>＋<script>（style_block が既定で足す）。"""
    return (f'<style id="ci-mobile-fit">\n{MOBILE_FIT_CSS}\n</style>\n'
            f'<script id="ci-mobile-fit-js">\n{MOBILE_FIT_JS}\n</script>')


# ---------------------------------------------------------------- 表紙モーション（v3.12.6・既定 ON）
# 2026-10-30 CIスライド依頼: ビルダーが表紙に cm-field を付け忘れる。CSS は style_block で既定連結し、
# cm-field＋数字断片は apply_cover_motion(html) で足す（kit のファイルを読む＝コピーしない）。
# 2026-11-04 試作: 数字背景の実装を2つ持つ。engine="boid"（既定・OracleSchool の canvas）と
# engine="euclid"（従来の layer8_spin_spread_v3・CSS keyframes＋SVG 620桁）。見た目の色・重なり順は同じ。
COVER_MOTION_DIR = KIT / "cover_motion"
BOID_MOTION_DIR = COVER_MOTION_DIR / "boid"
# 2026-11-05 試作: 既定を Oracle 実験#4「奥行きの層」（depth）に。Boid は --cover-motion-engine boid で戻せる。
DEPTH_MOTION_DIR = COVER_MOTION_DIR / "depth"
COVER_MOTION_ENGINE = "depth"
CANVAS_ENGINES = ("depth", "boid")  # OracleSchool の canvas を使うエンジン（取り付け・CSS は同じ）
_SECTION_OPEN = re.compile(r'<section\b([^>]*?)\bclass="([^"]*)"([^>]*)>')


def _load_module(name: str, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _cover_motion_module():
    return _load_module("cover_motion", COVER_MOTION_DIR / "cover_motion.py")


def _boid_motion_module():
    return _load_module("boid_motion", BOID_MOTION_DIR / "boid_motion.py")


def _depth_motion_module():
    return _load_module("depth_motion", DEPTH_MOTION_DIR / "depth_motion.py")


def _canvas_module(engine: str):
    return _depth_motion_module() if engine == "depth" else _boid_motion_module()


def _check_engine(engine: str) -> str:
    if engine not in ("depth", "boid", "euclid"):
        raise ValueError(f"表紙モーションの engine は depth / boid / euclid のどれか: {engine!r}")
    return engine


def cover_motion_css() -> str:
    """cover_motion.css（.cm-field にしか効かない）。ファイルが無ければ FileNotFoundError（黙って外さない）。"""
    f = COVER_MOTION_DIR / "cover_motion.css"
    if not f.is_file():
        raise FileNotFoundError(f"cover_motion.css が kit に見つかりません: {f}（kit コピーが不完全）")
    return f.read_text(encoding="utf-8")


def cover_motion_block() -> str:
    return f'<style id="ci-cover-motion">\n/* ==== cover_motion/cover_motion.css（正典 5co-CI-kit・編集禁止） ==== */\n{cover_motion_css()}\n</style>'


def boid_motion_css() -> str:
    """boid_motion.css（.cm-field にしか効かない）。無ければ FileNotFoundError（黙って外さない）。"""
    f = BOID_MOTION_DIR / "boid_motion.css"
    if not f.is_file():
        raise FileNotFoundError(f"boid_motion.css が kit に見つかりません: {f}（kit コピーが不完全）")
    return f.read_text(encoding="utf-8")


def boid_motion_block() -> str:
    return f'<style id="ci-cover-motion-boid">\n/* ==== cover_motion/boid/boid_motion.css（正典 5co-CI-kit・編集禁止） ==== */\n{boid_motion_css()}\n</style>'


def boid_script_block() -> str:
    """OracleSchool 本体＋取り付けを単一HTMLに埋め込む <script>（外部ファイル参照なし）。"""
    return (f'<script id="ci-cover-motion-boid-js">\n'
            f'/* ==== cover_motion/boid/oracle-school.min.js + boid_mount.js（正典 5co-CI-kit・編集禁止） ==== */\n'
            f'{_boid_motion_module().script_js()}\n</script>')


def depth_motion_css() -> str:
    """depth_motion.css（.cm-field にしか効かない）。無ければ FileNotFoundError（黙って外さない）。"""
    f = DEPTH_MOTION_DIR / "depth_motion.css"
    if not f.is_file():
        raise FileNotFoundError(f"depth_motion.css が kit に見つかりません: {f}（kit コピーが不完全）")
    return f.read_text(encoding="utf-8")


def depth_motion_block() -> str:
    return f'<style id="ci-cover-motion-depth">\n/* ==== cover_motion/depth/depth_motion.css（正典 5co-CI-kit・編集禁止） ==== */\n{depth_motion_css()}\n</style>'


def depth_script_block() -> str:
    """OracleSchool（奥行きの層）本体＋取り付けを単一HTMLに埋め込む <script>（外部ファイル参照なし）。"""
    return (f'<script id="ci-cover-motion-depth-js">\n'
            f'/* ==== cover_motion/depth/oracle-school-depth.min.js + depth_mount.js（正典 5co-CI-kit・編集禁止） ==== */\n'
            f'{_depth_motion_module().script_js()}\n</script>')


def _canvas_blocks(engine: str):
    """(style の id, style ブロック関数, script の id, script ブロック関数)。"""
    if engine == "depth":
        return "ci-cover-motion-depth", depth_motion_block, "ci-cover-motion-depth-js", depth_script_block
    return "ci-cover-motion-boid", boid_motion_block, "ci-cover-motion-boid-js", boid_script_block


def apply_cover_motion(html: str, dividers: bool = True, check: bool = True,
                       engine: str = COVER_MOTION_ENGINE, cwv: bool = True):
    """組み上がったデッキの表紙（.cover-full）と中扉（.cover-full.pd-divider）に cm-field＋数字断片を足す。

    返り値 (html, {"cover": n, "divider": n})。既に cm-field のある節は触らない（冪等）。
    engine="depth"（既定・2026-11-05）は奥行きの層、"boid"（v3.15.0）は Boid の canvas＋インライン JS、
    "euclid" は従来の SVG 620桁。CSS（と canvas 版の JS）が無ければ </head> の直前に1回だけ足す（style_block 既定で入っていれば足さない）。
    check=True なら各エンジンの --check 相当を先に通す。
    cwv=True（既定・v3.21.7）なら最後に apply_cwv（cwv_speed.py＝表示速度の仕上げ）を通す。
    """
    engine = _check_engine(engine)
    mod = _canvas_module(engine) if engine in CANVAS_ENGINES else _cover_motion_module()
    if check:
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            rc = mod.cmd_check()
        if rc != 0:
            raise ValueError(f"{engine} --check NG（kit の cover_motion/ が壊れている）")
    if engine in CANVAS_ENGINES:
        dcov = mod.PART_COVER.read_text(encoding="utf-8")
        ddiv = mod.PART_DIV.read_text(encoding="utf-8")
    else:
        dcov = mod.DIGITS_COVER.read_text(encoding="utf-8")
        ddiv = mod.DIGITS_DIV.read_text(encoding="utf-8")
    n = {"cover": 0, "divider": 0}

    def sec(m):
        cls = m.group(2).split()
        if "cover-full" not in cls or "cm-field" in cls:
            return m.group(0)
        div = "pd-divider" in cls
        if div and not dividers:
            return m.group(0)
        n["divider" if div else "cover"] += 1
        return (f'<section{m.group(1)}class="{" ".join(cls + ["cm-field"])}"{m.group(3)}>'
                + (ddiv if div else dcov))

    out = _SECTION_OPEN.sub(sec, html)
    if n["cover"] or n["divider"]:
        head = []
        if engine in CANVAS_ENGINES:
            sid, sblk, jid, jblk = _canvas_blocks(engine)
            if f'id="{sid}"' not in html:
                head.append(sblk())
            if f'id="{jid}"' not in html:
                head.append(jblk())
        elif "cmDriftN1" not in html:
            head.append(cover_motion_block())
        if head:
            block = "\n".join(head)
            out = out.replace("</head>", block + "\n</head>", 1) if "</head>" in out else block + "\n" + out
    if cwv:
        out = apply_cwv(out)
    return out, n


# ---------------------------------------------------------------- 表示速度の仕上げ（v3.21.7・2026-12-12）
# Google の Core Web Vitals の手（重い背景を本文の後へ・未使用の背景を削る・モーションは最初の描画の後）。
# 実体は cwv_speed.py（冪等・印刷/#static の最終状態は不変）。apply_cover_motion の最後で既定で通る。
def apply_cwv(html: str) -> str:
    return _load_module("cwv_speed", KIT / "cwv_speed.py").apply(html)


# ---------------------------------------------------------------- 本文ヘッダーの数字の帯（v3.17.0 試作・2026-11-05）
# モーションディレクター仕様 rev4・バリアントB（速さ1.0倍・数字126個）。若松さん承認 2026-11-05 12:29。
# エンジンは表紙と同じ cover_motion/depth/oracle-school-depth.min.js（バイト列そのまま）。v3.17 はオプトイン、v3.18.1 から本文ページは必須（header_band_check.py）＝
# apply_header_motion を呼んだデッキだけ変わる。帯は .hdr を直下に持つ本文ページだけ（表紙・中扉・dark・
# data-hb="off" の節は対象外）。帯のあるページだけヘッダーの余白を詰める（文字の大きさは不変）。
HEADER_MOTION_CSS = DEPTH_MOTION_DIR / "header_motion.css"
HEADER_MOTION_JS = DEPTH_MOTION_DIR / "header_mount.js"
HEADER_SEED0 = 20261105
_SKIP_HB = ("cover-full", "dark", "divider", "pd-divider", "ci-hb-on")


def header_motion_block() -> str:
    for f in (HEADER_MOTION_CSS, HEADER_MOTION_JS):
        if not f.is_file():
            raise FileNotFoundError(f"{f.name} が kit に見つかりません: {f}（kit コピーが不完全）")
    return (f'<style id="ci-header-motion">\n/* ==== cover_motion/depth/header_motion.css（正典 5co-CI-kit・編集禁止） ==== */\n'
            f'{HEADER_MOTION_CSS.read_text(encoding="utf-8")}\n</style>\n'
            f'<script id="ci-header-motion-js">\n/* ==== cover_motion/depth/header_mount.js（正典 5co-CI-kit・編集禁止） ==== */\n'
            f'{HEADER_MOTION_JS.read_text(encoding="utf-8")}\n</script>')


def apply_header_motion(html: str):
    """本文ページ（直下に .hdr を持つ section.slide）に数字の帯を足す。返り値 (html, 足したページ数)。冪等。"""
    parts = re.split(r'(<section\b[^>]*>)', html)
    n = 0
    for i in range(1, len(parts), 2):
        m = _SECTION_OPEN.match(parts[i])
        if not m:
            continue
        cls = m.group(2).split()
        if "slide" not in cls or any(c in cls for c in _SKIP_HB) or 'data-hb="off"' in parts[i]:
            continue
        body = parts[i + 1] if i + 1 < len(parts) else ""
        if '<div class="hdr"' not in body.split("</section>")[0]:
            continue
        n += 1
        seed = HEADER_SEED0 + n - 1
        parts[i] = (f'<section{m.group(1)}class="{" ".join(cls + ["ci-hb-on"])}"{m.group(3)}>'
                    f'<div class="ci-hb" aria-hidden="true"><canvas class="ci-hb-canvas" data-hb-seed="{seed}"></canvas></div>')
    out = "".join(parts)
    if n:
        head = []
        if 'id="ci-cover-motion-depth-js"' not in out:
            head.append(depth_script_block())
        if 'id="ci-header-motion"' not in out:
            head.append(header_motion_block())
        if head:
            block = "\n".join(head)
            out = out.replace("</head>", block + "\n</head>", 1) if "</head>" in out else block + "\n" + out
    return out, n


# ---------------------------------------------------------------- ページの名前をロゴの行へ（v3.20.0・2026-11-11）
# 若松さん指示 2026-11-11 15:18「タイトルはかえません。ロゴ、ページの名前、ページタイトルで３行になっているものを2行にするという意味です」
# 15:19「本日の要点や年間進捗はタイトルではなく、ページの名前」。
# 見出し h2.title が「名前｜答え」の本文ページは、区切り（全角｜・タグの外の最後の1つ・v3.20.1）の前＝ページの名前を .hdr（ロゴの行）へ
# 移し、h2 には答えだけを元の HTML のまま残す（大きさ・折り返し・文言は不変・縮めない）。元の見出しは h2 の
# data-hpn-orig に残し、section に data-talk-h が無ければ元の見出しの文字で足す（発表 T の2段表示が元どおり組める）。
# 小さいラベル（.hdr の直後の .kicker / .page-name）があるページは、その要素をそのまま .hdr の中へ移す（大きさ・色は不変）。
# 名前もラベルも無いページは何もしない。表紙・中扉・dark・divider・data-hpn="off" は対象外。冪等。
# オプトイン＝apply_header_pagename(html)／ci_head.py --apply-header-pagename deck.html。正＝header_pagename/HEADER_PAGENAME_HANDOFF.md
import html as _html_mod
HEADER_PAGENAME_DIR = KIT / "header_pagename"
HEADER_PAGENAME_CSS = HEADER_PAGENAME_DIR / "header_pagename.css"
_SKIP_HPN = ("cover-full", "dark", "divider", "pd-divider", "ci-hpn")
_HPN_SEP = "｜"
_HPN_H2 = re.compile(r'<h2 class="title"([^>]*)>(.*?)</h2>', re.S)
_HPN_HDR = re.compile(r'<div class="hdr">(.*?)</div>', re.S)
_HPN_LABEL = re.compile(r'(\s*)<(p|div|span) class="(?:kicker|page-name)"[^>]*>.*?</\2>', re.S)


def _hpn_sep_at(h: str) -> int:
    """タグの外の「最後の」全角｜の位置（v3.20.1・発表 T＝digest_toggle v1.9.3 と同じ。ページの名前に｜が入っても答えの前で分ける）。"""
    depth, last = 0, -1
    for k, c in enumerate(h):
        if c == "<":
            depth += 1
        elif c == ">":
            depth = max(0, depth - 1)
        elif c == _HPN_SEP and depth == 0:
            last = k
    return last


def header_pagename_block() -> str:
    if not HEADER_PAGENAME_CSS.is_file():
        raise FileNotFoundError(f"{HEADER_PAGENAME_CSS.name} が kit に見つかりません: {HEADER_PAGENAME_CSS}（kit コピーが不完全）")
    return (f'<style id="ci-header-pagename">\n/* ==== header_pagename/header_pagename.css（正典 5co-CI-kit・編集禁止） ==== */\n'
            f'{HEADER_PAGENAME_CSS.read_text(encoding="utf-8")}\n</style>')


def apply_header_pagename(html: str):
    """本文ページのページの名前をロゴの行へ移す。返り値 (html, {"split": n, "label": n})。冪等。"""
    parts = re.split(r'(<section\b[^>]*>)', html)
    cnt = {"split": 0, "label": 0}
    for i in range(1, len(parts), 2):
        m = _SECTION_OPEN.match(parts[i])
        if not m:
            continue
        cls = m.group(2).split()
        if "slide" not in cls or any(c in cls for c in _SKIP_HPN) or 'data-hpn="off"' in parts[i]:
            continue
        rest = parts[i + 1] if i + 1 < len(parts) else ""
        cut = rest.find("</section>")
        body, tail = (rest, "") if cut < 0 else (rest[:cut], rest[cut:])
        hm = _HPN_HDR.search(body)
        tm = _HPN_H2.search(body)
        if not hm or not tm or tm.start() < hm.end():
            continue
        between = body[hm.end():tm.start()]
        lm = _HPN_LABEL.match(between)
        sec_open = parts[i]
        if lm:  # 小さいラベル → .hdr の中へ（要素はそのまま）
            label = lm.group(0).strip()
            new_hdr = f'<div class="hdr">{hm.group(1)}<span class="hdr-psep" aria-hidden="true"></span>{label}</div>'
            body = body[:hm.start()] + new_hdr + between[:lm.start()] + between[lm.end():] + body[tm.start():]
            cnt["label"] += 1
        else:
            inner = tm.group(2)
            k = _hpn_sep_at(inner)
            if k <= 0:
                continue
            name, answer = inner[:k], inner[k + 1:]
            if not re.sub(r"<[^>]+>", "", name).strip() or not re.sub(r"<[^>]+>", "", answer).strip():
                continue
            orig_attr = _html_mod.escape(inner, quote=True)
            new_hdr = (f'<div class="hdr">{hm.group(1)}<span class="hdr-psep" aria-hidden="true"></span>'
                       f'<span class="kicker hdr-pname">{name}</span></div>')
            new_h2 = f'<h2 class="title"{tm.group(1)} data-hpn-orig="{orig_attr}">{answer}</h2>'
            body = body[:hm.start()] + new_hdr + body[hm.end():tm.start()] + new_h2 + body[tm.end():]
            if "data-talk-h=" not in sec_open:
                plain = _html_mod.unescape(re.sub(r"<[^>]+>", "", inner))
                sec_open = sec_open[:-1] + f' data-talk-h="{_html_mod.escape(plain, quote=True)}">'
            cnt["split"] += 1
        m2 = _SECTION_OPEN.match(sec_open)
        parts[i] = f'<section{m2.group(1)}class="{" ".join(cls + ["ci-hpn"])}"{m2.group(3)}>'
        parts[i + 1] = body + tail
    out = "".join(parts)
    if (cnt["split"] or cnt["label"]) and 'id="ci-header-pagename"' not in out:
        block = header_pagename_block()
        out = out.replace("</head>", block + "\n</head>", 1) if "</head>" in out else block + "\n" + out
    return out, cnt


def style_block(lang: str = "ja", scale: float = None, interactive: bool = False,
                mobile_fit: bool = True, cover_motion: bool = True,
                shelpha: bool = True, internal: bool = None,
                cover_motion_engine: str = COVER_MOTION_ENGINE, created=None) -> str:
    """HEADに挿入する <style> ブロック。先頭の版スタンプが ci_head 経由の証跡になる。

    lang を指定すると多言語CSS（VERSION の lang: 行）を末尾に連結する。
    interactive=True のときだけ、動く資料の <style>＋<script> を後ろに足す（v3.9）。
    末尾にフッター版スタック（CI / Shelpha / Template）を常に注入する（2026-10-06・§5.5）。
    shelpha=False のときだけ Shelpha 版を落とす（伏せると決めた案件だけ・既定は入れる・2026-11-03）。
    mobile_fit=True（既定・v3.12.6）でスマホ幅の縮小、cover_motion=True（既定・v3.12.6）で
    表紙モーションの CSS を後ろに足す（cm-field と数字断片は apply_cover_motion で足す）。
    cover_motion_engine は "depth"（既定・2026-11-05）か "boid"（v3.15.0）か "euclid"。canvas 版でも従来の
    cover_motion.css は外さない（旧デッキの .cm 断片がそのまま動くように）。
    """
    tag = version_tag()
    files = " + ".join(css_files())
    extra = lang_css(lang, scale)
    if extra:
        files += f" + {lang_css_file()}(lang={lang})"
    stamp = (
        f"/* 5co-CI ci_head {tag} — {files}\n"
        f"   正典連結（5co-CI-kit/ci_head.py 生成・手編集禁止・CSSコピー/inline再実装禁止） */"
    )
    body = head_css() + (f"\n\n{extra}" if extra else "") + "\n\n" + footer_stack_css(shelpha, internal, created)
    out = f"<style>\n{stamp}\n{body}\n</style>"
    if cover_motion:
        out += "\n" + cover_motion_block()
        eng = _check_engine(cover_motion_engine)
        if eng in CANVAS_ENGINES:
            out += "\n" + _canvas_blocks(eng)[1]()
    if mobile_fit:
        out += "\n" + mobile_fit_block()
    return out + ("\n" + interactive_block() if interactive else "")


# ---------------------------------------------------------------- 表紙CIコンセプト（正典・単一情報源）
# 全案件の表紙に載せる「CIコンセプト説明」の正典テキスト。共有ビルダー(ci_v2_lib.cover)も
# bespoke ビルダー(build_html_monthly.py / build_w1_july.py 等)も、ここを唯一の情報源として
# 参照する（属人的な手書き＝ドリフト源を禁止）。既定文言はブランド正典 LOGO_HANDOFF.md §4
# （水晶玉＝市場を透視する5・Strategy, refined.）に基づく。
# ※ 文言は 5co ブランド概念のみで顧客データを含まない（Tier0 安全・kit へ格納可）。
#    改定は本リポの PR 経由のみ（VERSION 由来のCSS `.cover-ci` と対で運用）。
COVER_CI_TAGLINE = "水晶玉で市場を透視し、戦略を磨き続ける。"
COVER_CI_BODY = (
    "2026年7月に刷新したロゴマークは、複雑な市場を見通す「水晶玉」と社名の「5」を"
    "一体にしたシンボルです。<br>市場は、いつも曇って見える。だから、曇りのない視点で、"
    "データの奥にある本質を捉える。"
    "「Strategy, refined.」には、その5 co.の姿勢を込めています。"
)


def cover_ci_block(tagline: str = COVER_CI_TAGLINE, body: str = COVER_CI_BODY) -> str:
    """表紙に載せるCIコンセプト説明ブロック（`.cover-ci`）を返す。

    全案件の表紙(cover-full・章扉 pd-divider は除く)に**必須**（V3.2_FORMAT「表紙CIコンセプト」・
    全CIスライド規則）。正典CSS `.cover-ci` / `.cover-ci-h` に対応する固定マークアップ。
    既定文言はブランド正典（LOGO_HANDOFF.md §4）。ブランド概念以外の理由で上書きしない。
    """
    return f'<div class="cover-ci"><span class="cover-ci-h">{tagline}</span>{body}</div>'


def _opt(argv, name, cast=str, default=None):
    if name in argv and argv.index(name) + 1 < len(argv):
        return cast(argv[argv.index(name) + 1])
    return default


def main(argv):
    try:
        created = _opt(argv, "--created")
        if "--created" in argv and created is None:
            raise ValueError("--created に作成日を指定してください")
        if "--apply-created" in argv:
            src = _opt(argv, "--apply-created")
            if not src or not Path(src).is_file():
                raise FileNotFoundError(f"--apply-created のデッキが見つかりません: {src}")
            dst = _opt(argv, "-o") if "-o" in argv else src
            if not dst or dst.startswith("--"):
                raise ValueError("-o に出力ファイルを指定してください")
            html = Path(src).read_bytes().decode("utf-8")
            result = apply_created(html, created)
            if result != html or dst != src:
                Path(dst).write_bytes(result.encode("utf-8"))
            return 0
        lang = _opt(argv, "--lang", str, "ja")
        scale = _opt(argv, "--lang-scale", float, None)
        inter = "--interactive" in argv
        # 既定で版スタックに Shelpha 版を出す（2026-11-03 若松さん決定）。伏せる案件だけ --no-shelpha。
        # --internal は v3.14.1 の名残の別名＝受け付けるが既定と同じ（何も変えない）
        shelpha = "--no-shelpha" not in argv
        mfit = "--no-mobile-fit" not in argv
        cmot = "--no-cover-motion" not in argv
        engine = _check_engine(_opt(argv, "--cover-motion-engine", str, COVER_MOTION_ENGINE))
        if "--apply-header-corner-flex" in argv:
            src = _opt(argv, "--apply-header-corner-flex")
            if not src or not Path(src).is_file():
                raise FileNotFoundError("--apply-header-corner-flex requires an HTML file")
            dst = _opt(argv, "-o", str, src)
            Path(dst).write_text(apply_header_corner_flex(Path(src).read_text(encoding="utf-8")), encoding="utf-8")
        elif "--apply-cover-motion" in argv:
            src = _opt(argv, "--apply-cover-motion")
            if not src or not Path(src).is_file():
                raise FileNotFoundError(f"--apply-cover-motion のデッキが見つかりません: {src}")
            dst = _opt(argv, "-o", str, src)
            html, n = apply_cover_motion(Path(src).read_text(encoding="utf-8"),
                                         dividers="--no-dividers" not in argv,
                                         engine=engine)
            if n["cover"] == 0 and "cm-field" not in html:
                raise ValueError("表紙（section.cover-full）が見つかりません")
            Path(dst).write_text(html, encoding="utf-8")
            print(f"cover_motion[{engine}]: cover={n['cover']} divider={n['divider']} -> {dst}", file=sys.stderr)
        elif "--apply-cwv" in argv:
            src = _opt(argv, "--apply-cwv")
            if not src or not Path(src).is_file():
                raise FileNotFoundError(f"--apply-cwv のデッキが見つかりません: {src}")
            dst = _opt(argv, "-o", str, src)
            Path(dst).write_text(apply_cwv(Path(src).read_text(encoding="utf-8")), encoding="utf-8")
            print(f"cwv_speed: -> {dst}", file=sys.stderr)
        elif "--apply-header-motion" in argv:
            src = _opt(argv, "--apply-header-motion")
            if not src or not Path(src).is_file():
                raise FileNotFoundError(f"--apply-header-motion のデッキが見つかりません: {src}")
            dst = _opt(argv, "-o", str, src)
            html, n = apply_header_motion(Path(src).read_text(encoding="utf-8"))
            Path(dst).write_text(html, encoding="utf-8")
            print(f"header_motion[depth/B]: pages={n} -> {dst}", file=sys.stderr)
        elif "--apply-header-pagename" in argv:
            src = _opt(argv, "--apply-header-pagename")
            if not src or not Path(src).is_file():
                raise FileNotFoundError(f"--apply-header-pagename のデッキが見つかりません: {src}")
            dst = _opt(argv, "-o", str, src)
            html, n = apply_header_pagename(Path(src).read_text(encoding="utf-8"))
            Path(dst).write_text(html, encoding="utf-8")
            print(f"header_pagename: split={n['split']} label={n['label']} -> {dst}", file=sys.stderr)
        elif "--fill-whitespace-photo" in argv:
            # オプトイン（v3.21.0・2026-11-11 若松さん決定）: 余白に人物写真（消費者・インフルエンサー・コンサルタント）。規定 ws_photo/WS_PHOTO_RULE.md
            src = _opt(argv, "--fill-whitespace-photo")
            if not src or not Path(src).is_file():
                raise FileNotFoundError(f"--fill-whitespace-photo のデッキが見つかりません: {src}")
            dst = _opt(argv, "-o", str, None)
            if not dst or Path(dst).resolve() == Path(src).resolve():
                raise ValueError("--fill-whitespace-photo は -o に別名を指定（上書きしない）")
            sys.path.insert(0, str(Path(__file__).resolve().parent / "ws_photo"))
            import ws_photo
            only = set(_opt(argv, "--ws-pages", str, "").split(",")) - {""} or None
            html, pages = ws_photo.apply(Path(src).read_text(encoding="utf-8"),
                                         _opt(argv, "--ws-assets", str, str(Path(__file__).resolve().parent / "ws_photo" / "assets.json")),
                                         only, external="--external" in argv,
                                         category=_opt(argv, "--ws-category", str, None), audience=_opt(argv, "--ws-audience", str, None))
            Path(dst).write_text(html, encoding="utf-8")
            print("ws_photo: " + ", ".join(f"{p}={k}" for p, k in pages) + f" -> {dst}", file=sys.stderr)
        elif "--version" in argv:
            print(version_tag())
        elif "--files" in argv:
            names = css_files() + ([lang_css_file()] if lang != "ja" and lang_css_file() else [])
            names += interactive_files() if inter else []
            print("\n".join(names))
        elif "--cover-ci" in argv:
            print(cover_ci_block())
        elif "--footer-stack" in argv:
            print(footer_stack_label(shelpha))
        elif "--css" in argv:
            extra = lang_css(lang, scale)
            print(head_css() + (f"\n\n{extra}" if extra else "") + "\n\n" + footer_stack_css(shelpha, created=created))
        else:
            print(style_block(lang, scale, inter, mobile_fit=mfit, cover_motion=cmot, shelpha=shelpha,
                              cover_motion_engine=engine, created=created))
        return 0
    except (FileNotFoundError, ValueError) as e:
        print(f"NG: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    try:
        rc = main(sys.argv[1:])
    except BrokenPipeError:
        # `ci_head.py | head` / `grep -q` 等でパイプ先が先に閉じた場合は正常終了扱い
        rc = 0
    try:
        sys.stdout.flush()
    except BrokenPipeError:
        rc = 0
    try:
        sys.stdout.close()
    except BrokenPipeError:
        rc = 0
    # インタプリタ終了時の stdout flush で BrokenPipe が「Exception ignored」にならないよう閉じる
    sys.exit(rc)
