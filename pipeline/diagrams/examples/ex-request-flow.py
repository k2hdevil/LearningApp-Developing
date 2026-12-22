"""요청 흐름: 로드 밸런서 → Kubernetes Pod → 데이터베이스, 차단 경로 포함 (예제 2).

그림의 의도: 사용자 요청이 퍼블릭 서브넷의 로드 밸런서를 거쳐 프라이빗 서브넷의 Pod로 가고
(대상 유형 ip: 로드 밸런서가 Pod IP로 직접 전달), 백엔드 Pod만 데이터베이스에 닿는다는 것을 보여 줍니다.
프론트엔드 Pod가 데이터베이스에 바로 접근하는 경로는 빨간 점선(차단)으로 그립니다.
배치 결정:
- direction="LR". 왼쪽부터 사용자 → 퍼블릭 서브넷(로드 밸런서) → 앱 서브넷(Pod) → DB 서브넷.
- 차단 간선은 constraint="false"로 두어 열 순서를 바꾸지 않게 합니다.
- 서브넷 그룹 안의 노드가 하나씩이라 그룹 라벨은 위(기본)에 둡니다.
예시값: 이름, 포트, CIDR은 모두 예시입니다. Pod IP가 서브넷 주소에서 오는 것은 VPC CNI를 쓰는 경우의 동작입니다.
"""
from diagrams.aws.database import RDSInstance
from diagrams.aws.general import User
from diagrams.aws.network import ElbApplicationLoadBalancer
from diagrams.k8s.compute import Pod

from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi

with s.diagram(direction="LR", ranksep="1.4", nodesep="0.6"):
    user = s.node(User, "사용자", "User")
    with s.aws_cloud():
        with s.vpc(cidr="10.0.0.0/16"):
            with s.public_subnet(bi("퍼블릭 서브넷", "Public subnet"), cidr="10.0.0.0/24"):
                with s.security_group(bi("보안 그룹: alb", "Security group: alb")):
                    alb = s.node(ElbApplicationLoadBalancer, "로드 밸런서", "Load balancer")
            with s.private_subnet(bi("프라이빗 애플리케이션 서브넷", "Private application subnet"), cidr="10.0.32.0/19"):
                with s.k8s_namespace(bi("네임스페이스: demo", "Namespace: demo")):
                    frontend = s.node(Pod, "프론트엔드 Pod", "Frontend Pod")
                    backend = s.node(Pod, "백엔드 Pod", "Backend Pod")
            with s.private_subnet(bi("데이터베이스 서브넷", "Database subnet"), cidr="10.0.8.0/24"):
                db = s.node(RDSInstance, "데이터베이스", "Database")

    user >> s.request(bi("① HTTPS 443", "① HTTPS 443")) >> alb
    alb >> s.request(bi("② tcp 8080", "② tcp 8080")) >> frontend
    frontend >> s.request(bi("③ /api tcp 8080", "③ /api tcp 8080")) >> backend
    backend >> s.request(bi("④ tcp 5432", "④ tcp 5432")) >> db
    frontend >> s.blocked(bi("DB 직접 접근", "direct DB access"), near="tail", labeldistance="4.5", labelangle="75", constraint="false") >> db
