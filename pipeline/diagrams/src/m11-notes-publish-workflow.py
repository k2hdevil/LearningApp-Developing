"""m11-notes-publish-workflow: 노트 게시 워크플로 (M11 6.1절).
그림의 의도: 클라이언트의 POST를 받은 Amazon API Gateway가 워크플로를 시작하면, 워크플로가 로그 기록과
감정 탐지(Amazon Comprehend)를 병렬로 실행하고, 결과가 좋은지 나쁜지에 따라 트랜잭션을 기록하거나
관리자에게 알림(Amazon SES)을 보낸다는 흐름을 보여 줍니다.
원본 ASCII 그림(6.1절)의 노드 8개(클라이언트, API Gateway, 워크플로, 로그 기록, 감정 탐지, 판단, 트랜잭션 기록,
관리자 알림)와 화살표만 옮깁니다. 병렬 실행 상자는 원본의 "병렬 실행" 구간입니다.
배치 결정:
- direction="LR". TB는 세로로 너무 길어(2,500px 이상) LR로 두고 열 간격을 좁힙니다. 병렬·분기가 위아래로 갈라집니다.
- 병렬 상자 안의 두 노드는 같은 열에 놓이고, 판단 노드에서 합쳐집니다.
예시값: 없음.
"""
from diagrams.aws.engagement import SimpleEmailServiceSes
from diagrams.aws.general import Client
from diagrams.aws.integration import StepFunctions
from diagrams.aws.ml import Comprehend
from diagrams.aws.network import APIGateway
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="0.5", nodesep="0.6"):
    client = s.node(Client, "클라이언트", "Client")
    api = s.node(APIGateway, "Amazon API Gateway", "Amazon API Gateway")
    wf = s.node(StepFunctions, "워크플로\nAWS Step Functions", "Workflow\nAWS Step Functions")
    with s.group(bi("③ 병렬 실행", "③ Run in parallel")):
        log = s.layer_box("로그 기록", "Write log entry", width="1.6")
        sentiment = s.node(Comprehend, "감정 탐지\nAmazon Comprehend", "Sentiment detection\nAmazon Comprehend")
    check = s.layer_box("좋은가 나쁜가?", "Good or bad?", width="1.6")
    record = s.layer_box("트랜잭션 기록", "Record transaction", width="1.8")
    notify = s.node(SimpleEmailServiceSes, "관리자 알림\nAmazon SES", "Notify admin\nAmazon SES")
    client >> s.request(bi("① POST", "① POST")) >> api
    api >> s.request(bi("② 시작", "② Start")) >> wf
    wf >> s.request() >> log
    wf >> s.request() >> sentiment
    log >> s.request() >> check
    sentiment >> s.request() >> check
    check >> s.request(bi("④ 좋음", "④ Good")) >> record
    check >> s.request(bi("④ 나쁨", "④ Bad")) >> notify
