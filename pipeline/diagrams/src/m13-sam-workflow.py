"""m13-sam-workflow: AWS SAM 표준 워크플로 네 단계 (M13 9.1절).
그림의 의도: sam init, sam build, sam local invoke, sam deploy --guided 순서로 이어지는 표준 워크플로를 보여 줍니다.
원본 ASCII 그림(9.1절)의 상자 4개와 화살표 3개만 옮깁니다. 명령은 9.1절 표의 네 단계와 같습니다.
배치 결정:
- direction="LR". 단계 4개를 왼쪽에서 오른쪽으로 한 줄로 놓습니다.
- 아이콘이 있는 서비스가 아니라 CLI 명령 단계라서 아이콘 없는 상자(layer_box)를 씁니다.
예시값: 없음.
"""
from aws_diagram_kit import style as s
with s.diagram(direction="LR", ranksep="0.7", nodesep="0.5"):
    init = s.layer_box("sam init\n초기화", "sam init\nInitialize", width="2.0")
    build = s.layer_box("sam build\n빌드", "sam build\nBuild", width="2.0")
    local = s.layer_box("sam local invoke\n로컬 테스트", "sam local invoke\nLocal test", width="2.4")
    deploy = s.layer_box("sam deploy --guided\n배포", "sam deploy --guided\nDeploy", width="2.8")
    init >> s.request() >> build
    build >> s.request() >> local
    local >> s.request() >> deploy
