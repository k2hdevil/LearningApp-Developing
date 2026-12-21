#!/usr/bin/env python3
"""긴 마크다운을 2단계 제목(## ) 단위로 나누고(split) 윤문 뒤 다시 합친다(join).

이 프로젝트(Asiana-IDT 교재)용 추가 스크립트다. 업스트림 im-not-ai에는 없다.
업스트림 청크기(prepare_monolith_input.py --chunk)는 모든 제목에서 강제로 자르기 때문에
제목이 100개 넘는 강의 노트(lecture.md)는 청크 189개가 나온다. 교재는 ## 절 하나가
한 호흡이므로 절 단위로 나눠 절마다 윤문 1콜을 쓴다(진단은 전체 1콜을 공유).

split:
  --in 01_input.txt --out-dir sections/ [--level 2] [--max-chars 12000]
  sections/NN/01_input.txt 를 만들고 sections/manifest.json 에 순서·제목·글자수를 기록한다.
  첫 ## 앞의 머리말은 00번 절이 된다. --max-chars 를 넘는 절은 ### 에서 한 번 더 나눈다(그래도 넘으면 경고).
join:
  --out-dir sections/ --out final.md [--name final.md]
  각 절 폴더의 --name 파일(기본 final.md)을 manifest 순서대로 이어 붙인다. 절 파일이 없으면 exit 2.
  <!-- HUMANIZE-SUMMARY --> 블록은 합칠 때 제거하고 sections/summaries.md 에 모아 둔다.

exit: 0 정상 / 2 절 파일 누락 / 3 입력 오류
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SUMMARY_RE = re.compile(r"\n*<!--\s*HUMANIZE-SUMMARY\s*-->.*?(?:<!--\s*/HUMANIZE-SUMMARY\s*-->|\Z)", re.S)


def _heading_re(level: int) -> re.Pattern[str]:
    return re.compile(rf"^#{{{level}}} (?!#)", re.M)


def _split_at(text: str, level: int) -> list[str]:
    starts = [m.start() for m in _heading_re(level).finditer(text)]
    if not starts:
        return [text]
    bounds = [0] + starts + [len(text)]
    parts = [text[a:b] for a, b in zip(bounds, bounds[1:])]
    return [p for p in parts if p != ""]


def split(text: str, out_dir: Path, level: int, max_chars: int) -> dict:
    parts = _split_at(text, level)
    pieces: list[tuple[str, str]] = []
    warnings: list[str] = []
    for p in parts:
        if len(p) > max_chars and level < 6:
            subs = _split_at(p, level + 1)
            if len(subs) > 1:
                for s in subs:
                    if len(s) > max_chars:
                        warnings.append(f"{len(s)}자 절이 상한 {max_chars}을 넘음: {s.splitlines()[0][:50]!r}")
                    pieces.append((s.splitlines()[0][:80] if s.strip() else "", s))
                continue
            warnings.append(f"{len(p)}자 절이 상한 {max_chars}을 넘음(하위 제목 없음): {p.splitlines()[0][:50]!r}")
        pieces.append((p.splitlines()[0][:80] if p.strip() else "", p))

    out_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for i, (title, body) in enumerate(pieces):
        d = out_dir / f"{i:02d}"
        d.mkdir(exist_ok=True)
        (d / "01_input.txt").write_text(body, encoding="utf-8")
        entries.append({"index": i, "dir": d.name, "title": title, "chars": len(body)})
    manifest = {
        "version": 1,
        "level": level,
        "max_chars": max_chars,
        "total_chars": len(text),
        "count": len(entries),
        "sections": entries,
        "warnings": warnings,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    return manifest


def join(out_dir: Path, name: str) -> tuple[str | None, str, list[str]]:
    manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
    missing: list[str] = []
    bodies: list[str] = []
    summaries: list[str] = []
    for e in manifest["sections"]:
        f = out_dir / e["dir"] / name
        if not f.is_file():
            missing.append(str(f))
            continue
        t = f.read_text(encoding="utf-8")
        m = SUMMARY_RE.search(t)
        if m:
            summaries.append(f"## 절 {e['index']:02d} {e['title']}\n{m.group(0).strip()}\n")
            t = t[: m.start()] + t[m.end():]
        bodies.append(t)
    if missing:
        return None, "", missing
    return "".join(bodies), "\n".join(summaries), []


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["split", "join"])
    ap.add_argument("--in", dest="inp")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--out")
    ap.add_argument("--name", default="final.md")
    ap.add_argument("--level", type=int, default=2)
    ap.add_argument("--max-chars", type=int, default=12000)
    a = ap.parse_args(argv)
    out_dir = Path(a.out_dir)

    if a.cmd == "split":
        if not a.inp or not Path(a.inp).is_file():
            print("split_sections: --in 파일이 필요", file=sys.stderr)
            return 3
        m = split(Path(a.inp).read_text(encoding="utf-8"), out_dir, a.level, a.max_chars)
        sizes = [e["chars"] for e in m["sections"]]
        print(f"split_sections: {m['count']}개 절 (총 {m['total_chars']}자, 최대 {max(sizes)}자) → {out_dir}/NN/01_input.txt")
        for w in m["warnings"]:
            print(f"  경고: {w}")
        return 0

    if not a.out:
        print("split_sections: join 에는 --out 이 필요", file=sys.stderr)
        return 3
    joined, summaries, missing = join(out_dir, a.name)
    if missing:
        print(f"split_sections: FAIL 절 파일 누락 {len(missing)}개: {missing[:5]}", file=sys.stderr)
        return 2
    Path(a.out).write_text(joined, encoding="utf-8")
    if summaries:
        (out_dir / "summaries.md").write_text(summaries, encoding="utf-8")
    print(f"split_sections: join OK — {len(joined)}자 → {a.out}" + (f" (summary {out_dir}/summaries.md)" if summaries else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
