"""m10-apigw-request-response: API Gateway가 요청·응답 방향에서 하는 일 (M10 3.1절).
그림의 의도: 클라이언트의 요청이 Amazon API Gateway를 거쳐 백엔드(통합 엔드포인트)로 가고,
백엔드의 응답이 API Gateway를 거쳐 클라이언트로 돌아오는 흐름을 보여 줍니다.
원본 ASCII 그림(3.1절)의 상자 3개(클라이언트, API Gateway 처리 구간, 백엔드)와 방향 2개(요청, 응답)만 옮깁니다.
원본의 대괄호 구간은 본문이 "API Gateway는 요청 쪽에서 ... 수행"이라고 쓴 API Gateway 자리입니다.
요청 쪽 5가지(권한 부여·구성·계측·변환·매핑)와 응답 쪽 3가지(구성·변환·매핑)는 본문 번호 목록에 둡니다.
배치 결정:
- direction="LR". 클라이언트 → API Gateway → 백엔드 순으로 놓습니다.
- 응답 방향은 점선입니다.
예시값: 없음.
"""
from diagrams.aws.general import Client
from diagrams.aws.network import APIGateway
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="2.0", nodesep="0.8"):
    client = s.node(Client, "클라이언트", "Client")
    api = s.node(APIGateway, "Amazon API Gateway", "Amazon API Gateway")
    backend = s.layer_box("백엔드\n(통합 엔드포인트)", "Backend\n(integration endpoint)")
    client >> s.request(bi("① 요청 방향", "① Request direction")) >> api
    api >> s.request(bi("①", "①")) >> backend
    client << s.async_flow(bi("② 응답 방향", "② Response direction")) << api
    api << s.async_flow(bi("②", "②")) << backend
