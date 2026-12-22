"""한글·영문이 보이는 폰트 감지. 표준 라이브러리만 씁니다.

Detects a font that can show both Korean and Latin text. Standard library only.
"""
import os
import subprocess
import sys

from . import config


def _families():
    """fc-list의 폰트 패밀리 이름 집합(소문자). fc-list가 없으면 None."""
    try:
        proc = subprocess.run(
            ["fc-list", ":", "family"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            universal_newlines=True,
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, ValueError):
        return None
    names = set()
    for line in proc.stdout.splitlines():
        for part in line.split(","):
            part = part.strip().lower()
            if part:
                names.add(part)
    return names


def _windows_font():
    windir = os.environ.get("WINDIR", r"C:\Windows")
    if os.path.isfile(os.path.join(windir, "Fonts", "malgun.ttf")):
        return "Malgun Gothic"
    return None


def find_font():
    """(폰트 이름 또는 None, 사유) 를 돌려줍니다.

    우선순위: 환경 변수 AWS_DIAGRAM_FONT → config.FONT_CANDIDATES 순서의 첫 설치 폰트.
    """
    wanted = os.environ.get("AWS_DIAGRAM_FONT", "").strip()
    fams = _families()
    if fams is None:
        # fontconfig가 없는 환경(주로 Windows 기본 셸)
        if wanted:
            return wanted, "AWS_DIAGRAM_FONT 지정값(fc-list가 없어 설치 여부는 확인하지 못함)"
        if os.name == "nt":
            name = _windows_font()
            if name:
                return name, "Windows 기본 폰트"
        return None, "fc-list를 실행할 수 없습니다(fontconfig 필요)"
    if wanted:
        if wanted.lower() in fams:
            return wanted, "AWS_DIAGRAM_FONT"
        return None, "AWS_DIAGRAM_FONT=%r 폰트가 설치되어 있지 않습니다" % wanted
    for cand in config.FONT_CANDIDATES:
        if cand.lower() in fams:
            return cand, "자동 감지"
    return None, "후보 폰트가 없습니다: " + ", ".join(config.FONT_CANDIDATES)


def install_hint():
    if sys.platform == "darwin":
        return "macOS에는 Apple SD Gothic Neo가 기본 포함입니다. 없다면 fontconfig 설치(brew install fontconfig) 후 다시 확인하세요."
    if os.name == "nt":
        return "Windows에는 맑은 고딕(Malgun Gothic)이 기본 포함입니다. 또는 WSL에서 실행하세요."
    return (
        "Linux/WSL: sudo apt install fonts-noto-cjk fontconfig (또는 fonts-nanum). "
        "설치 후 fc-cache -f 를 실행하고, 이름을 확인해 AWS_DIAGRAM_FONT로 지정할 수 있습니다(fc-list : family | grep -i -E 'cjk|nanum')."
    )


def require_font():
    """그림 스크립트용. 폰트가 없으면 설치 안내와 함께 종료 코드 2로 멈춥니다."""
    name, why = find_font()
    if not name:
        sys.stderr.write("aws_diagram_kit: 한글·영문 폰트를 찾지 못했습니다: %s\n%s\n" % (why, install_hint()))
        raise SystemExit(2)
    return name
