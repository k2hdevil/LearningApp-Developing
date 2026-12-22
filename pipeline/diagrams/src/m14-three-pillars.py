"""m14-three-pillars: 관측가능성의 3대 요소와 담당 서비스 (M14 3.1절).
그림의 의도: 지표, 로그, 트레이스 세 요소가 각각 CloudWatch 지표, CloudWatch Logs, AWS X-Ray에서 나와
관측가능성을 이루고, 그 결과로 문제의 존재와 이유를 파악한다는 것을 보여 줍니다.
원본 ASCII 그림(3.1절)의 상자 5개(세 요소와 담당 서비스, 관측가능성, 결과)와 화살표 4개를 그대로 옮깁니다.
배치 결정:
- direction="LR". 세 요소를 왼쪽 한 열에(위에서 아래로 지표, 로그, 트레이스) 쌓고 관측가능성, 결과 순으로 오른쪽으로 놓습니다.
- 세 요소 상자의 둘째 줄이 담당 서비스입니다(3.1절 표의 "담당" 열).
- 관측가능성과 결과는 개념이라 아이콘 없는 상자(layer_box)로 그립니다.
예시값: 없음.
"""
from diagrams.aws.devtools import XRay
from diagrams.aws.management import Cloudwatch, CloudwatchLogs
from aws_diagram_kit import style as s
with s.diagram(direction="LR", ranksep="0.9", nodesep="0.5"):
    metrics = s.node(Cloudwatch, "지표 (Metrics)\nCloudWatch 지표", "Metrics\nCloudWatch metrics")
    logs = s.node(CloudwatchLogs, "로그 (Logs)\nCloudWatch Logs", "Logs\nCloudWatch Logs")
    traces = s.node(XRay, "트레이스 (Traces)\nAWS X-Ray", "Traces\nAWS X-Ray")
    observability = s.layer_box("관측가능성", "Observability", width="2.0")
    outcome = s.layer_box("문제의 존재와\n이유를 파악", "See that a problem\nexists and why", width="2.4")
    metrics >> s.request() >> observability
    logs >> s.request() >> observability
    traces >> s.request() >> observability
    observability >> s.request() >> outcome
