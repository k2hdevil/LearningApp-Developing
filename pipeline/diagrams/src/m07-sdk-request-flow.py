"""m07-sdk-request-flow: AWS SDK의 DynamoDB 요청 처리 흐름 (M07 5.1절).
그림의 의도: 애플리케이션의 요청이 AWS SDK를 거쳐 DynamoDB로 HTTP(S) REST API로 전달되고,
응답이 반대 방향으로 돌아온다는 것을 보여 줍니다.
원본 ASCII 그림(5.1절)의 상자 3개(애플리케이션, AWS SDK, DynamoDB)와 양방향 화살표 2쌍만 옮깁니다.
AWS SDK 상자 안의 세 인터페이스(객체 지속성, 문서, 하위 수준)도 원본 그대로입니다.
배치 결정:
- direction="LR". 애플리케이션 → AWS SDK → DynamoDB 순입니다.
- 요청은 실선, 응답은 점선으로 그리고 같은 두 노드 사이를 위아래 두 줄로 잇습니다.
예시값: 없음.
"""
from diagrams.aws.database import Dynamodb
from diagrams.aws.general import Client
from diagrams.aws.devtools import ToolsAndSdks
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="1.6", nodesep="0.6"):
    app = s.node(Client, "애플리케이션", "Application")
    sdk = s.node(
        ToolsAndSdks,
        "AWS SDK\n객체 지속성·문서·하위 수준 인터페이스",
        "AWS SDK\nObject persistence, document, low-level interfaces",
    )
    ddb = s.node(Dynamodb, "Amazon DynamoDB\n(AWS 클라우드)", "Amazon DynamoDB\n(AWS Cloud)")
    app >> s.request(bi("요청", "Request")) >> sdk
    app << s.async_flow(bi("응답", "Response")) << sdk
    sdk >> s.request(bi("HTTP(S)\nREST API", "HTTP(S)\nREST API")) >> ddb
    sdk << s.async_flow(bi("응답", "Response")) << ddb
