#!/usr/bin/env python3
"""교재 마크다운에서 윤문 대상이 아닌 구간을 자리표시자로 바꾸고(mask), 윤문 뒤 되돌린다(unmask).

Asiana-IDT 교재용으로 만든 추가 스크립트를 Developing on AWS 정리 자료(LearningApp-Developing)에
맞게 고친 판이다. 업스트림 im-not-ai에는 없다.
업스트림 Do-NOT 목록(수치·고유명사·인용)은 프롬프트 규칙이라 확률적으로 샌다.
코드·출처·앵커는 한 글자만 바뀌어도 게이트(pipeline/validate.py)가 깨지므로 결정적으로 보호한다.

보호 대상(mask 순서대로):
  1. 펜스 코드 블록(``` ... ``` / ~~~ ... ~~~), 블록 전체
  2. 출처 인용 줄: `> — 출처: [제목](url)` / `> — Source: [title](url)` 줄 전체.
     게이트가 이 형식(em dash, 키워드, 콜론, 같은 줄의 링크)을 찾는다
  3. 헤딩 줄 전체(# ~ ######). 헤딩 글자가 바뀌면 앵커 슬러그가 바뀌어 목차·상호 참조가 깨진다
  4. HTML 주석 <!-- ... --> (VERIFY 마커 포함)
  5. 마크다운 표 구분선 줄(|---|---|)
  6. 인라인 코드 `...`
  7. HTML 태그와 꺾쇠 자리표시자(<a id>, <details>, <bucket-name>)
  8. 셸 변수 $AWS_REGION, ${BUCKET}
  9. 링크·이미지 목표: ](url) 와 ](#앵커) 의 목표 부분
 10. URL http(s)://
 11. 파일 경로: 슬래시를 포함하거나 ./ ~/ 로 시작하는 토큰, 또는 이름.확장자 꼴
 12. 표기 기호 🆕 🔄 (게이트가 섹션의 출처 필요 여부를 이 기호로 판정한다)
 13. 모듈 코드 M01~M17

자리표시자는 ⟦K17⟧ 형태다(U+27E6/U+27E7). 한글·영문·숫자가 아니라 윤문 모델이 지우거나
바꿀 가능성이 낮고, 지웠는지는 unmask가 전수 대조해 exit 2로 알린다.

사용:
  protect_markup.py mask   --in lecture.md --out 01_input.txt --map 00_protect.json
  protect_markup.py unmask --in final.md   --out lecture.humanized.md --map 00_protect.json
  protect_markup.py check  --in final.md   --map 00_protect.json      # 자리표시자 전수 확인만

exit: 0 정상 / 2 자리표시자 유실·중복(unmask·check) / 3 입력 오류
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

OPEN, CLOSE = "\u27e6", "\u27e7"  # ⟦ ⟧
PH_RE = re.compile(rf"{OPEN}K(\d+){CLOSE}")

# 순서가 의미 있다. 큰 구간(펜스)을 먼저 치환해야 그 안의 인라인 코드·경로가 따로 잡히지 않는다.
PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("fence", re.compile(r"^(```|~~~)[^\n]*\n.*?^\1[ \t]*$", re.M | re.S)),
    # 출처 줄은 표·목록 안이 아니라 인용문 한 줄로 둔다(content-rules 4장)
    ("source_line", re.compile(r"^[ \t]*>[ \t]*—[ \t]*(?:출처|Source)[ \t]*:[^\n]*$", re.M)),
    ("heading", re.compile(r"^#{1,6}[ \t]+[^\n]*$", re.M)),
    ("comment", re.compile(r"<!--.*?-->", re.S)),
    ("table_rule", re.compile(r"^\|?[ \t]*:?-{3,}:?[ \t]*(\|[ \t]*:?-{3,}:?[ \t]*)*\|?[ \t]*$", re.M)),
    ("inline_code", re.compile(r"`[^`\n]+`")),
    # HTML 태그와 꺾쇠 자리표시자. 인라인 코드 뒤에 둬야 `<bucket-name>` 이 중첩되지 않는다
    ("html_tag", re.compile(r"<[A-Za-z/][^<>\n]*>")),
    ("shell_var", re.compile(r"\$\{[A-Za-z_][A-Za-z0-9_]*\}|\$[A-Za-z_][A-Za-z0-9_]{1,}")),
    ("link_target", re.compile(r"(?<=\]\()[^)\s]+(?=\))")),
    ("url", re.compile(r"https?://[^\s)>\]]+")),
    ("path", re.compile(
        r"(?<![\w가-힣/])(?:\.{1,2}/|~/|/)?[\w.@-]+(?:/[\w.@*{}-]+)+/?"
        r"|(?<![\w가-힣/.])[\w-]+\.(?:md|tf|hcl|ya?ml|json|sh|py|ts|tsx|js|jsx|mjs|java|kt|cs|go|toml|txt|zip|png|svg|env|lock|cfg|ini|xml|html)(?![\w가-힣])",
    )),
    ("notation", re.compile(r"🆕|🔄")),
    ("module_code", re.compile(r"(?<![\w])M(?:0[1-9]|1[0-7])(?![\w])")),
]


def mask(text: str) -> tuple[str, dict]:
    store: dict[str, dict] = {}
    counter = [0]

    def sub(kind: str):
        def _r(m: re.Match[str]) -> str:
            counter[0] += 1
            key = f"{OPEN}K{counter[0]}{CLOSE}"
            store[key] = {"kind": kind, "text": m.group(0)}
            return key
        return _r

    out = text
    for kind, pat in PATTERNS:
        out = pat.sub(sub(kind), out)
    meta = {
        "version": 1,
        "count": len(store),
        "by_kind": _count_by_kind(store),
        "original_chars": len(text),
        "masked_chars": len(out),
        "placeholders": store,
    }
    return out, meta


def _count_by_kind(store: dict) -> dict[str, int]:
    c: dict[str, int] = {}
    for v in store.values():
        c[v["kind"]] = c.get(v["kind"], 0) + 1
    return dict(sorted(c.items()))


def _top_level_keys(meta: dict) -> set[str]:
    """본문에 직접 나타나야 하는 키. 다른 자리표시자 안에 중첩된 키는 제외한다."""
    store = meta["placeholders"]
    nested = {k for v in store.values() for k in PH_RE.findall(v["text"])}
    nested_keys = {f"{OPEN}K{n}{CLOSE}" for n in nested}
    return set(store) - nested_keys


def check(text: str, meta: dict) -> tuple[list[str], list[str]]:
    """반환: (유실된 키, 중복된 키)"""
    found = PH_RE.findall(text)
    keys_found = [f"{OPEN}K{n}{CLOSE}" for n in found]
    expected = _top_level_keys(meta)
    missing = sorted(expected - set(keys_found), key=_num)
    dup = sorted({k for k in keys_found if keys_found.count(k) > 1}, key=_num)
    unknown = sorted(set(keys_found) - expected, key=_num)
    return missing, dup + [f"unknown:{u}" for u in unknown]


def _num(k: str) -> int:
    m = PH_RE.search(k)
    return int(m.group(1)) if m else 0


def unmask(text: str, meta: dict) -> str:
    store = meta["placeholders"]

    def _r(m: re.Match[str]) -> str:
        key = m.group(0)
        return store[key]["text"] if key in store else key

    # 자리표시자 안에 자리표시자가 중첩될 수 있어(인라인 코드 안의 꺾쇠 등) 남은 것이 없을 때까지 반복한다
    for _ in range(len(PATTERNS) + 1):
        new = PH_RE.sub(_r, text)
        if new == text:
            break
        text = new
    return text


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["mask", "unmask", "check"])
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", dest="out")
    ap.add_argument("--map", dest="map", required=True)
    a = ap.parse_args(argv)

    src = Path(a.inp)
    if not src.is_file():
        print(f"protect_markup: 입력 파일 없음: {src}", file=sys.stderr)
        return 3
    text = src.read_text(encoding="utf-8")

    if a.cmd == "mask":
        if not a.out:
            print("protect_markup: mask 에는 --out 이 필요", file=sys.stderr)
            return 3
        masked, meta = mask(text)
        Path(a.out).write_text(masked, encoding="utf-8")
        Path(a.map).write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"protect_markup: mask {meta['count']}개 ({meta['by_kind']}) "
              f"{meta['original_chars']}자 → {meta['masked_chars']}자 → {a.out}")
        return 0

    meta = json.loads(Path(a.map).read_text(encoding="utf-8"))
    missing, dup = check(text, meta)
    if missing or dup:
        print(f"protect_markup: FAIL 자리표시자 유실 {len(missing)}개 {missing[:10]} / 중복·미상 {len(dup)}개 {dup[:10]}",
              file=sys.stderr)
        if a.cmd == "check" or not a.out:
            return 2
        # unmask 는 복원 가능한 것만 복원하고 실패로 끝낸다(검토용 산출물은 남긴다)
        Path(a.out).write_text(unmask(text, meta), encoding="utf-8")
        print(f"protect_markup: 부분 복원본을 {a.out} 에 썼다. 채택 금지, 유실 구간을 사람이 확인할 것", file=sys.stderr)
        return 2

    if a.cmd == "check":
        print(f"protect_markup: check OK — 자리표시자 {meta['count']}개 전부 보존")
        return 0

    Path(a.out).write_text(unmask(text, meta), encoding="utf-8")
    print(f"protect_markup: unmask OK — {meta['count']}개 복원 → {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
