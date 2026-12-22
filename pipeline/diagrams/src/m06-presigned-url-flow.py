"""m06-presigned-url-flow: 미리 서명된 URL의 발급·사용 흐름 (M06 4.1절).

그림의 의도: 클라이언트가 애플리케이션에 링크를 요청하면 애플리케이션이 자신의 IAM 자격 증명으로
미리 서명된 URL을 만들어 돌려주고, 클라이언트는 그 URL로 Amazon S3 객체에 직접 GET/PUT 한다는 것을 보여 줍니다.
원본 ASCII 그림(4.1절)의 상자 3개와 화살표 3개(①③④)만 옮깁니다. ②는 애플리케이션 상자 안의 동작입니다.

배치 결정:
- direction="LR". 클라이언트 → 애플리케이션 → Amazon S3 순으로 놓습니다.
- ③(URL 반환)은 응답 흐름이라 점선으로 그리고, ④는 애플리케이션을 거치지 않고 S3로 가는 직접 경로입니다.

예시값: 없음. "애플리케이션 (EC2 등)"의 EC2는 원본 표기를 따른 예시입니다.
"""
from diagrams.aws.compute import EC2
from diagrams.aws.general import Client
from diagrams.aws.storage import SimpleStorageServiceS3BucketWithObjects

from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi

with s.diagram(direction="LR", ranksep="2.0", nodesep="0.8"):
    client = s.node(Client, "클라이언트", "Client")
    app = s.node(
        EC2,
        "애플리케이션 (EC2 등)\n② IAM 자격 증명으로 URL 생성",
        "Application (EC2, etc.)\n② Generates URL with IAM credentials",
    )
    obj = s.node(SimpleStorageServiceS3BucketWithObjects, "Amazon S3\n대상 객체", "Amazon S3\nTarget object")

    client >> s.request(bi("① 링크 요청", "① Request a link")) >> app
    client << s.async_flow(bi("③ 미리 서명된 URL 반환", "③ Return presigned URL")) << app
    client >> s.request(bi("④ 미리 서명된 URL로 GET/PUT", "④ GET/PUT with presigned URL"), constraint="false") >> obj
    app >> s.invisible() >> obj
