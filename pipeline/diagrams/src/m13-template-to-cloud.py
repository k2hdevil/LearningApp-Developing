"""m13-template-to-cloud: AWS SAM 템플릿이 AWS 클라우드의 리소스가 되기까지의 흐름 (M13 9.1절).
그림의 의도: AWS SAM 템플릿이 AWS CloudFormation에서 서버리스 변환을 거치고, 변경 세트로 배포 전 검토를 받은 뒤
스택이 되어 AWS 클라우드에 리소스가 만들어진다는 흐름을 보여 줍니다(변환은 4.3절, 변경 세트는 9.5절).
원본 ASCII 그림(9.1절)의 상자 5개와 화살표 4개, 부가 설명 2개(서버리스 변환, 배포 전 검토)만 옮깁니다.
배치 결정:
- direction="LR". 5단계를 왼쪽에서 오른쪽으로 한 줄로 놓습니다.
- AWS SAM 템플릿 아이콘은 없어서 CloudFormation 템플릿 아이콘을 씁니다. 본문(4.3절)이 SAM 템플릿을
  CloudFormation 템플릿의 확장으로 기술하기 때문입니다.
- 마지막 "AWS 클라우드"는 원본 ASCII의 마지막 상자라서 그룹이 아니라 아이콘 없는 상자로 둡니다.
예시값: 없음.
"""
from diagrams.aws.management import Cloudformation, CloudformationChangeSet, CloudformationStack, CloudformationTemplate
from aws_diagram_kit import style as s
with s.diagram(direction="LR", ranksep="0.8", nodesep="0.5"):
    template = s.node(CloudformationTemplate, "AWS SAM 템플릿", "AWS SAM template")
    cfn = s.node(Cloudformation, "AWS CloudFormation\n(서버리스 변환)", "AWS CloudFormation\n(serverless transform)")
    change_set = s.node(CloudformationChangeSet, "변경 세트\n(배포 전 검토)", "Change set\n(pre-deploy review)")
    stack = s.node(CloudformationStack, "스택", "Stack")
    cloud = s.layer_box("AWS 클라우드", "AWS Cloud", width="1.8")
    template >> s.request() >> cfn
    cfn >> s.request() >> change_set
    change_set >> s.request() >> stack
    stack >> s.request() >> cloud
