#!/usr/bin/env python3
"""
렌더한 다이어그램을 웹앱 공개 폴더로 복사합니다.

흐름:
  1. src/<이름>.py 를 쓴다                      (이름은 m09-lambda-invoke 처럼 모듈 접두어 + 소문자·하이픈)
  2. ./render.sh check <이름>                   라벨 한·영 누락 점검
  3. ./render.sh render <이름> --mode all       out/ 에 both·ko·en PNG·SVG 생성
  4. 눈으로 확인(docs/style-guide.md 4-13)
  5. python3 pipeline/diagrams/publish.py <이름>   out/<이름>.ko.png, .en.png → webapp/public/diagrams/

사이트는 로케일마다 한 가지 언어만 보여 주므로 `ko` 와 `en` 모드 PNG 만 복사합니다.
`both` 모드 결과와 SVG 는 복사하지 않습니다(PNG 가 정본이고 SVG 는 보조입니다).
마크다운에서는 한국어 문서에 `![설명](/diagrams/<이름>.ko.png)`, 영어 문서에
`![description](/diagrams/<이름>.en.png)` 를 씁니다. 게이트(validate.py)가 파일 존재, 설명,
언어 접미사를 검사하고 check_parity.py 가 ko·en 이 같은 그림을 같은 순서로 쓰는지 봅니다.

사용:
  python3 pipeline/diagrams/publish.py m09-lambda-invoke [다른 이름...]
  python3 pipeline/diagrams/publish.py --all       # src/ 의 모든 그림

exit: 0 성공 / 1 렌더 결과가 없거나 비정상 / 2 사용법 오류
"""

from __future__ import annotations

import re
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
OUT = HERE / "out"
DEST = HERE.parent.parent / "webapp" / "public" / "diagrams"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LOCALES = ("ko", "en")


def png_size(path: Path) -> tuple[int, int]:
    """PNG 헤더에서 (폭, 높이)를 읽습니다. 헤더가 아니면 (0, 0)."""
    data = path.read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return 0, 0
    return struct.unpack(">II", data[16:24])


def publish(name: str) -> list[str]:
    problems: list[str] = []
    if not NAME_RE.match(name):
        return [f"{name}: 이름은 소문자·숫자·하이픈만 씁니다"]
    if not (SRC / f"{name}.py").is_file():
        return [f"{name}: src/{name}.py 가 없습니다"]
    DEST.mkdir(parents=True, exist_ok=True)
    for locale in LOCALES:
        source = OUT / f"{name}.{locale}.png"
        if not source.is_file():
            problems.append(
                f"{name}: out/{source.name} 가 없습니다 (./render.sh render {name} --mode all)"
            )
            continue
        width, height = png_size(source)
        if width < 400 or height < 100:
            problems.append(f"{name}: {source.name} 크기가 비정상입니다 ({width}x{height})")
            continue
        shutil.copyfile(source, DEST / source.name)
        print(f"  {source.name}  {width}x{height}  {source.stat().st_size // 1024}KB → webapp/public/diagrams/")
    return problems


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = sorted(p.stem for p in SRC.glob("*.py")) if "--all" in sys.argv else args
    if not names:
        print(__doc__)
        return 2
    problems: list[str] = []
    for name in names:
        problems += publish(name)
    for problem in problems:
        print(f"[오류] {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
