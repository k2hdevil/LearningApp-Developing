"""m03-rest-api-request: 클라이언트 애플리케이션이 AWS REST API로 요청하고 응답을 받는 구조 (M03 2.1절).
그림의 의도: 클라이언트 애플리케이션이 AWS REST API에 요청을 보내고 응답을 받으며,
AWS REST API가 인스턴스 실행, S3 파일 업로드·버킷 생성, 데이터베이스 항목 업데이트 같은 동작을 제공한다는 것을 보여 줍니다.
원본 ASCII 그림(2.1절)의 상자 5개와 화살표 5개(요청, 응답, 동작 3개)만 옮깁니다.
전송 계층 줄(HTTP(S) · SigV4 · IAM 액세스 키)은 본문 번호 목록 뒤 문장에 둡니다.
배치 결정:
- direction="LR". 클라이언트 → AWS REST API → 동작 3개 순으로 놓습니다.
- 응답은 점선입니다.
- 인스턴스·S3·데이터베이스 아이콘은 원본의 동작 예시에 대응하며, 특정 데이터베이스 서비스를 가리키지 않도록 일반 데이터베이스 아이콘을 씁니다.
예시값: 없음.
"""
from diagrams.aws.compute import EC2Instance
from diagrams.aws.general import Client, GenericDatabase
from diagrams.aws.storage import SimpleStorageServiceS3Bucket
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="2.0", nodesep="0.8"):
    client = s.node(Client, "클라이언트 애플리케이션", "Client application")
    api = s.layer_box("AWS REST API", "AWS REST API")
    ec2 = s.node(EC2Instance, "인스턴스 실행", "Run an instance")
    s3 = s.node(SimpleStorageServiceS3Bucket, "S3 파일 업로드 /\n버킷 생성", "Upload an S3 file /\nCreate a bucket")
    db = s.node(GenericDatabase, "데이터베이스 항목 업데이트", "Update a database item")
    client >> s.request(bi("① 요청", "① Request")) >> api
    client << s.async_flow(bi("② 응답", "② Response")) << api
    api >> s.request(bi("③", "③")) >> ec2
    api >> s.request(bi("③", "③")) >> s3
    api >> s.request(bi("③", "③")) >> db
