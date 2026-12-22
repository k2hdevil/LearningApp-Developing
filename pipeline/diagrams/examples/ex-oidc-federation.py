"""OIDC 연합: 외부 신원 공급자의 토큰을 AWS 임시 자격 증명으로 바꾸는 흐름 (예제 3).

그림의 의도: AWS 자격 증명이 없는 외부 워크로드가 신원 공급자의 ID 토큰으로 STS를 호출해
임시 자격 증명을 받는 흐름을, 응답·검증(점선)과 요청(실선)으로 나누어 보여 줍니다.
① 토큰 요청 → ② ID 토큰 → ③ AssumeRoleWithWebIdentity 호출(토큰 + 역할 ARN)
→ ④ IAM OIDC 공급자 확인 → ⑤ 역할 신뢰 정책의 aud·sub 조건 평가 → ⑥ 임시 자격 증명 → ⑦ 대상 리소스 접근.
조건에 맞지 않는 워크로드는 거부됩니다(빨간 점선).
배치 결정:
- direction="LR". 보이지 않는 간선(invisible)으로 열 순서를 고정합니다(공급자 → STS → 대상).
- 되돌아오는 간선(⑥, ⑦, 차단)은 constraint="false"로 두어 왼쪽 → 오른쪽 배치가 뒤집히지 않게 합니다.
예시값: 워크로드, 대상 리소스는 예시입니다. 특정 서비스의 sub 문자열은 그리지 않습니다.
사실 근거: 호출 순서와 조건 평가는 원본 교재 그림에서 가져왔고 이 키트에서 공식 문서와 다시 대조하지 않았습니다. 외부에 게시하기 전에 AWS 공식 문서(IAM의 OIDC 연합)로 확인하세요.
"""
from diagrams.aws.general import Client, General
from diagrams.aws.security import IAMAWSSts, IAMPermissions, IAMRole
from diagrams.aws.storage import SimpleStorageServiceS3Bucket

from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi

with s.diagram(direction="LR", ranksep="2.2", nodesep="0.7"):
    with s.onprem(bi("AWS 밖", "Outside AWS"), margin="26"):
        # LR에서는 먼저 선언한 노드가 아래에 놓입니다: 조건이 다른 워크로드를 아래로 보냅니다
        other = s.node(Client, "조건이 다른\n워크로드", "Workload with\nnon-matching claims")
        workload = s.node(Client, "워크로드\n(예: CI 작업)", "Workload\n(e.g., CI job)")
        idp = s.node(General, "OIDC 신원 공급자\n(토큰 발급)", "OIDC identity provider\n(issues tokens)")
    with s.aws_cloud(margin="40"):
        sts = s.node(IAMAWSSts, "AWS STS\nAssumeRoleWithWebIdentity", "AWS STS\nAssumeRoleWithWebIdentity")
        provider = s.node(IAMPermissions, "IAM OIDC 공급자\n발급자 URL·aud 등록", "IAM OIDC provider\nissuer URL and aud registered")
        role = s.node(IAMRole, "역할 신뢰 정책\n공급자 + aud·sub 조건", "Role trust policy\nprovider + aud/sub conditions")
        with s.region():
            bucket = s.node(SimpleStorageServiceS3Bucket, "대상 리소스\n(예: S3 버킷)", "Target resource\n(e.g., S3 bucket)")

    workload >> s.request(bi("① 토큰 요청", "① Request token")) >> idp
    workload << s.async_flow(bi("② ID 토큰(JWT)", "② ID token (JWT)")) << idp
    idp >> s.invisible() >> sts  # 열 순서 고정: 워크로드·공급자 → STS → 역할·공급자·리소스
    sts >> s.invisible() >> bucket
    workload >> s.request(bi("③ 토큰 + 역할 ARN", "③ Token + role ARN")) >> sts
    sts >> s.async_flow(bi("④ 발급자·서명 확인", "④ Verify issuer and signature")) >> provider
    sts >> s.async_flow(bi("⑤ aud·sub 조건 평가", "⑤ Evaluate aud/sub conditions")) >> role
    workload << s.async_flow(bi("⑥ 임시 자격 증명", "⑥ Temporary credentials"), constraint="false") << sts
    workload >> s.request(bi("⑦ 임시 자격 증명으로 요청", "⑦ Request with temporary credentials"), constraint="false") >> bucket
    other >> s.blocked(bi("sub 불일치", "sub mismatch"), constraint="false") >> sts
