"""aws-diagram-kit CLI (표준 라이브러리만 사용).

    python3 kit.py new <이름>
    python3 kit.py render [이름...] [--mode both|ko|en|all]
    python3 kit.py list
    python3 kit.py check [이름...]
    python3 kit.py clean

종료 코드: 0 성공 / 1 개별 렌더·후처리·라벨 점검 실패(나머지는 계속) / 2 도구 없음·사용법 오류
"""
import argparse
import ast
import datetime
import os
import re
import shutil
import string
import struct
import subprocess
import sys

from . import config, embed_svg, fonts
from .labels import MODES, WARN_PREFIX, mode_suffix

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, config.SOURCE_DIR)
OUT = os.path.join(ROOT, config.OUT_DIR)
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "new_diagram.py.tmpl")
RECORD = "RENDER.txt"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def say(msg):
    print("kit: " + msg)


def err(msg):
    sys.stderr.write("kit: " + msg + "\n")


# ---------------------------------------------------------------------------
# 환경 점검
# ---------------------------------------------------------------------------
def graphviz_version():
    """(전체 버전 줄, 주 버전 또는 None). dot이 없으면 (None, None)."""
    dot = shutil.which("dot")
    if not dot:
        return None, None
    proc = subprocess.run([dot, "-V"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    line = (proc.stdout or "").strip().splitlines()[0] if proc.stdout else ""
    m = re.search(r"version (\d+)\.", line)
    return line, (m.group(1) if m else None)


def runner():
    """그림 스크립트를 실행할 명령 앞부분. AWS_DIAGRAM_PYTHON이 있으면 그 인터프리터, 없으면 uv."""
    custom = os.environ.get("AWS_DIAGRAM_PYTHON", "").strip()
    if custom:
        return [custom]
    cmd = ["uv", "run", "--quiet", "--python", config.PYTHON_VERSION, "--with", "diagrams==" + config.DIAGRAMS_VERSION]
    for pkg in config.EXTRA_PACKAGES:
        cmd += ["--with", pkg]
    return cmd + ["python"]


def preflight():
    """(점검 결과 목록 [(이름, 통과, 설명)], 선택된 폰트 이름)."""
    results = []
    custom = os.environ.get("AWS_DIAGRAM_PYTHON", "").strip()
    if custom:
        ok = bool(shutil.which(custom)) or os.path.isfile(custom)
        results.append(("Python(AWS_DIAGRAM_PYTHON)", ok, custom if ok else "실행 파일을 찾지 못함: " + custom))
    else:
        uv = shutil.which("uv")
        results.append(("uv", bool(uv), uv or "없음"))
    line, major = graphviz_version()
    skip = os.environ.get("AWS_DIAGRAM_SKIP_GRAPHVIZ_VERSION") == "1"
    if line is None:
        results.append(("Graphviz dot", False, "없음"))
    elif major != config.GRAPHVIZ_MAJOR and not skip:
        results.append(("Graphviz %s.x" % config.GRAPHVIZ_MAJOR, False, "감지: " + line))
    else:
        results.append(("Graphviz %s.x" % config.GRAPHVIZ_MAJOR, True, line))
    name, why = fonts.find_font()
    results.append(("한글·영문 폰트", bool(name), "%s (%s)" % (name, why) if name else why))
    py_ok = sys.version_info >= (3, 8)
    results.append(("Python(kit 실행용) >= 3.8", py_ok, sys.version.split()[0]))
    return results, name


def print_install_help(results):
    names = [r[0] for r in results if not r[1]]
    err("필요한 도구가 없습니다: " + ", ".join(names))
    if any(n.startswith("uv") or n.startswith("Python(AWS") for n in names):
        err("uv 설치: https://docs.astral.sh/uv/getting-started/installation/")
        err("uv 없이 쓰려면: python3 -m venv .venv && .venv/bin/pip install diagrams==%s" % config.DIAGRAMS_VERSION)
        err("  이후 AWS_DIAGRAM_PYTHON=$PWD/.venv/bin/python ./render.sh render 처럼 인터프리터를 지정하세요.")
    if any(n.startswith("Graphviz") for n in names):
        err("Graphviz %s.x 설치: macOS brew install graphviz / Debian·Ubuntu(WSL) sudo apt install graphviz (버전 확인: dot -V)" % config.GRAPHVIZ_MAJOR)
        err("  배포판 패키지가 %s.x가 아니면 공식 릴리스를 설치하거나 AWS_DIAGRAM_SKIP_GRAPHVIZ_VERSION=1로 검사만 건너뛸 수 있습니다(레이아웃이 달라질 수 있음)." % config.GRAPHVIZ_MAJOR)
    if any("폰트" in n for n in names):
        err(fonts.install_hint())


# ---------------------------------------------------------------------------
# 소스 탐색
# ---------------------------------------------------------------------------
def all_names():
    if not os.path.isdir(SRC):
        return []
    return sorted(f[:-3] for f in os.listdir(SRC) if f.endswith(".py") and not f.startswith("_"))


def resolve_names(given):
    names = list(given) if given else all_names()
    return [n[:-3] if n.endswith(".py") else n for n in names]


def first_doc_line(name):
    path = os.path.join(SRC, name + ".py")
    try:
        with open(path, encoding="utf-8") as fh:
            doc = ast.get_docstring(ast.parse(fh.read()))
    except (OSError, SyntaxError):
        return ""
    return doc.splitlines()[0] if doc else ""


def png_size(path):
    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
    except OSError:
        return None
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def child_env(label_mode, font, dryrun=False):
    env = dict(os.environ)
    env["AWS_DIAGRAM_LABEL_MODE"] = label_mode
    if font:
        env["AWS_DIAGRAM_FONT"] = font
    env["PYTHONPATH"] = ROOT + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    env["PYTHONIOENCODING"] = "utf-8"
    if dryrun:
        env["AWS_DIAGRAM_DRYRUN"] = "1"
    else:
        env.pop("AWS_DIAGRAM_DRYRUN", None)
    return env


def run_script(name, label_mode, font, dryrun=False):
    """그림 스크립트 하나를 실행. (종료 코드, 경고 목록, 나머지 stderr)를 돌려줍니다."""
    os.makedirs(OUT, exist_ok=True)
    cmd = runner() + [os.path.join(SRC, name + ".py")]
    proc = subprocess.run(
        cmd,
        cwd=OUT,
        env=child_env(label_mode, font, dryrun),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True,
        encoding="utf-8",
        errors="replace",
    )
    warns, rest = [], []
    for line in (proc.stderr or "").splitlines():
        (warns if line.startswith(WARN_PREFIX) else rest).append(line)
    return proc.returncode, warns, rest, proc.stdout


# ---------------------------------------------------------------------------
# 명령
# ---------------------------------------------------------------------------
def cmd_new(args):
    name = args.name
    if not NAME_RE.match(name):
        err("이름은 소문자·숫자·하이픈만 쓸 수 있습니다(예: my-vpc-flow): %r" % name)
        return 2
    path = os.path.join(SRC, name + ".py")
    if os.path.exists(path) and not args.force:
        err("이미 있습니다: %s (덮어쓰려면 --force)" % os.path.relpath(path, ROOT))
        return 1
    with open(TEMPLATE, encoding="utf-8") as fh:
        text = string.Template(fh.read()).substitute(name=name)
    os.makedirs(SRC, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    say("만들었습니다: %s" % os.path.relpath(path, ROOT))
    say("렌더: ./render.sh render %s" % name)
    return 0


def cmd_list(args):
    names = all_names()
    if not names:
        say("그림 스크립트가 없습니다(%s/*.py). `new <이름>`으로 만드세요." % config.SOURCE_DIR)
        return 0
    for n in names:
        done = [m for m in MODES if os.path.isfile(os.path.join(OUT, n + mode_suffix(m) + ".png"))]
        print("%-28s [%-12s] %s" % (n, ",".join(done) if done else "미렌더", first_doc_line(n)))
    return 0


def cmd_clean(args):
    removed = 0
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f.endswith((".png", ".svg", ".gv")) or f == RECORD:
                os.remove(os.path.join(OUT, f))
                removed += 1
    say("%s/ 의 생성 파일 %d개를 지웠습니다." % (config.OUT_DIR, removed))
    return 0


def cmd_check(args):
    results, font = preflight()
    for name, ok, detail in results:
        print("  [%s] %s: %s" % ("OK" if ok else "NO", name, detail))
    if not all(r[1] for r in results):
        print_install_help(results)
        return 2
    names = resolve_names(args.names)
    if not names:
        say("점검할 그림 스크립트가 없습니다.")
        return 0
    bad = 0
    for n in names:
        if not os.path.isfile(os.path.join(SRC, n + ".py")):
            err("소스 없음: %s/%s.py" % (config.SOURCE_DIR, n))
            bad += 1
            continue
        code, warns, rest, _ = run_script(n, "both", font, dryrun=True)
        if code != 0:
            err("실행 실패: %s" % n)
            for line in rest[-8:]:
                sys.stderr.write("    " + line + "\n")
            bad += 1
        elif warns:
            err("라벨 문제 %d건: %s" % (len(warns), n))
            for w in warns:
                sys.stderr.write("    " + w[len(WARN_PREFIX):] + "\n")
            bad += 1
        else:
            print("  [OK] 라벨 점검: %s" % n)
    if bad:
        err("점검 실패 %d건" % bad)
        return 1
    say("점검 통과")
    return 0


def write_record(rows, graphviz_line):
    """RENDER.txt 갱신: 이번에 렌더한 파일의 행만 바꾸고 나머지는 유지."""
    path = os.path.join(OUT, RECORD)
    old = {}
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.rstrip("\n")
                if line and not line.startswith("#"):
                    old[line.split("\t", 1)[0]] = line
    now = datetime.datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")
    for stem, label_mode in rows:
        size = png_size(os.path.join(OUT, stem + ".png"))
        dims = "%dx%d" % size if size else "?"
        old[stem] = "\t".join([stem, label_mode, dims, now, "diagrams " + config.DIAGRAMS_VERSION, graphviz_line or "Graphviz ?"])
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("# 다이어그램 렌더 기록 (kit.py가 갱신)\n")
        fh.write("# 형식: 파일 이름<TAB>라벨 모드<TAB>PNG 픽셀(가로x세로)<TAB>렌더 시각<TAB>diagrams 버전<TAB>Graphviz 버전\n")
        for stem in sorted(old):
            fh.write(old[stem] + "\n")


def cmd_render(args):
    if args.mode not in list(MODES) + ["all"]:
        err("라벨 모드는 %s 중 하나여야 합니다(받은 값: %r)" % ("/".join(list(MODES) + ["all"]), args.mode))
        return 2
    results, font = preflight()
    if not all(r[1] for r in results):
        print_install_help(results)
        return 2
    names = resolve_names(args.names)
    if not names:
        err("렌더할 그림 스크립트가 없습니다(%s/*.py)." % config.SOURCE_DIR)
        return 1
    modes = list(MODES) if args.mode == "all" else [args.mode]
    failed, rendered, label_warnings = [], [], 0
    for n in names:
        for m in modes:
            stem = n + mode_suffix(m)
            if not os.path.isfile(os.path.join(SRC, n + ".py")):
                err("소스 없음: %s/%s.py" % (config.SOURCE_DIR, n))
                failed.append(stem)
                continue
            say("render: %s (%s)" % (n, m))
            code, warns, rest, _ = run_script(n, m, font)
            for w in warns:
                sys.stderr.write(w + "\n")
            label_warnings += len(warns)
            for line in rest:
                sys.stderr.write(line + "\n")
            if code != 0:
                err("렌더 실패: %s (%s)" % (n, m))
                failed.append(stem)
                continue
            if not os.path.isfile(os.path.join(OUT, stem + ".png")):
                err("PNG가 만들어지지 않음: %s.png" % stem)
                failed.append(stem)
                continue
            rendered.append((stem, m))
            svg = os.path.join(OUT, stem + ".svg")
            if os.path.isfile(svg):
                ok, _count = embed_svg.embed(svg)
                if not ok:  # SVG만 실패로 보고 PNG(정본)는 유지
                    err("SVG 후처리 실패: %s.svg" % stem)
                    failed.append(stem + ".svg")
    if rendered:
        write_record(rendered, graphviz_version()[0])
    if label_warnings:
        err("라벨 경고 %d건. `check`로 위치를 확인하세요." % label_warnings)
    if failed:
        err("실패 목록: " + " ".join(failed))
        return 1
    say("완료 %s" % " ".join(s for s, _ in rendered))
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        prog="render.sh",
        description="AWS 다이어그램 키트 (한국어·영어 동시 라벨). 종료 코드: 0 성공 / 1 개별 실패 / 2 도구 없음·사용법 오류",
    )
    sub = p.add_subparsers(dest="cmd")
    sub.required = True
    s_new = sub.add_parser("new", help="템플릿에서 새 그림 스크립트 만들기")
    s_new.add_argument("name")
    s_new.add_argument("--force", action="store_true", help="이미 있어도 덮어씀")
    s_new.set_defaults(fn=cmd_new)
    s_render = sub.add_parser("render", help="PNG(정본)·SVG 렌더. 이름을 생략하면 전부")
    s_render.add_argument("names", nargs="*")
    s_render.add_argument(
        "--mode",
        choices=list(MODES) + ["all"],
        default=os.environ.get("AWS_DIAGRAM_LABEL_MODE", "").strip().lower() or config.DEFAULT_MODE,
        help="라벨 모드(기본 both, 환경 변수 AWS_DIAGRAM_LABEL_MODE). all은 3가지 모두",
    )
    s_render.set_defaults(fn=cmd_render)
    s_list = sub.add_parser("list", help="그림 스크립트와 렌더 상태")
    s_list.set_defaults(fn=cmd_list)
    s_check = sub.add_parser("check", help="도구·폰트·라벨 한·영 누락 점검")
    s_check.add_argument("names", nargs="*")
    s_check.set_defaults(fn=cmd_check)
    s_clean = sub.add_parser("clean", help="out/ 의 생성 파일 삭제")
    s_clean.set_defaults(fn=cmd_clean)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.fn(args)
