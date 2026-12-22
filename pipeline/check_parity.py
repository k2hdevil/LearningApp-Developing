#!/usr/bin/env python3
"""
한국어본과 영어본의 구조가 1:1인지 검사합니다.

content-rules 1장 3단계(번역)는 "사실을 추가하거나 바꾸지 않는다. 인용 URL은 동일하게
유지한다. 장 구조와 표를 1:1로 맞춘다" 입니다. 윤문(영어)도 같은 조건을 지켜야 합니다.
이 스크립트는 그 조건을 기계적으로 확인합니다. 문장 내용이 같은지는 보지 않습니다.

비교 항목:
  헤딩     수준과 번호 접두어("3.7"), 🆕/🔄 유무를 순서대로
  표       표마다 행 수와 첫 행의 열 수(파이프 수)
  코드     코드 블록 수와 언어 태그
  출처     출처 줄(`> — 출처:` / `> — Source:`)의 URL 목록(순서 포함)
  링크     본문 http(s) 링크 URL 다중 집합
  표기     🆕 / 🔄 기호 총개수
  그림     `![설명](/diagrams/<이름>.<ko|en>.png)` 의 순서별 이름(언어 접미사 제외)

사용:
  python3 pipeline/check_parity.py                       # 영어본이 있는 모든 모듈
  python3 pipeline/check_parity.py M05-Storage1_Summary  # 한 모듈

exit: 0 일치 / 1 불일치 / 2 입력 오류
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "webapp" / "public" / "content"
EN_DIR = CONTENT_DIR / "en"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
NUMBER_RE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s")
FENCE_RE = re.compile(r"^```(.*)$")
SOURCE_RE = re.compile(r"^>\s*—\s*(?:출처|Source)\s*:.*?\((https?://[^)\s]+)\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((https?://[^)\s]+)\)")
# 다이어그램 이미지: ![설명](/diagrams/<이름>.<ko|en>.png)
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\((/diagrams/[^)\s]+)\)")
IMAGE_LOCALE_RE = re.compile(r"\.(ko|en)\.png$")


def structure(path: Path) -> dict:
    """문서 하나의 구조 요약을 만듭니다. 코드 블록 안은 헤딩·표·링크로 세지 않습니다."""
    in_fence = False
    headings: list[tuple[int, str, bool, bool, int]] = []
    fences: list[tuple[str, int]] = []
    tables: list[list[int]] = []
    current_table: list[int] | None = None
    sources: list[tuple[str, int]] = []
    links: Counter[str] = Counter()
    marks: Counter[str] = Counter()
    images: list[tuple[str, int]] = []

    for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), start=1):
        fence = FENCE_RE.match(line)
        if fence:
            if not in_fence:
                fences.append((fence.group(1).strip(), number))
            in_fence = not in_fence
            current_table = None
            continue
        if in_fence:
            continue

        heading = HEADING_RE.match(line)
        if heading:
            text = heading.group(2)
            prefix = NUMBER_RE.match(text)
            headings.append(
                (len(heading.group(1)), prefix.group(1) if prefix else "",
                 "🆕" in text, "🔄" in text, number)
            )

        if line.lstrip().startswith("|"):
            if current_table is None:
                current_table = [0, line.count("|"), number]
                tables.append(current_table)
            current_table[0] += 1
        else:
            current_table = None

        source = SOURCE_RE.match(line)
        if source:
            sources.append((source.group(1), number))
        links.update(LINK_RE.findall(line))
        for image in IMAGE_RE.finditer(line):
            images.append((image.group(2), number))
        marks["🆕"] += line.count("🆕")
        marks["🔄"] += line.count("🔄")

    return {
        "headings": headings,
        "fences": fences,
        "tables": [tuple(t) for t in tables],
        "sources": sources,
        "links": links,
        "marks": marks,
        "images": images,
    }


def _describe_heading(h: tuple) -> str:
    level, prefix, new, changed, _ = h
    tags = ("🆕" if new else "") + ("🔄" if changed else "")
    return f"{'#' * level} {prefix or '(번호 없음)'} {tags}".rstrip()


def compare(ko_path: Path, en_path: Path) -> list[str]:
    """두 문서의 구조 차이를 사람이 읽을 문장 목록으로 돌려줍니다. 빈 목록이면 일치."""
    ko, en = structure(ko_path), structure(en_path)
    problems: list[str] = []

    # 헤딩: 줄 번호를 뺀 값으로 비교하고, 처음 어긋난 곳만 보고합니다.
    # 하나가 어긋나면 그 뒤가 모두 밀리므로 전부 나열하면 읽을 수 없습니다.
    if len(ko["headings"]) != len(en["headings"]):
        problems.append(f"헤딩 수가 다릅니다: ko {len(ko['headings'])} / en {len(en['headings'])}")
    for a, b in zip(ko["headings"], en["headings"]):
        if a[:4] != b[:4]:
            problems.append(
                f"헤딩이 어긋납니다: ko L{a[4]} '{_describe_heading(a)}' / "
                f"en L{b[4]} '{_describe_heading(b)}'"
            )
            break

    if len(ko["tables"]) != len(en["tables"]):
        problems.append(f"표 수가 다릅니다: ko {len(ko['tables'])} / en {len(en['tables'])}")
    for a, b in zip(ko["tables"], en["tables"]):
        if a[:2] != b[:2]:
            problems.append(
                f"표 모양이 다릅니다: ko L{a[2]} {a[0]}행·구분자 {a[1]}개 / "
                f"en L{b[2]} {b[0]}행·구분자 {b[1]}개"
            )
            break

    ko_tags = [f[0] for f in ko["fences"]]
    en_tags = [f[0] for f in en["fences"]]
    if ko_tags != en_tags:
        detail = next(
            (f"ko L{a[1]} '{a[0]}' / en L{b[1]} '{b[0]}'"
             for a, b in zip(ko["fences"], en["fences"]) if a[0] != b[0]),
            f"ko {len(ko_tags)}개 / en {len(en_tags)}개",
        )
        problems.append(f"코드 블록이 다릅니다: {detail}")

    ko_src = [s[0] for s in ko["sources"]]
    en_src = [s[0] for s in en["sources"]]
    if ko_src != en_src:
        only_ko = sorted(set(ko_src) - set(en_src))
        only_en = sorted(set(en_src) - set(ko_src))
        if only_ko or only_en:
            for url in only_ko:
                problems.append(f"출처가 ko 에만 있습니다: {url}")
            for url in only_en:
                problems.append(f"출처가 en 에만 있습니다: {url}")
        else:
            problems.append(
                f"출처 줄의 수나 순서가 다릅니다: ko {len(ko_src)}개 / en {len(en_src)}개"
            )

    if ko["links"] != en["links"]:
        for url, count in sorted((ko["links"] - en["links"]).items()):
            problems.append(f"본문 링크가 ko 에 {count}번 더 있습니다: {url}")
        for url, count in sorted((en["links"] - ko["links"]).items()):
            problems.append(f"본문 링크가 en 에 {count}번 더 있습니다: {url}")

    # 그림: 개수와 순서별 이름이 같아야 합니다. 이름은 언어 접미사(.ko.png / .en.png)를 뺀 값입니다.
    ko_img = [IMAGE_LOCALE_RE.sub("", src) for src, _ in ko["images"]]
    en_img = [IMAGE_LOCALE_RE.sub("", src) for src, _ in en["images"]]
    if ko_img != en_img:
        problems.append(f"그림이 다릅니다: ko {ko_img} / en {en_img}")
    for src, number in ko["images"]:
        if not src.endswith(".ko.png"):
            problems.append(f"ko L{number}: 그림 {src} 는 .ko.png 여야 합니다")
    for src, number in en["images"]:
        if not src.endswith(".en.png"):
            problems.append(f"en L{number}: 그림 {src} 는 .en.png 여야 합니다")

    for mark in ("🆕", "🔄"):
        if ko["marks"][mark] != en["marks"][mark]:
            problems.append(
                f"{mark} 개수가 다릅니다: ko {ko['marks'][mark]} / en {en['marks'][mark]}"
            )

    return problems


def pairs(name: str | None) -> list[tuple[Path, Path]]:
    """검사할 (한국어, 영어) 쌍. 영어본이 없는 모듈은 번역 전이므로 건너뜁니다."""
    if name:
        ko = CONTENT_DIR / f"{name.removesuffix('.md')}.md"
        return [(ko, EN_DIR / ko.name)]
    return [(ko, EN_DIR / ko.name) for ko in sorted(CONTENT_DIR.glob("M*.md"))
            if (EN_DIR / ko.name).is_file()]


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    targets = pairs(args[0] if args else None)
    if not targets:
        print("[오류] 비교할 파일이 없습니다", file=sys.stderr)
        return 2

    failed = 0
    for ko, en in targets:
        if not ko.is_file() or not en.is_file():
            print(f"[오류] 없는 파일: {ko if not ko.is_file() else en}", file=sys.stderr)
            return 2
        problems = compare(ko, en)
        print(f"=== {ko.name} (ko ↔ en) ===")
        if problems:
            failed += 1
            print(f"  불일치 ({len(problems)}건)")
            for problem in problems:
                print(f"  {problem}")
        else:
            print("  일치")

    print(f"\n{len(targets)}개 모듈 · 일치 {len(targets) - failed} · 불일치 {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
