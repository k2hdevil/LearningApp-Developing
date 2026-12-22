"""VPC 3계층 구성: 2개 가용 영역, 인터넷 게이트웨이, NAT 게이트웨이 (예제 1).

그림의 의도: 퍼블릭·프라이빗 애플리케이션·데이터베이스 서브넷이 가용 영역 두 곳에 하나씩 놓이고,
들어오는 요청(①~③)과 나가는 요청(④~⑤)이 서로 다른 경로를 지난다는 것을 보여 줍니다.
배치 결정:
- direction="LR". AZ를 위아래 두 줄로 두고 서브넷을 좌→우(퍼블릭 → 앱 → DB)로 놓습니다.
- Graphviz LR은 먼저 선언한 그룹을 아래에 둡니다. 그래서 가용 영역 b를 먼저, a를 나중에 선언합니다.
- 그룹 라벨은 labelloc="b"로 아래에 둡니다. 간선이 그룹 라벨을 가로지르지 않게 하기 위해서입니다.
- ⑤ 간선(NAT → 인터넷 게이트웨이)은 화살표 방향만 거꾸로 그립니다(igw << 간선 << nat). 순위(rank)는 인터넷 게이트웨이 → NAT로 유지되어
  NAT 그룹이 두 AZ 사이 가운데 띠에 놓이고 ⑤가 곧은 가로선이 됩니다. ④(앱 서브넷 → NAT)는 constraint="false"로 두어 순위에 관여하지 않게 합니다.
  처음에는 ⑤를 constraint="false"로 그렸지만 간선이 VPC 위쪽을 크게 돌며 다른 간선·라벨을 가로질렀습니다(docs/build-report.md).
- NAT 게이트웨이와 Elastic IP는 서브넷 밖 "VPC 수준" 묶음에 둡니다(서브넷에 속하지 않는 구성이라는 표기).
- 라우팅은 아이콘 대신 서브넷 라벨의 줄로 요약합니다.
예시값: CIDR·이름은 모두 예시입니다. 서브넷 크기는 계층마다 다를 수 있음을 보여 주려고 앱 서브넷만 /19로 두었습니다.
사실 근거: 라우팅 요약과 NAT 게이트웨이(리전 모드) 표기는 원본 교재 그림에서 가져왔고 이 키트에서 공식 문서와 다시 대조하지 않았습니다. 외부에 게시하기 전에 AWS 공식 문서로 확인하세요.
"""
from diagrams.aws.compute import EC2ElasticIpAddress, EC2Instance
from diagrams.aws.database import RDSInstance
from diagrams.aws.general import InternetAlt1
from diagrams.aws.network import ElbApplicationLoadBalancer, InternetGateway, NATGateway

from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi


def subnet_label(ko, en, route_ko, route_en):
    return bi(ko + "\n" + route_ko, en + "\n" + route_en)


PUB = ("라우팅: 0.0.0.0/0 → 인터넷 게이트웨이", "Route: 0.0.0.0/0 → internet gateway")
APP = ("라우팅: 0.0.0.0/0 → NAT 게이트웨이", "Route: 0.0.0.0/0 → NAT gateway")
DB = ("라우팅: VPC 내부(local)만", "Route: VPC-local only")

with s.diagram(direction="LR", ranksep="1.2", nodesep="0.5"):
    internet = s.node(InternetAlt1, "인터넷", "Internet")
    with s.aws_cloud():
        with s.region():
            igw = s.node(InternetGateway, "인터넷 게이트웨이", "Internet gateway")
            with s.vpc(cidr="10.0.0.0/16"):
                with s.az(bi("가용 영역 b", "Availability Zone b"), labelloc="b"):
                    with s.public_subnet(subnet_label("퍼블릭 서브넷", "Public subnet", *PUB), cidr="10.0.1.0/24", labelloc="b"):
                        lb_b = s.node(ElbApplicationLoadBalancer, "로드 밸런서", "Load balancer")
                    with s.private_subnet(subnet_label("프라이빗 애플리케이션 서브넷", "Private application subnet", *APP), cidr="10.0.64.0/19", labelloc="b"):
                        app_b = s.node(EC2Instance, "애플리케이션 서버", "Application server")
                    with s.private_subnet(subnet_label("데이터베이스 서브넷", "Database subnet", *DB), cidr="10.0.9.0/24", labelloc="b"):
                        db_b = s.node(RDSInstance, "데이터베이스(대기)", "Database (standby)")
                with s.generic_group(bi("VPC 수준 (서브넷에 속하지 않음)", "VPC level (not in a subnet)")):
                    nat = s.node(NATGateway, "NAT 게이트웨이\n(리전 모드)", "NAT gateway\n(regional mode)")
                    eip = s.node(EC2ElasticIpAddress, "Elastic IP\n송신 퍼블릭 IP", "Elastic IP\nPublic IP for egress")
                with s.az(bi("가용 영역 a", "Availability Zone a"), labelloc="b"):
                    with s.public_subnet(subnet_label("퍼블릭 서브넷", "Public subnet", *PUB), cidr="10.0.0.0/24", labelloc="b"):
                        lb_a = s.node(ElbApplicationLoadBalancer, "로드 밸런서", "Load balancer")
                    with s.private_subnet(subnet_label("프라이빗 애플리케이션 서브넷", "Private application subnet", *APP), cidr="10.0.32.0/19", labelloc="b"):
                        app_a = s.node(EC2Instance, "애플리케이션 서버", "Application server")
                    with s.private_subnet(subnet_label("데이터베이스 서브넷", "Database subnet", *DB), cidr="10.0.8.0/24", labelloc="b"):
                        db_a = s.node(RDSInstance, "데이터베이스(기본)", "Database (primary)")

    # 들어오는 방향: 인터넷 → 인터넷 게이트웨이 → 로드 밸런서 → 애플리케이션 → 데이터베이스
    internet >> s.request(bi("① 사용자 요청 (HTTP·HTTPS)", "① User request (HTTP/HTTPS)")) >> igw
    igw >> s.request() >> lb_a
    igw >> s.request() >> lb_b
    lb_a >> s.request(bi("② tcp 8080", "② tcp 8080")) >> app_a
    lb_b >> s.request() >> app_b
    app_a >> s.request(bi("③ tcp 5432", "③ tcp 5432")) >> db_a
    app_b >> s.request() >> db_b

    # 나가는 방향: 프라이빗 서브넷 → NAT → 인터넷 게이트웨이
    app_a >> s.async_flow(bi("④ 외부로 나가는 요청", "④ Outbound request"), constraint="false") >> nat
    app_b >> s.async_flow(constraint="false") >> nat
    igw << s.async_flow(bi("⑤ 송신", "⑤ Egress")) << nat
    nat - s.async_flow(bi("송신 IP", "Egress IP")) - eip
