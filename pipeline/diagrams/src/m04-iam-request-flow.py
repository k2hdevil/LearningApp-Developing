"""m04-iam-request-flow: IAM 요청이 인증과 권한 부여를 거쳐 리소스에서 수행되는 흐름 (M04 2.3절).
그림의 의도: 보안 주체가 로그인해 인증을 받고 요청을 보내면, 권한 부여 단계가 적용 정책으로 허용·거부를
판단하고, 승인된 액션/작업이 리소스에서 수행된다는 순서를 보여 줍니다.
원본 ASCII 그림(2.3절)의 상자 6개와 화살표 5개를 그대로 옮깁니다. 보안 주체의 종류(루트/IAM 사용자/역할/
페더레이션 사용자)와 권한 부여 단계의 설명(적용 정책으로 허용·거부 판단, 리소스 기반 정책으로 교차 계정)은
그림 아래 번호 목록에 둡니다.
배치 결정:
- direction="LR". 보안 주체 → 인증 → 요청 → 권한 부여 → 액션/작업 승인 → 리소스에서 수행 순으로 한 줄에 놓습니다.
- 아이콘이 있는 상자는 보안 주체(Users), 권한 부여(IAMPermissions), 리소스(S3 버킷)입니다. 인증·요청·승인은 개념
  단계라 아이콘 없는 상자(layer_box)로 그립니다.
예시값: s3:CreateBucket과 S3 버킷은 원본 표기를 따른 예시입니다.
"""
from diagrams.aws.general import Users
from diagrams.aws.security import IAMPermissions
from diagrams.aws.storage import SimpleStorageServiceS3Bucket
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="LR", ranksep="0.5", nodesep="0.4"):
    principal = s.node(Users, "보안 주체\n(Principal)", "Principal")
    authn = s.layer_box("인증", "Authentication", width="1.6")
    request = s.layer_box("요청\n(Request)", "Request", width="1.6")
    authz = s.node(IAMPermissions, "권한 부여\n(Authorization)", "Authorization")
    approve = s.layer_box(
        "액션/작업 승인\n(예: s3:CreateBucket)",
        "Approve action/operation\n(e.g. s3:CreateBucket)",
        width="2.2",
    )
    resource = s.node(SimpleStorageServiceS3Bucket, "리소스에서 수행\n(예: S3 버킷)", "Perform on resource\n(e.g. S3 bucket)")
    principal >> s.request(bi("① 로그인", "① Sign in")) >> authn
    authn >> s.request(bi("②", "②")) >> request
    request >> s.request(bi("③", "③")) >> authz
    authz >> s.request(bi("④", "④")) >> approve
    approve >> s.request(bi("⑤", "⑤")) >> resource
