"""한·영 쌍 라벨. 표준 라이브러리만 씁니다(diagrams 없이 import 가능).

Bilingual labels. Standard library only (importable without diagrams).

    from aws_diagram_kit.labels import bi
    bi("퍼블릭 서브넷", "Public subnet")

라벨 모드(AWS_DIAGRAM_LABEL_MODE, 기본 both):
    both  한국어(위) + 영어(아래, 작은 회색 글자)
    ko    한국어만
    en    영어만
"""
import html
import os
import re
import sys

from . import config

MODES = ("both", "ko", "en")
WARN_PREFIX = "aws_diagram_kit: 경고(라벨): "
_HANGUL = re.compile("[\u3131-\u318e\uac00-\ud7a3]")

# 이번 실행에서 낸 경고 목록(테스트·요약용)
WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    sys.stderr.write(WARN_PREFIX + msg + "\n")


def mode():
    """현재 라벨 모드. 잘못된 값이면 종료 코드 2로 멈춥니다."""
    m = os.environ.get("AWS_DIAGRAM_LABEL_MODE", "").strip().lower() or config.DEFAULT_MODE
    if m not in MODES:
        sys.stderr.write("aws_diagram_kit: 라벨 모드는 %s 중 하나여야 합니다(받은 값: %r)\n" % ("/".join(MODES), m))
        raise SystemExit(2)
    return m


def mode_suffix(m=None):
    """출력 파일 이름 접미사. both는 없음, ko/en은 .ko/.en."""
    m = m or mode()
    return "" if m == "both" else "." + m


def has_hangul(text):
    return bool(_HANGUL.search(text or ""))


def needs_translation(text):
    """글자(문자)가 하나라도 있으면 번역 대상. ①, 숫자, 기호만 있으면 아님."""
    return any(ch.isalpha() for ch in (text or ""))


def _esc(line):
    return html.escape(line, quote=False)


class BiLabel(str):
    """한·영 쌍에서 만든 라벨. 현재 모드로 렌더한 문자열이면서 .ko/.en 원문을 가집니다."""

    def __new__(cls, ko, en, rendered=None):
        obj = super().__new__(cls, rendered if rendered is not None else _render(ko, en, None))
        obj.ko = ko
        obj.en = en
        return obj

    def render(self, align=None, pad=False):
        """다시 렌더합니다. align: 그룹 라벨의 왼쪽·오른쪽 정렬. pad: 간선 라벨 아래에 작은 여백(선과 글자가 붙지 않게)."""
        return BiLabel(self.ko, self.en, _render(self.ko, self.en, align, pad))

    def suffixed(self, suffix_ko, suffix_en=None):
        """양쪽 언어의 첫 줄 끝에 같은 값(CIDR 등)을 붙입니다."""
        suffix_en = suffix_ko if suffix_en is None else suffix_en

        def add(text, suf):
            lines = (text or "").split("\n")
            lines[0] = lines[0] + suf
            return "\n".join(lines)

        return BiLabel(add(self.ko, suffix_ko) if self.ko else "", add(self.en, suffix_en) if self.en else "")

    def line_count(self):
        return self.count("\n") + 1 if not self.startswith("<") else self.count("<BR") + 1


def _render(ko, en, align, pad=False):
    m = mode()
    ko = ko or ""
    en = en or ""
    if m == "ko":
        return ko or en
    if m == "en":
        return en or ko
    # both
    if not ko or not en or ko == en:
        return ko or en  # 한쪽이 없거나 같으면(VPC 같은 고유명사) 한 번만
    if config.LABEL_STYLE == "plain":
        return ko + "\n" + en
    br = '<BR ALIGN="%s"/>' % align.upper() if align else "<BR/>"
    ko_html = br.join(_esc(x) for x in ko.split("\n"))
    en_html = br.join(_esc(x) for x in en.split("\n"))
    tail = br if align else ""
    if pad:
        tail += "<BR/><FONT POINT-SIZE='4'> </FONT>"
    return "<%s%s<FONT POINT-SIZE='%s' COLOR='%s'>%s</FONT>%s>" % (
        ko_html,
        br,
        config.EN_FONT_SIZE,
        config.EN_FONT_COLOR,
        en_html,
        tail,
    )


def bi(ko, en=None):
    """한국어·영어 한 쌍을 라벨로 만듭니다. 줄바꿈은 \\n (언어별로 따로).

    한쪽이 비어 있거나 언어가 뒤바뀐 것 같으면 경고를 출력하고(`check`가 잡습니다) 있는 쪽으로 렌더합니다.
    """
    if isinstance(ko, BiLabel) and en is None:
        return ko
    ko_s = "" if ko is None else str(ko)
    en_s = "" if en is None else str(en)
    shown = (ko_s or en_s).replace("\n", " / ")
    if not ko_s.strip() or not en_s.strip():
        warn("한국어·영어 중 한쪽이 없습니다: %r" % shown)
    else:
        if has_hangul(en_s):
            warn("영어 칸에 한글이 있습니다: %r" % en_s.replace("\n", " / "))
        if needs_translation(ko_s) and not has_hangul(ko_s) and ko_s != en_s:
            warn("한국어 칸에 한글이 없습니다(영어로 보임): %r" % ko_s.replace("\n", " / "))
    return BiLabel(ko_s.strip("\n"), en_s.strip("\n"))
