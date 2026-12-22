"""m09-polling-model: 폴링(이벤트 소스 매핑) 호출 모델 (M09 5.7절).
그림의 의도: Lambda가 이벤트 소스를 폴링해 이벤트를 가져오고, 처리한 결과를 다른 서비스로 보내며,
이 두 방향 모두에 IAM 실행 역할이 필요하다는 것을 보여 줍니다.
원본 ASCII 그림의 상자 4개(Lambda, 이벤트 소스, 서비스, IAM 실행 역할)와 화살표 3개(① 이벤트 소스 폴링,
② 이벤트 처리, 실행 역할 → Lambda)를 옮깁니다.
배치 결정:
- direction="LR". IAM 실행 역할 → Lambda → (이벤트 소스, 서비스) 순으로 놓습니다.
- 원본의 "양쪽 모두에 필요"는 IAM 실행 역할 상자의 둘째 줄로 넣습니다.
예시값: 없음.
"""
from diagrams.aws.compute import Lambda
from diagrams.aws.security import IAMRole
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="1.5", nodesep="0.7"):
    role = s.node(IAMRole, "IAM 실행 역할\n(양쪽 모두에 필요)", "IAM execution role\n(required on both sides)")
    fn = s.node(Lambda, "Lambda", "Lambda")
    source = s.layer_box("이벤트 소스", "Event source", width="1.8")
    services = s.layer_box("서비스", "Services", width="1.8")
    role >> s.async_flow() >> fn
    fn >> s.request(bi("① 이벤트 소스 폴링", "① Poll event source")) >> source
    fn >> s.request(bi("② 이벤트 처리", "② Process event")) >> services
