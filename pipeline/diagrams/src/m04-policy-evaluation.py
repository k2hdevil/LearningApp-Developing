"""m04-policy-evaluation: 정책 평가 로직의 판단 순서 (M04 5.3절).
그림의 의도: 적용 가능한 모든 정책을 평가한 뒤 명시적 거부가 있으면 거부, 없으면 명시적 허용이 있는지 보고,
허용도 없으면 암시적 거부로 끝난다는 두 단계 판단 순서를 보여 줍니다.
원본 ASCII 그림(5.3절)의 상자 6개(시작 문장, 판단 2개, 결과 3개)와 화살표 5개를 그대로 옮깁니다.
배치 결정:
- direction="TB". 위에서 아래로 판단이 이어지고, 각 판단의 두 분기는 Graphviz 기본 배치를 씁니다.
- 아이콘이 없는 개념 단계라 layer_box로 그립니다. 결과 상자는 거부는 빨강, 허용은 초록 계열로 구분합니다.
예시값: 없음.
"""
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
DENY = dict(fill="#FDECEE", pencolor="#DD344C")
ALLOW = dict(fill="#F2F6E8", pencolor="#7AA116")
with s.diagram(direction="TB", ranksep="0.6", nodesep="1.2"):
    start = s.layer_box("적용 가능한 모든 정책을\n평가합니다", "Evaluate all applicable\npolicies", width="3.0")
    q_deny = s.layer_box("명시적 거부인가?", "Explicit deny?", width="2.4")
    q_allow = s.layer_box("명시적 허용인가?", "Explicit allow?", width="2.4")
    r_explicit = s.layer_box("거부\n(명시적 거부)", "Deny\n(explicit deny)", width="2.4", **DENY)
    r_allow = s.layer_box("허용", "Allow", width="2.4", **ALLOW)
    r_implicit = s.layer_box("거부\n(암시적 거부)", "Deny\n(implicit deny)", width="2.4", **DENY)
    start >> s.request() >> q_deny
    q_deny >> s.request(bi("예", "Yes")) >> r_explicit
    q_deny >> s.request(bi("아니요", "No")) >> q_allow
    q_allow >> s.request(bi("예", "Yes")) >> r_allow
    q_allow >> s.request(bi("아니요", "No")) >> r_implicit
