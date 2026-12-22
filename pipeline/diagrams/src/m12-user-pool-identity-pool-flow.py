"""m12-user-pool-identity-pool-flow: 사용자 풀과 자격 증명 풀을 함께 쓰는 흐름 (M12 3.3절).
그림의 의도: 사용자가 사용자 풀로 로그인해 토큰을 받고, ID 토큰을 자격 증명 풀에 제시해
임시 AWS 자격 증명을 받아 AWS 서비스를 호출하는 3단계를 보여 줍니다.
원본 ASCII 그림의 상자 4개와 화살표 3개(①②③)만 옮깁니다. 토큰 발급과 자격 증명 발급은 각 상자의 둘째 줄입니다.
배치 결정:
- direction="TB". 가로 폭을 2,200px 이하로 맞추려고 세로로 놓습니다. 사용자 → 사용자 풀 → 자격 증명 풀 → AWS 서비스 순으로 놓습니다.
예시값: 없음. "Amazon S3 / Amazon DynamoDB 등"은 본문의 예시 표기를 따릅니다.
"""
from diagrams.aws.general import Users
from diagrams.aws.security import Cognito
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi

with s.diagram(direction="TB", ranksep="0.9", nodesep="0.6"):
    user = s.node(Users, "사용자", "User")
    user_pool = s.node(Cognito, "사용자 풀\nID · Access · Refresh 토큰 발급", "User pool\nIssues ID / Access / Refresh tokens")
    identity_pool = s.node(Cognito, "자격 증명 풀\n임시 AWS 자격 증명 발급 (1시간 유효)", "Identity pool\nIssues temporary AWS credentials (1 hour)")
    aws_services = s.layer_box(
        "AWS 서비스\n(Amazon S3 / Amazon DynamoDB 등)",
        "AWS services\n(Amazon S3 / Amazon DynamoDB, etc.)",
        width="2.6",
    )
    user >> s.request(bi("① 로그인", "① Sign in")) >> user_pool
    user_pool >> s.request(bi("② ID 토큰 제시\n(GetId → GetCredentialsForIdentity)", "② Present ID token\n(GetId → GetCredentialsForIdentity)")) >> identity_pool
    identity_pool >> s.request(bi("③ 자격 증명으로 호출", "③ Call with credentials")) >> aws_services
