#!/usr/bin/env python3
"""
집계 수치가 근거 파일과 맞는지 검사합니다.

README.md 와 M16(교재에 없던 것과 바뀐 것)은 facts/ 의 건수를 사람이 옮겨 적은 문서입니다.
재검증으로 항목이 늘거나 상태가 바뀌면 이 수치가 조용히 어긋납니다. 이 스크립트는
facts/ 에서 수치를 다시 계산해 문서에 적힌 값과 비교합니다.

검사 항목:
  1. M16 2.1 표(ko·en)의 모듈별 건수 = deprecations/MNN.yaml 의 상태별 건수
  2. README.md 의 '근거 기록 N건' = citations/*.json 항목 수
  3. README.md 의 '교재 대비 변경 사항 N건 (교재 오류 · 변경 · 비권장 · 지원 종료)'
  4. README.md 의 '출처 인용 본문 N건 (로케일별 M건)' = 본문 출처 줄 수
  5. 모듈마다 ko·en 출처 줄 수가 같은지는 check_parity.py 가 봅니다(여기서는 보지 않음)

사용:
  python3 pipeline/check_consistency.py          # 불일치만 출력
  python3 pipeline/check_consistency.py --stats  # 계산한 수치 전체 출력

exit: 0 일치 / 1 불일치
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "webapp" / "public" / "content"
FACTS_DIR = Path(__file__).resolve().parent / "facts"
README = ROOT / "README.md"

STATES = ("incorrect", "changed", "discouraged", "ended")
SOURCE_RE = re.compile(r"^\s*>\s*—\s*(?:출처|Source)\s*:.*\]\(https?://")
# M16 2.1 표 행: | M01 과정 개요 | 13 | 8 | 4 | 1 | 0 |
M16_ROW_RE = re.compile(r"^\|\s*(M\d\d)\b[^|]*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|")


def number(text: str) -> int:
    return int(text.replace(",", ""))


def deprecation_counts() -> dict[str, Counter]:
    counts: dict[str, Counter] = {}
    for path in sorted((FACTS_DIR / "deprecations").glob("M*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        counter: Counter = Counter()
        for item in data.get("items", []):
            counter[item.get("state") or item.get("status")] += 1
        counts[path.stem] = counter
    return counts


def citation_count() -> int:
    return sum(
        len(json.loads(p.read_text(encoding="utf-8")).get("citations", []))
        for p in (FACTS_DIR / "citations").glob("*.json")
    )


def source_lines(directory: Path) -> int:
    total = 0
    for path in directory.glob("M*.md"):
        in_fence = False
        for line in path.read_text(encoding="utf-8").split("\n"):
            if line.startswith("```"):
                in_fence = not in_fence
            elif not in_fence and SOURCE_RE.match(line):
                total += 1
    return total


def check_m16(counts: dict[str, Counter]) -> list[str]:
    problems: list[str] = []
    for locale, path in (("ko", CONTENT_DIR / "M16-NewFeatures_Summary.md"),
                         ("en", CONTENT_DIR / "en" / "M16-NewFeatures_Summary.md")):
        if not path.is_file():
            continue
        seen: set[str] = set()
        for line in path.read_text(encoding="utf-8").split("\n"):
            row = M16_ROW_RE.match(line)
            if not row or row.group(1) in seen:
                continue
            module = row.group(1)
            seen.add(module)
            written = tuple(int(row.group(i)) for i in range(2, 7))
            actual_counter = counts.get(module, Counter())
            actual = (sum(actual_counter.values()), *(actual_counter[s] for s in STATES))
            if written != actual:
                problems.append(
                    f"M16({locale}) 2.1 표 {module}: 문서 {written} / deprecations {actual} "
                    f"(총, 교재 오류, 변경, 비권장, 지원 종료)"
                )
        missing = sorted(set(counts) - seen)
        if missing:
            problems.append(f"M16({locale}) 2.1 표에 없는 모듈: {', '.join(missing)}")
    return problems


def check_readme(counts: dict[str, Counter], citations: int, ko_src: int, en_src: int) -> list[str]:
    if not README.is_file():
        return ["README.md 가 없습니다"]
    text = README.read_text(encoding="utf-8")
    problems: list[str] = []
    total = Counter()
    for counter in counts.values():
        total.update(counter)

    m = re.search(r"근거 기록[^|]*\|[^|]*?([\d,]+)\s*건", text)
    if m and number(m.group(1)) != citations:
        problems.append(f"README 근거 기록: 문서 {m.group(1)}건 / citations {citations}건")

    m = re.search(
        r"([\d,]+)\s*건\s*\(교재 오류\s*([\d,]+)\s*·\s*변경\s*([\d,]+)\s*·\s*비권장\s*([\d,]+)\s*·\s*지원 종료\s*([\d,]+)\)",
        text,
    )
    if m:
        written = tuple(number(g) for g in m.groups())
        actual = (sum(total.values()), *(total[s] for s in STATES))
        if written != actual:
            problems.append(f"README 교재 대비 변경 사항: 문서 {written} / deprecations {actual}")

    m = re.search(r"본문\s*([\d,]+)\s*건\s*\(로케일별\s*([\d,]+)\s*건", text)
    if m:
        if number(m.group(1)) != ko_src + en_src:
            problems.append(f"README 출처 인용 합계: 문서 {m.group(1)}건 / 본문 {ko_src + en_src}건")
        if ko_src != en_src or number(m.group(2)) != ko_src:
            problems.append(f"README 로케일별 출처: 문서 {m.group(2)}건 / ko {ko_src}건, en {en_src}건")
    return problems


def main() -> int:
    counts = deprecation_counts()
    citations = citation_count()
    ko_src = source_lines(CONTENT_DIR)
    en_src = source_lines(CONTENT_DIR / "en")

    if "--stats" in sys.argv:
        total = Counter()
        for counter in counts.values():
            total.update(counter)
        print(f"citations 항목: {citations}")
        print(f"deprecations: 총 {sum(total.values())} " + " ".join(f"{s} {total[s]}" for s in STATES))
        print(f"본문 출처 줄: ko {ko_src} / en {en_src}")
        for module, counter in counts.items():
            print(f"  {module}: 총 {sum(counter.values())} " + " ".join(f"{s} {counter[s]}" for s in STATES))

    problems = check_m16(counts) + check_readme(counts, citations, ko_src, en_src)
    for problem in problems:
        print(problem)
    print(f"집계 검사: 불일치 {len(problems)}건")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
