"""m09-event-source-flow: 이벤트 소스가 Lambda를 호출하고 함수 코드가 실행되는 전체 흐름 (M09 3.1절).
그림의 의도: 이벤트 소스가 Lambda를 호출하면 함수 코드가 실행되고, 코드는 다른 AWS 서비스나 인터넷과
상호 작용한 뒤 선택적으로 응답을 반환한다는 것을 보여 줍니다(3.1절 본문 문장과 같은 순서).
원본 ASCII 그림의 상자 4개(이벤트 소스, AWS Lambda, 서비스, 인터넷)와 화살표(호출, 서비스·인터넷으로,
선택적 응답)를 옮깁니다. 이벤트 소스 상자 안의 S3, DynamoDB, API GW는 원본이 든 예이고 아래 표가 설명합니다.
배치 결정:
- direction="LR". 이벤트 소스 → Lambda → (서비스, 인터넷) 순으로 놓습니다.
- 원본의 "선택적 응답" 화살표는 상자에 붙지 않은 라벨입니다. 본문이 "선택적으로 응답을 반환합니다"라고 하므로
  Lambda에서 호출한 쪽(이벤트 소스)으로 돌아가는 점선으로 그립니다.
예시값: 이벤트 소스 상자의 S3, DynamoDB, API GW는 원본 표기를 따른 예시입니다.
"""
from diagrams.aws.compute import Lambda
from diagrams.aws.general import InternetAlt1
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="2.0", nodesep="1.0"):
    source = s.layer_box(
        "이벤트 소스\n(S3, DynamoDB, API GW …)",
        "Event source\n(S3, DynamoDB, API GW …)",
        width="2.4",
    )
    fn = s.node(Lambda, "AWS Lambda\n(함수 코드)", "AWS Lambda\n(function code)")
    services = s.layer_box("서비스", "Services", width="1.6")
    internet = s.node(InternetAlt1, "인터넷", "Internet")
    source >> s.request(bi("호출\n ", "Invoke\n ")) >> fn
    fn >> s.request() >> services
    fn >> s.request() >> internet
    source << s.async_flow(bi("선택적 응답\n \n ", "Optional response\n \n "), constraint="false") << fn
