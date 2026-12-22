"""m14-trace-structure: listFunction 트레이스의 구조 (M14 11.1절).
그림의 의도: 최종 사용자의 요청이 API/PROD 세그먼트, AWS::Lambda, listFunction 세그먼트, List 하위 세그먼트,
Notes 테이블 쿼리로 이어지는 트레이스의 구조를 보여 줍니다.
원본 ASCII 그림(11.1절)의 단계 6개와 들여쓰기 5단계를 상자 6개와 화살표 5개로 옮깁니다. 세그먼트에 붙은
설명(Stage: Prod GET invoke: listFunction, 초기화 / 호출, 쿼리: Notes)은 그림 아래 번호 목록에 둡니다.
배치 결정:
- direction="LR". ASCII의 들여쓰기 순서를 왼쪽에서 오른쪽으로 놓습니다.
- API/PROD는 API Gateway(본문 11.2절 서비스 이름 표기 api-name/stage), Notes 테이블은 DynamoDB 테이블
  (본문 11.2절)입니다. List 하위 세그먼트는 서비스가 아니라 아이콘 없는 상자(layer_box)로 그립니다.
- AWS::Lambda에는 ASCII처럼 종류 표기를 달지 않습니다.
예시값: API/PROD, listFunction, List, Notes는 교재 예시 이름입니다.
"""
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.database import DynamodbTable
from diagrams.aws.general import Users
from diagrams.aws.network import APIGateway
from aws_diagram_kit import style as s
with s.diagram(direction="LR", ranksep="0.6", nodesep="0.4"):
    user = s.node(Users, "최종 사용자", "End user")
    api = s.node(APIGateway, "① API/PROD\n세그먼트", "① API/PROD\nsegment")
    lam = s.node(Lambda, "② AWS::Lambda", "② AWS::Lambda")
    func = s.node(LambdaFunction, "③ listFunction\n세그먼트", "③ listFunction\nsegment")
    sub = s.layer_box("④ List\n하위 세그먼트", "④ List\nsubsegment", width="1.8")
    table = s.node(DynamodbTable, "⑤ Notes 테이블", "⑤ Notes table")
    user >> s.request() >> api
    api >> s.request() >> lam
    lam >> s.request() >> func
    func >> s.request() >> sub
    sub >> s.request() >> table
