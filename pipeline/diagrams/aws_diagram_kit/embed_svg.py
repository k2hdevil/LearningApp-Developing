"""SVG 후처리: 아이콘 절대 경로 PNG 참조를 base64 data URI로 바꿔 자체 완결 SVG로 만듭니다.

diagrams가 만든 SVG는 아이콘을 설치 경로의 절대 경로(xlink:href="/home/.../resources/aws/...png")로
참조하므로 다른 PC에서 아이콘이 깨집니다. 표준 라이브러리만 씁니다.

SVG post-processing: replaces absolute-path icon PNG references with base64 data URIs.

사용: python -m aws_diagram_kit.embed_svg <name>.svg [...]
종료 코드: 0 성공 / 1 참조한 PNG를 찾지 못함(해당 SVG는 바꾸지 않음) / 2 사용법 오류
"""
import base64
import os
import re
import sys

# POSIX 절대 경로(/...)와 Windows 드라이브 경로(C:/...)
HREF_RE = re.compile(r'((?:xlink:)?href)="((?:[A-Za-z]:)?/[^"]+\.png)"')


def embed(svg_path):
    """성공하면 (True, 내장한 아이콘 종류 수), 실패하면 (False, 0)."""
    with open(svg_path, encoding="utf-8") as fh:
        text = fh.read()
    missing = []
    cache = {}

    def repl(m):
        attr, path = m.group(1), m.group(2)
        if path not in cache:
            if not os.path.isfile(path):
                missing.append(path)
                return m.group(0)
            with open(path, "rb") as img:
                cache[path] = base64.b64encode(img.read()).decode("ascii")
        return '%s="data:image/png;base64,%s"' % (attr, cache[path])

    new_text = HREF_RE.sub(repl, text)
    if missing:
        for p in sorted(set(missing)):
            sys.stderr.write("embed_svg: 아이콘 파일 없음: %s (%s)\n" % (p, svg_path))
        return False, 0
    with open(svg_path, "w", encoding="utf-8") as fh:
        fh.write(new_text)
    return True, len(cache)


def absolute_refs(svg_path):
    """SVG에 남은 절대 경로 href 개수(검증용)."""
    with open(svg_path, encoding="utf-8") as fh:
        return len(HREF_RE.findall(fh.read()))


def main(argv):
    if not argv:
        sys.stderr.write("사용법: python -m aws_diagram_kit.embed_svg <name>.svg [...]\n")
        return 2
    ok_all = True
    for p in argv:
        if not os.path.isfile(p):
            sys.stderr.write("embed_svg: SVG 없음: %s\n" % p)
            ok_all = False
            continue
        ok, n = embed(p)
        if ok:
            print("embed_svg: %s 아이콘 %d종 내장" % (p, n))
        ok_all = ok and ok_all
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
