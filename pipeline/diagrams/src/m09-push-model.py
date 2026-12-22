"""m09-push-model: 푸시 또는 직접 호출 모델에서 관여하는 권한 요소 (M09 5.3절).
그림의 의도: 이벤트 소스가 이벤트를 푸시하거나 함수를 직접 호출할 때 리소스 기반 정책을 거쳐 Lambda로 들어가고,
Lambda가 이벤트를 처리하며 다른 서비스에 접근할 때는 IAM 실행 역할과 권한 정책을 거친다는 것을 보여 줍니다.
원본 ASCII 그림의 상자 5개(이벤트 소스, 리소스 기반 정책, Lambda, IAM 실행 역할 + 권한 정책, 서비스)와
화살표 4개(① 이벤트 푸시 / 직접 호출, 정책 → Lambda, ② 이벤트 처리, 역할 → 서비스)를 옮깁니다.
배치 결정:
- direction="LR". 원본은 위 줄이 들어오는 경로, 아래 줄이 나가는 경로지만 한 줄로 이어 놓습니다.
예시값: 없음.
"""
from diagrams.aws.compute import Lambda
from diagrams.aws.security import IAMRole
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="0.9", nodesep="0.6"):
    source = s.layer_box("이벤트 소스", "Event source", width="1.6")
    policy = s.layer_box("리소스 기반 정책", "Resource-based\npolicy", width="1.8")
    fn = s.node(Lambda, "Lambda", "Lambda")
    role = s.node(IAMRole, "IAM 실행 역할\n+ 권한 정책", "IAM execution role\n+ permissions policy")
    services = s.layer_box("서비스", "Services", width="1.6")
    source >> s.request(bi("① 이벤트 푸시\n/ 직접 호출\n ", "① Push event\n/ direct invoke\n ")) >> policy
    policy >> s.request() >> fn
    fn >> s.request(bi("② 이벤트 처리\n ", "② Process event\n ")) >> role
    role >> s.request() >> services
