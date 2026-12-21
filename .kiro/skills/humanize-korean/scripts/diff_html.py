#!/usr/bin/env python3
"""원본과 윤문본을 나란히 비교하는 단일 HTML 파일을 만든다.

이 프로젝트(Asiana-IDT 교재)용 추가 스크립트다. 업스트림 im-not-ai에는 없다.
줄 단위로 맞춘 뒤 바뀐 줄 안에서는 글자 단위로 다른 부분을 표시한다.
기본은 바뀐 곳 주변만 보여 주고, 버튼으로 전체를 펼칠 수 있다.

사용:
  diff_html.py --before 원본.md --after 윤문본.md --out diff.html [--title 제목] [--context 2]
  diff_html.py --pairs "원본1:윤문본1" "원본2:윤문본2" --out diff.html   # 여러 파일을 한 HTML에

exit: 0 정상 / 3 입력 오류
"""
from __future__ import annotations

import argparse
import difflib
import html
import sys
from pathlib import Path

CSS = """
:root{--add:#e6ffec;--add-s:#abf2bc;--del:#ffebe9;--del-s:#ffc0c0;--ctx:#fff;--line:#e5e7eb;--muted:#6b7280}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",Segoe UI,sans-serif;font-size:14px;line-height:1.6;color:#111;background:#f6f7f9}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);padding:10px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap;z-index:2}
header h1{font-size:16px;margin:0}
header .stat{color:var(--muted);font-size:13px}
header button{border:1px solid #d1d5db;background:#fff;border-radius:6px;padding:4px 10px;font-size:13px;cursor:pointer}
header button.on{background:#111;color:#fff;border-color:#111}
nav{padding:8px 20px;font-size:13px;color:var(--muted)}
nav a{margin-right:12px}
section.file{margin:16px 20px;background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden}
section.file h2{font-size:14px;margin:0;padding:10px 14px;background:#f9fafb;border-bottom:1px solid var(--line);font-weight:600}
section.file h2 small{color:var(--muted);font-weight:400;margin-left:8px}
table{width:100%;border-collapse:collapse;table-layout:fixed}
td{vertical-align:top;padding:3px 10px;border-bottom:1px solid #f1f2f4;word-break:break-word;white-space:pre-wrap}
td.n{width:48px;color:var(--muted);text-align:right;font-size:12px;user-select:none;padding-right:6px;background:#fafafa}
td.l{border-right:1px solid var(--line)}
tr.eq td.c{color:#374151}
tr.del td.l,tr.rep td.l{background:var(--del)}
tr.add td.r,tr.rep td.r{background:var(--add)}
mark.d{background:#ffb3ab;color:inherit;border-radius:2px;padding:0 1px}
mark.a{background:#8ee6a3;color:inherit;border-radius:2px;padding:0 1px}
tr.gap td{background:#f3f4f6;color:var(--muted);text-align:center;font-size:12px;padding:4px}
body.changed-only tr.eq.hide{display:none}
body:not(.changed-only) tr.gap{display:none}
tr.hunk-head td{background:#eef2ff;color:#3730a3;font-size:12px;padding:2px 10px}
"""

JS = """
const b=document.body,btn=document.getElementById('toggle');
btn.onclick=()=>{b.classList.toggle('changed-only');btn.classList.toggle('on');btn.textContent=b.classList.contains('changed-only')?'바뀐 곳만 보기: 켜짐':'바뀐 곳만 보기: 꺼짐';};
"""


def _esc(s: str) -> str:
    return html.escape(s, quote=False)


def _inline(a: str, b: str) -> tuple[str, str]:
    """두 줄의 글자 단위 차이를 <mark>로 감싼다."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    la, lb = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            la.append(_esc(a[i1:i2])); lb.append(_esc(b[j1:j2]))
        else:
            if i2 > i1:
                la.append(f'<mark class="d">{_esc(a[i1:i2])}</mark>')
            if j2 > j1:
                lb.append(f'<mark class="a">{_esc(b[j1:j2])}</mark>')
    return "".join(la), "".join(lb)


def _row(cls: str, ln: int | None, left: str, rn: int | None, right: str) -> str:
    l = "" if ln is None else str(ln)
    r = "" if rn is None else str(rn)
    return (f'<tr class="{cls}"><td class="n">{l}</td><td class="c l">{left}</td>'
            f'<td class="n">{r}</td><td class="c r">{right}</td></tr>')


def render_file(before: str, after: str, title: str, context: int) -> tuple[str, dict]:
    a = before.splitlines()
    b = after.splitlines()
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    rows: list[str] = []
    stats = {"del": 0, "add": 0, "rep": 0, "hunks": 0}
    ops = sm.get_opcodes()

    # 변경 블록 주변 context 줄만 보이게 하려고, 각 equal 블록에서 앞뒤 context 바깥은 hide 표시
    for k, (op, i1, i2, j1, j2) in enumerate(ops):
        if op == "equal":
            n = i2 - i1
            first = k == 0
            last = k == len(ops) - 1
            for t in range(n):
                keep_head = (not first) and t < context
                keep_tail = (not last) and t >= n - context
                hide = "" if (keep_head or keep_tail) else " hide"
                if t == (0 if first else context) and not (keep_head or keep_tail):
                    hidden = n - (0 if first else context) - (0 if last else context)
                    if hidden > 0:
                        rows.append(f'<tr class="gap"><td colspan="4">… 같은 줄 {hidden}개 …</td></tr>')
                rows.append(_row(f"eq{hide}", i1 + t + 1, _esc(a[i1 + t]), j1 + t + 1, _esc(b[j1 + t])))
            continue
        stats["hunks"] += 1
        if op == "replace":
            # 짝이 맞는 줄은 글자 단위 비교, 남는 줄은 삭제·추가로
            pairs = max(i2 - i1, j2 - j1)
            for t in range(pairs):
                la = a[i1 + t] if i1 + t < i2 else None
                lb = b[j1 + t] if j1 + t < j2 else None
                if la is not None and lb is not None:
                    hl, hr = _inline(la, lb)
                    rows.append(_row("rep", i1 + t + 1, hl, j1 + t + 1, hr)); stats["rep"] += 1
                elif la is not None:
                    rows.append(_row("del", i1 + t + 1, _esc(la), None, "")); stats["del"] += 1
                else:
                    rows.append(_row("add", None, "", j1 + t + 1, _esc(lb))); stats["add"] += 1
        elif op == "delete":
            for t in range(i1, i2):
                rows.append(_row("del", t + 1, _esc(a[t]), None, "")); stats["del"] += 1
        elif op == "insert":
            for t in range(j1, j2):
                rows.append(_row("add", None, "", t + 1, _esc(b[t]))); stats["add"] += 1

    changed = stats["rep"] + stats["del"] + stats["add"]
    anchor = _esc(title).replace("/", "-").replace(" ", "-")
    body = (f'<section class="file" id="{anchor}"><h2>{_esc(title)}'
            f'<small>원본 {len(a)}줄 · 윤문본 {len(b)}줄 · 바뀐 줄 {changed}개(수정 {stats["rep"]}, 삭제 {stats["del"]}, 추가 {stats["add"]}) · 변경 묶음 {stats["hunks"]}개</small></h2>'
            f'<table><colgroup><col style="width:48px"><col><col style="width:48px"><col></colgroup>'
            + "".join(rows) + "</table></section>")
    return body, {**stats, "changed": changed, "anchor": anchor}


def build(pairs: list[tuple[Path, Path, str]], title: str, context: int) -> str:
    sections, navs, total = [], [], 0
    for bf, af, name in pairs:
        sec, st = render_file(bf.read_text(encoding="utf-8"), af.read_text(encoding="utf-8"), name, context)
        sections.append(sec)
        navs.append(f'<a href="#{st["anchor"]}">{_esc(name)} ({st["changed"]})</a>')
        total += st["changed"]
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{_esc(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style></head>
<body class="changed-only">
<header><h1>{_esc(title)}</h1><span class="stat">파일 {len(pairs)}개 · 바뀐 줄 {total}개 · 왼쪽 원본, 오른쪽 윤문본. 빨강은 빠진 글자, 초록은 들어온 글자</span>
<button id="toggle" class="on">바뀐 곳만 보기: 켜짐</button></header>
<nav>{" ".join(navs)}</nav>
{"".join(sections)}
<script>{JS}</script></body></html>"""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--before")
    ap.add_argument("--after")
    ap.add_argument("--pairs", nargs="*", help='"원본:윤문본" 쌍 여러 개')
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="원본 ↔ 윤문본 비교")
    ap.add_argument("--context", type=int, default=2, help="바뀐 곳 앞뒤로 보여 줄 줄 수")
    a = ap.parse_args(argv)

    pairs: list[tuple[Path, Path, str]] = []
    if a.before and a.after:
        pairs.append((Path(a.before), Path(a.after), a.before))
    for p in a.pairs or []:
        if ":" not in p:
            print(f"diff_html: 쌍 형식 오류(원본:윤문본): {p}", file=sys.stderr); return 3
        bf, af = p.split(":", 1)
        pairs.append((Path(bf), Path(af), bf))
    if not pairs:
        print("diff_html: --before/--after 또는 --pairs 가 필요", file=sys.stderr); return 3
    for bf, af, _ in pairs:
        if not bf.is_file() or not af.is_file():
            print(f"diff_html: 파일 없음: {bf if not bf.is_file() else af}", file=sys.stderr); return 3

    Path(a.out).write_text(build(pairs, a.title, a.context), encoding="utf-8")
    print(f"diff_html: {len(pairs)}개 파일 비교 → {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
