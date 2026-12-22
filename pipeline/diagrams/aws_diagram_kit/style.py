"""AWS 다이어그램 공통 스타일. 그림 스크립트는 이 모듈의 diagram()·그룹·간선·node() 헬퍼를 씁니다.

Shared style for AWS diagrams. Diagram scripts use the helpers in this module.

    from aws_diagram_kit import style as s
    from aws_diagram_kit.labels import bi

주의 (자세한 이유는 docs/style-guide.md)
- diagrams의 Cluster는 내부 이름을 "cluster_" + 라벨로 만듭니다. 같은 그림 안에서 그룹 라벨이 같으면
  하나로 합쳐지므로, 라벨에 CIDR·AZ 이름을 넣어 서로 다르게 씁니다(같은 라벨이면 경고를 냅니다).
- 그룹 테두리 색은 pencolor, 채움은 fillcolor + style=filled로 지정해야 반영됩니다(color만으로는 바뀌지 않음).
- 모든 라벨은 bi(한국어, 영어)로 만듭니다. 일반 문자열을 넘기면 경고를 냅니다.
"""
import os
import sys

from diagrams import Cluster, Diagram, Edge, Node, setdiagram

from . import config
from .fonts import require_font
from .labels import BiLabel, bi, mode, mode_suffix, needs_translation, warn

FONT = require_font()
MODE = mode()
DRYRUN = os.environ.get("AWS_DIAGRAM_DRYRUN") == "1"  # check 전용: 그리지 않고 라벨만 점검

GRAPH_ATTR = {
    "fontname": FONT,
    "dpi": "144",
    "pad": "0.5",
    "nodesep": "0.7",  # 라벨이 두 배로 길어져 원본(0.6)보다 넓힘
    "ranksep": "1.0",  # 원본 0.8
    "splines": "spline",
    "compound": "true",
}
NODE_ATTR = {"fontname": FONT, "fontsize": "12"}
EDGE_ATTR = {"fontname": FONT, "fontsize": "11", "labelfontname": FONT, "labelfontsize": "11"}

# ---------------------------------------------------------------------------
# 라벨 점검: 일반 문자열 라벨과 같은 이름의 그룹을 잡습니다
# ---------------------------------------------------------------------------
_seen_clusters = set()
_audit_installed = False


def _audit(kind, label):
    if label and not isinstance(label, BiLabel) and needs_translation(str(label)):
        warn("%s 라벨이 bi()로 만들어지지 않았습니다(한 언어만 있음): %r" % (kind, str(label)[:60]))


def _install_audit():
    global _audit_installed
    if _audit_installed:
        return
    _audit_installed = True
    node_init, cluster_init, edge_init = Node.__init__, Cluster.__init__, Edge.__init__

    def node_wrapper(self, label="", *a, **kw):
        _audit("노드", label)
        return node_init(self, label, *a, **kw)

    def cluster_wrapper(self, label="cluster", *a, **kw):
        _audit("그룹", label)
        key = str(label)
        if key in _seen_clusters:
            warn("같은 라벨의 그룹이 둘 이상입니다(diagrams가 하나로 합칩니다). CIDR·AZ 이름을 넣어 구분하세요: %r" % key[:60])
        _seen_clusters.add(key)
        return cluster_init(self, label, *a, **kw)

    def edge_wrapper(self, *a, **kw):
        _audit("간선", kw.get("label", ""))
        for k in ("headlabel", "taillabel"):
            _audit("간선", kw.get(k, ""))
        return edge_init(self, *a, **kw)

    Node.__init__, Cluster.__init__, Edge.__init__ = node_wrapper, cluster_wrapper, edge_wrapper


def _coerce(ko, en=None):
    """(ko, en) 또는 BiLabel을 BiLabel로. 일반 문자열 하나만 오면 경고 후 그대로 씁니다."""
    if isinstance(ko, BiLabel) and en is None:
        return ko
    if en is None:
        warn("한 언어 문자열이 전달되었습니다. bi(한국어, 영어)를 쓰세요: %r" % str(ko)[:60])
        return BiLabel(str(ko), "", str(ko))
    return bi(ko, en)


class _KitDiagram(Diagram):
    """check 모드(AWS_DIAGRAM_DRYRUN=1)에서는 그리지 않고 끝냅니다."""

    def __exit__(self, exc_type, exc_value, traceback):
        if DRYRUN:
            setdiagram(None)
            return
        super().__exit__(exc_type, exc_value, traceback)


def _default_name():
    main = sys.modules.get("__main__")
    path = getattr(main, "__file__", None) or "diagram"
    return os.path.splitext(os.path.basename(path))[0]


def diagram(name=None, direction="LR", **graph_overrides):
    """제목 없는 다이어그램(캡션은 문서가 담당). PNG(정본)·SVG(보조)를 함께 만듭니다.

    name을 생략하면 스크립트 파일 이름을 씁니다. 출력은 <name>[.ko|.en].png/.svg (both는 접미사 없음).
    """
    _install_audit()
    _seen_clusters.clear()
    attrs = dict(GRAPH_ATTR)
    attrs.update(graph_overrides)
    return _KitDiagram(
        "",
        filename=(name or _default_name()) + mode_suffix(MODE),
        outformat=["png", "svg"],
        show=False,
        direction=direction,
        graph_attr=attrs,
        node_attr=NODE_ATTR,
        edge_attr=EDGE_ATTR,
    )


# ---------------------------------------------------------------------------
# 노드
# ---------------------------------------------------------------------------
def node(icon_cls, ko, en=None, **attrs):
    """아이콘 노드. 한·영 라벨을 자동 조합하고 줄 수에 맞춰 높이를 정합니다.

    s.node(EC2Instance, "애플리케이션 서버", "Application server")
    s.node(EC2Instance, bi("애플리케이션 서버", "Application server"))
    """
    label = _coerce(ko, en)
    lines = label.line_count()
    height = 1.9 + 0.3 * (lines - 1)
    attrs.setdefault("height", "%.2f" % height)
    return icon_cls(label, **attrs)


def layer_box(label, en=None, fill="#F2F3F3", pencolor="#7D8998", width="2.8", **kw):
    """아이콘 없는 둥근 상자 노드. 층·단계·스택처럼 아이콘이 없는 구성 요소에 씁니다."""
    lab = _coerce(label, en)
    attrs = {
        "shape": "box",
        "style": "rounded,filled",
        "fillcolor": fill,
        "color": pencolor,
        "penwidth": "1.2",
        "fixedsize": "false",
        "width": width,
        "height": "0.55",
        "labelloc": "c",
        "fontname": FONT,
        "fontsize": "12",
        "margin": "0.18,0.08",
    }
    attrs.update(kw)
    return Node(lab, **attrs)


# ---------------------------------------------------------------------------
# 그룹
# ---------------------------------------------------------------------------
def group(label, pencolor="#7D8998", fill="white", dashed=False, **extra):
    """일반 그룹 상자. 키트에 없는 장면(온프레미스, 팀 경계, 서드파티 등)은 이 함수로 직접 정의합니다.

    group(bi("결제 시스템", "Payment system"), pencolor="#7D8998", dashed=True)
    """
    lab = _coerce(label)
    just = extra.get("labeljust", "l")
    lab = lab.render(align={"l": "left", "r": "right"}.get(just)) if isinstance(lab, BiLabel) else lab
    attrs = {
        "fontname": FONT,
        "fontsize": "12",
        "labeljust": "l",
        "pencolor": pencolor,
        "fillcolor": fill,
        "bgcolor": fill,
        "style": "dashed,filled" if dashed else "filled",
        "penwidth": "1.6",
        "margin": "18",
    }
    attrs.update(extra)
    return Cluster(lab, graph_attr=attrs)


def _with(label, default, suffix=None):
    base = _coerce(label) if label is not None else default
    return base.suffixed(" " + suffix) if suffix else base


# AWS 그룹 박스 (이름 → pencolor / 채움 / 선). docs/style-guide.md의 표와 같습니다.
def aws_cloud(label=None, **kw):
    return group(label or bi("AWS 클라우드", "AWS Cloud"), "#232F3E", "white", False, **kw)


def region(label=None, code="<AWS_REGION>", **kw):
    """리전 그룹. 리전 이름은 예시 자리표시자가 기본입니다(코드를 직접 지정할 수 있음)."""
    lab = _coerce(label) if label is not None else bi("리전 " + code, "Region " + code)
    return group(lab, "#00A4A6", "white", True, **kw)


def vpc(label=None, cidr=None, **kw):
    return group(_with(label, bi("VPC", "VPC"), cidr), "#8C4FFF", "white", False, **kw)


def az(label, **kw):
    return group(label, "#00A4A6", "white", True, **kw)


def public_subnet(label, cidr=None, **kw):
    return group(_with(label, None, cidr), "#7AA116", "#F2F6E8", False, **kw)


def private_subnet(label, cidr=None, **kw):
    return group(_with(label, None, cidr), "#00A4A6", "#E6F6F7", False, **kw)


def security_group(label, **kw):
    return group(label, "#DD344C", "white", True, **kw)


def eks_cluster(label, **kw):
    return group(label, "#ED7100", "white", False, **kw)


def k8s_namespace(label, **kw):
    return group(label, "#326CE5", "#EEF3FC", True, **kw)


def onprem(label=None, **kw):
    return group(label or bi("온프레미스", "On-premises"), "#7D8998", "white", False, **kw)


def generic_group(label, **kw):
    """AWS 아키텍처 표기의 Generic group(회색 점선). 서비스 그룹이 없는 묶음에 씁니다."""
    return group(label, "#7D8998", "white", True, **kw)


# ---------------------------------------------------------------------------
# 간선: 요청 실선, 응답·비동기·관리 점선, 차단 빨간 점선 + '차단'
# ---------------------------------------------------------------------------
REQUEST_COLOR = "#232F3E"
ASYNC_COLOR = "#545B64"
BLOCK_COLOR = "#DD344C"


def _edge(label, near, color, style, kw):
    """near="tail"|"head"이면 라벨을 간선 가운데가 아니라 시작·끝 노드 옆에 둡니다.
    그룹 경계를 지나는 긴 간선의 라벨이 경계선·그룹 라벨 위에 놓이는 것을 피할 때 씁니다."""
    attrs = {"style": style, "color": color, "fontcolor": color}
    if isinstance(label, BiLabel):
        label = label.render(pad=True)
    if label and near in ("tail", "head"):
        attrs[near + "label"] = label
        attrs.setdefault("labelfontcolor", color)
        attrs.setdefault("labeldistance", "3")
        attrs.setdefault("labelangle", "25")
        label = ""
    attrs.update(kw)
    return Edge(label=label or "", **attrs)


def request(label="", near=None, **kw):
    """요청 흐름(실선)."""
    return _edge(label, near, REQUEST_COLOR, "solid", kw)


def async_flow(label="", near=None, **kw):
    """응답·비동기·관리 흐름(점선)."""
    return _edge(label, near, ASYNC_COLOR, "dashed", kw)


def blocked(label=None, near=None, **kw):
    """차단 흐름(빨간 점선). 라벨을 주면 앞에 '차단 / Blocked'를 붙입니다."""
    if label is None or label == "":
        lab = bi("차단", "Blocked")
    else:
        base = _coerce(label)
        lab = bi("차단 " + base.ko, "Blocked: " + base.en) if base.ko and base.en else base
    return _edge(lab, near, BLOCK_COLOR, "dashed", kw)


def invisible(**kw):
    """배치 고정용 보이지 않는 간선."""
    return Edge(style="invis", **kw)
