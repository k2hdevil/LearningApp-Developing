"""키트 설정. 버전과 기본값은 이 파일 한 곳에서만 정의합니다.

Settings for the kit. Versions and defaults are defined only here.
"""

# 렌더에 쓰는 패키지 버전 (uv run --with 로 고정 / pinned via uv run --with)
DIAGRAMS_VERSION = "0.25.1"
PYTHON_VERSION = "3.12"  # uv가 diagrams 스크립트를 실행할 Python
EXTRA_PACKAGES = ()  # 그림 스크립트가 더 쓰는 패키지. 예: ("pillow==13.0.0",)

# 필요한 Graphviz 주 버전 (dot -V). 다른 버전을 쓰려면 환경 변수
# AWS_DIAGRAM_SKIP_GRAPHVIZ_VERSION=1 로 검사를 건너뜁니다(레이아웃이 달라질 수 있음).
GRAPHVIZ_MAJOR = "15"

# 라벨 모드 기본값: both(한·영 함께) / ko / en. 환경 변수 AWS_DIAGRAM_LABEL_MODE 또는 --mode가 우선합니다.
DEFAULT_MODE = "both"

# 라벨 표현: html(영어를 작은 회색 글자로) / plain(두 줄 일반 텍스트, HTML 라벨 문제가 있을 때의 대체)
LABEL_STYLE = "html"
EN_FONT_SIZE = "10"
EN_FONT_COLOR = "#5F6B7A"

# 폰트 자동 감지 후보(앞에서부터). 환경 변수 AWS_DIAGRAM_FONT로 직접 지정할 수 있습니다.
FONT_CANDIDATES = (
    "Apple SD Gothic Neo",  # macOS
    "Noto Sans CJK KR",  # Linux / WSL
    "Noto Sans KR",
    "NanumGothic",
    "Nanum Gothic",
    "NanumBarunGothic",
    "Malgun Gothic",  # Windows
)

# 폴더 이름 (키트 루트 기준)
SOURCE_DIR = "src"
OUT_DIR = "out"
