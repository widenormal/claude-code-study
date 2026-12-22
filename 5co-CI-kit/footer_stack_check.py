#!/usr/bin/env python3
"""
footer_stack_check.py — CIスライドHTMLのフッター版スタック検品

規定（SLIDE_DESIGN_GUIDELINES §5.5 / V3.2_FORMAT）:
  コピーライトの左側に CIキット版・Shelpha版・Template版を出す。
  ci_head.py 経由で組んだデッキは style 内に footer stack 注入が必須。
  Shelpha 版ラベルは顧客向けデッキも含めて出す（若松さん決定 2026-11-03・v3.14.2＝
  11-02 に外した v3.14.1 を戻した）。伏せると決めた案件だけ ci_head --no-shelpha で外し、
  ci-gates.sh --ban-shelpha と対で使う。他の仕入れ先名の混入検査は vocab_check.py（HTML全文）。

使い方:
  python3 footer_stack_check.py <deck.html> [<deck.html> …]
  python3 footer_stack_check.py --warn-only <deck.html>   # 所見あっても exit 0
  python3 footer_stack_check.py --selftest

終了: 0=OK（または warn-only） / 1=不足 / 2=引数誤り
  STACK_EMPTY（v3.18.1）: HTML に焼き込まれた版スタックの CI／Template の値が空・「—」・「-」なら
  --warn-only でも exit 1（kit を template の外へコピーして manifest が見えないまま組んだデッキが
  「CI v3.18.0 · Template —」で配られた事故の回収・2026-11-08）。
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

KIT = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))
import ci_head  # noqa: E402


_LABEL = re.compile(r'CI (\S*)(?: · Shelpha (\S*))? · Template ([^"<·\s]*)')
_EMPTY = {"", "—", "-", "–", "?"}


def empty_version_issues(text: str, path: str) -> list[str]:
    """HTML に実際に焼き込まれた版スタックの値を見る（kit 側の現在値ではなく出力そのもの）。"""
    issues = []
    for m in _LABEL.finditer(text):
        ci, _sh, tpl = m.groups()
        if ci.strip() in _EMPTY or not ci.startswith("v"):
            issues.append(f"{path}: STACK_EMPTY 版スタックの CI 版が空: {m.group(0)!r}")
        if tpl.strip() in _EMPTY:
            issues.append(f"{path}: STACK_EMPTY 版スタックの Template 版が空: {m.group(0)!r}"
                          "（template-manifest.json が見える場所の kit で組み直す）")
    return sorted(set(issues))


def created_issues(text: str, path: str) -> list[str]:
    labels = [label for label in ci_head.footer_contents(text) if "作成日" in label]
    fix = "ci_head.py --apply-created"
    if not labels:
        return [f"{path}: CREATED_MISSING フッターの作成日がありません。{fix} で追加してください"]
    if sum(label.count("作成日") for label in labels) != 1:
        return [f"{path}: CREATED_INVALID フッターの作成日が複数あります"]
    try:
        value = ci_head.footer_created(labels[0])["value"]
    except ValueError:
        return [f"{path}: CREATED_INVALID 作成日時が不正です（作成日 YYYY-MM-DD HH:MM JST）"]
    if not value.endswith(" JST"):
        return [f"{path}: CREATED_TIME_MISSING 作成日には時刻（HH:MM JST）も必要です。{fix} で補ってください"]
    return []


class _Deck(HTMLParser):
    """表紙の指定要素ごとに、子要素を含む文字列を拾う。"""
    def __init__(self):
        super().__init__()
        self.regular = self.cm_field = False
        self.sections = []
        self.covers = []
        self.tag = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if tag in ("html", "body") and attrs.get("data-deck-type") == "regular-meeting":
            self.regular = True
        if "slide" in classes and "cm-field" in classes:
            self.cm_field = True
        if not self.regular:
            return
        if tag == "section":
            cover = "cover-full" in classes and "pd-divider" not in classes
            self.sections.append(cover)
            if cover:
                self.covers.append([])
        elif self.sections and self.sections[-1] and "cover-next-meeting" in classes and not self.tag:
            self.covers[-1].append("")
            self.tag = tag
        if tag == self.tag:
            self.depth += 1

    def handle_data(self, data):
        if self.tag:
            self.covers[-1][-1] += data

    def handle_endtag(self, tag):
        if tag == self.tag:
            self.depth -= 1
            if not self.depth:
                self.tag = None
        if tag == "section" and self.sections:
            self.sections.pop()
            self.tag, self.depth = None, 0

    def meeting_issues(self, path: str) -> list[str]:
        if not self.regular:
            return []
        issues = []
        # 表紙・要素ごとに判定する。旧表記「未確定」は「未定」と認めず欠落扱い。
        for lines in self.covers or [[]]:
            for line in lines or [""]:
                span, _, date = line.partition("｜")
                if re.fullmatch(r"開催スパン\s*[:：]\s*未定", span.strip()):
                    issues.append(f"{path}: MEETING_SPAN_UNDECIDED 開催スパンは未定のまま依頼者へ確認してください")
                elif span.strip() not in ("週次", "週次定例", "隔週定例", "月次定例"):
                    issues.append(f"{path}: MEETING_SPAN_MISSING 表紙の .cover-next-meeting に開催スパンが必要です")
                # 月日だけの旧形式でも、月日は独立して検査する。
                value = date if "｜" in line else line
                if re.fullmatch(r"次回定例会\s*[:：]\s*未定", value.strip()):
                    issues.append(f"{path}: NEXT_MEETING_UNDECIDED 次回定例会の日付は未定のまま依頼者へ確認してください")
                elif not re.fullmatch(r"次回定例会\s*[:：]\s*(?:0?[1-9]|1[0-2])月(?:0?[1-9]|[12][0-9]|3[01])日", value.strip()):
                    issues.append(f"{path}: NEXT_MEETING_MISSING 表紙の .cover-next-meeting に「次回定例会：M月D日」が必要です")
        return issues


def check_html(text: str, path: str) -> list[str]:
    issues = []
    has_ci_head = bool(re.search(r"5co-CI ci_head v[\d.]+", text))
    has_stack_css = "footer stack" in text and "CI " in text and "Template " in text
    has_stack_html = bool(re.search(r'class=["\']ci-stack["\']', text))
    if has_ci_head and not (has_stack_css or has_stack_html):
        issues.append(f"{path}: ci_head 経由なのにフッター版スタック（CI / Shelpha / Template）が無い")
    if has_stack_css or has_stack_html:
        # 実値が解決できているか（プレースホルダだけの嘘は許すが、空は不可）
        label = ci_head.footer_stack_label()
        if "CI " not in label or "Template " not in label:
            issues.append(f"{path}: footer_stack_label が不正: {label!r}")
    deck = _Deck()
    deck.feed(text)
    deck.close()
    issues.extend(created_issues(text, path))
    if deck.cm_field and not ci_head.has_cm_footer_z(text):
        issues.append(f"{path}: CREATED_MISSING 表紙・中扉のフッターが隠れます。ci_head.py --apply-created で修正してください")
    issues.extend(deck.meeting_issues(path))
    return issues + empty_version_issues(text, path)


def selftest() -> int:
    ok = True
    label = ci_head.footer_stack_label()
    assert label.startswith("CI "), label
    assert "Template" in label, label
    assert "Shelpha" in label, f"版スタックに Shelpha 版を出す（若松さん決定 2026-11-03）: {label}"
    assert "Shelpha" not in ci_head.footer_stack_label(shelpha=False), "--no-shelpha で外せる"
    assert "Shelpha" in ci_head.footer_stack_label(internal=True), "--internal は既定と同じ（名残の別名）"
    assert "Shelpha" in ci_head.footer_stack_css(), ci_head.footer_stack_css()
    assert "Shelpha" not in ci_head.footer_stack_css(shelpha=False), ci_head.footer_stack_css(shelpha=False)
    css = ci_head.footer_stack_css()
    assert "footer stack" in css and "All rights reserved" in css
    # synthetic HTML
    good = f"<style>/* 5co-CI ci_head v3.10 — x */\n{css}\n</style>"
    bad = "<style>/* 5co-CI ci_head v3.10 — x */\n.slide::before{content:\"© only\";}</style>"
    if check_html(good, "good.html"):
        print("SELFTEST FAIL: good should pass"); ok = False
    if not check_html(bad, "bad.html"):
        print("SELFTEST FAIL: bad should fail"); ok = False
    dash = good.replace(f"Template {ci_head.template_version()}", "Template —")
    if not empty_version_issues(dash, "dash.html") or empty_version_issues(good, "good.html"):
        print("SELFTEST FAIL: Template — は STACK_EMPTY"); ok = False
    stamp = "作成日 2026-12-22 15:40 JST"
    base = f'<style>{ci_head.footer_stack_css(created="2026-12-22 15:40")}</style>'
    cover = '<section class="slide cm-field cover-full"><p class="cover-next-meeting">隔週定例｜次回定例会：<b>12月31日</b></p></section>'
    regular = base + '<body data-deck-type="regular-meeting">' + cover
    before = base.replace(f"  ·  {stamp}", "").replace("©", f"{stamp} · ©")
    date_only = before.replace(" 15:40 JST", "")
    for source in (date_only, before, before.replace(" JST", "")):
        if ci_head.apply_created(source, "2026-12-22 15:40") != before:
            print("SELFTEST FAIL: コピーライト前の作成日時の補完・再適用")
            ok = False
    for html, code in [
        (date_only, "CREATED_TIME_MISSING"),
        (before, None),
        (before.replace(" JST", ""), "CREATED_TIME_MISSING"),
        (before.replace("15:40", "25:00"), "CREATED_INVALID"),
        (before.replace("©", f"© · {stamp}"), "CREATED_INVALID"),
        (base.replace(stamp, ""), "CREATED_MISSING"),
        (base.replace(" 15:40 JST", ""), "CREATED_TIME_MISSING"),
        (base.replace("2026-12-22", "2026-02-29"), "CREATED_INVALID"),
        (base.replace("15:40", "24:00"), "CREATED_INVALID"),
        (base.replace(stamp, stamp * 2), "CREATED_INVALID"),
        (regular.replace(ci_head.CM_FOOTER_Z, ""), "CREATED_MISSING"),
    ]:
        found = check_html(html, "test.html")
        if (code is None and found) or (code and not any(code in i for i in found)):
            print(f"SELFTEST FAIL: expected {code}, got {found}")
            ok = False
    missing = ["MEETING_SPAN_MISSING", "NEXT_MEETING_MISSING"]
    undecided = ["MEETING_SPAN_UNDECIDED", "NEXT_MEETING_UNDECIDED"]
    unknown_span = regular.replace("隔週定例", "開催スパン：未定")
    for html, expected in [
        (regular, []),
        (regular.replace("<body", "<html").replace("12月31日", "1月1日"), []),
        (regular.replace("隔週定例", "週次"), []),
        (regular.replace("隔週定例", "週次定例"), []),
        (regular.replace("隔週定例", "月次定例"), []),
        (unknown_span, ["MEETING_SPAN_UNDECIDED"]),
        (unknown_span.replace("開催スパン：", "開催スパン:"), ["MEETING_SPAN_UNDECIDED"]),
        (regular.replace("12月31日", "未定"), ["NEXT_MEETING_UNDECIDED"]),
        (unknown_span.replace("12月31日", "未定"), undecided),
        (regular.replace("隔週定例｜", ""), ["MEETING_SPAN_MISSING"]),
        (regular.replace("次回定例会", "開催日"), ["NEXT_MEETING_MISSING"]),
        (regular.replace("12月31日", ""), ["NEXT_MEETING_MISSING"]),
        (regular.replace("12月31日", "13月1日"), ["NEXT_MEETING_MISSING"]),
        (regular.replace("12月31日", "1月32日"), ["NEXT_MEETING_MISSING"]),
        (regular.replace(cover, ""), missing),
        (regular.replace("cover-next-meeting", "other"), missing),
        (regular.replace("cover-full", "cover-full pd-divider"), missing),
        (regular + cover.replace("cover-full", "cover-full pd-divider").replace("12月31日", "未定"), []),
        (regular + cover.replace("cover-next-meeting", "other"), missing),
        (base + cover.replace("12月31日", "未定"), []),
    ]:
        found = check_html(html, "test.html")
        if [issue.split()[1] for issue in found] != expected:
            print(f"SELFTEST FAIL: expected {expected}, got {found}")
            ok = False
    print("footer_stack_check.py --selftest:", "OK" if ok else "FAIL")
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return selftest()
    warn_only = "--warn-only" in argv
    files = [a for a in argv if not a.startswith("-")]
    if not files:
        print("使い方: footer_stack_check.py <deck.html>…", file=sys.stderr)
        return 2
    issues, hard = [], False
    for f in files:
        path = Path(f)
        if not path.is_file():
            issues.append(f"{f}: ファイルが無い")
            continue
        found = check_html(path.read_text(encoding="utf-8", errors="replace"), f)
        hard = hard or any("STACK_EMPTY" in i for i in found)
        issues.extend(found)
    if not issues:
        print(f"{files[0]}: OK" if len(files) == 1 else f"{len(files)} files: OK")
        return 0
    for i in issues:
        print(i)
    print(f"{files[0]}: NG" if len(files) == 1 else "NG")
    return 1 if hard or not warn_only else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
