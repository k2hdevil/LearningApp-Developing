"""m02-pollynotes-architecture: Pollynotes 전체 아키텍처 (M02 2장).
그림의 의도: 최종 사용자가 Amazon Cognito로 인증하고, Amazon S3에서 웹 UI를 받고, Amazon API Gateway로 API를 호출하며,
API Gateway가 AWS Lambda 함수를 부르고 Lambda가 Amazon DynamoDB(노트 CRUD)·Amazon Polly(텍스트→음성)·Amazon S3(MP3 저장)를
쓴다는 것을 보여 줍니다. Amazon CloudWatch · AWS X-Ray(모니터링·추적), IAM · AWS STS(모든 접근 제어), AWS SAM(배포)은
ASCII 원본에서 간선 없이 상자·문구로만 있었으므로 간선 없이 놓습니다.
원본 ASCII 그림(2장)의 상자와 화살표만 옮깁니다. 번호는 본문 번호 목록과 대응합니다.
배치 결정:
- direction="LR". 사용자 → (Cognito, S3, API Gateway) → Lambda → (DynamoDB, Polly) 순으로 놓습니다.
- MP3 저장(⑦)은 Lambda에서 S3로 되돌아가는 간선이라 constraint="false"로 순위에 관여하지 않게 합니다.
- 관측, 접근 제어, 배포 노드는 간선이 없으므로 Lambda와 같은 열에 세로로 모읍니다(fn에서 보이지 않는 간선 minlen=0).
  예전에는 이 노드를 minlen 기본값 1의 보이지 않는 간선으로 이어 열이 5개 더 생겼고 PNG 폭이 3,055px 였습니다.
  지금은 ranksep 0.5, nodesep 0.5로 폭을 1,720px(ko)·1,769px(en)로 줄였습니다(목표 2,200px 이하).
예시값: 없음.
"""
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.database import Dynamodb
from diagrams.aws.devtools import XRay
from diagrams.aws.general import Users
from diagrams.aws.management import Cloudwatch
from diagrams.aws.ml import Polly
from diagrams.aws.network import APIGateway
from diagrams.aws.security import Cognito, IAM
from diagrams.aws.storage import SimpleStorageServiceS3Bucket
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="0.5", nodesep="0.5"):
    user = s.node(Users, "최종 사용자", "End user")
    with s.aws_cloud():
        cognito = s.node(Cognito, "Amazon Cognito\n사용자 풀 + 자격 증명 풀", "Amazon Cognito\nUser pool + identity pool")
        bucket = s.node(SimpleStorageServiceS3Bucket, "Amazon S3\n정적 웹 사이트 + MP3", "Amazon S3\nStatic website + MP3")
        api = s.node(APIGateway, "Amazon API Gateway", "Amazon API Gateway")
        fn = s.node(
            LambdaFunction,
            "AWS Lambda\nList·Search·Delete·Create·Update·Dictate",
            "AWS Lambda\nList·Search·Delete·Create·Update·Dictate",
        )
        table = s.node(Dynamodb, "Amazon DynamoDB", "Amazon DynamoDB")
        polly = s.node(Polly, "Amazon Polly", "Amazon Polly")
        cw = s.node(Cloudwatch, "Amazon CloudWatch\n모니터링", "Amazon CloudWatch\nMonitoring")
        xray = s.node(XRay, "AWS X-Ray\n추적", "AWS X-Ray\nTracing")
        iam = s.node(IAM, "IAM · AWS STS\n모든 접근 제어", "IAM · AWS STS\nControls all access")
        sam = s.layer_box("AWS SAM\n배포", "AWS SAM\nDeployment", width="1.8")
    user >> s.request(bi("① 인증", "① Auth")) >> cognito
    user >> s.request(bi("② 웹 UI", "② Web UI")) >> bucket
    user >> s.request(bi("③ API 호출", "③ API call")) >> api
    api >> s.request(bi("④", "④")) >> fn
    fn >> s.request(bi("⑤ 노트 CRUD", "⑤ Note CRUD")) >> table
    fn >> s.request(bi("⑥ 텍스트→음성", "⑥ Text to speech")) >> polly
    fn >> s.request(bi("⑦ MP3 저장", "⑦ Store MP3"), constraint="false") >> bucket
    fn >> s.invisible(minlen="0") >> sam
    sam >> s.invisible(minlen="0") >> iam
    iam >> s.invisible(minlen="0") >> xray
    xray >> s.invisible(minlen="0") >> cw
