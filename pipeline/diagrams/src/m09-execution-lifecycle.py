"""m09-execution-lifecycle: Lambda 실행 환경 수명 주기 (M09 4.5절).
그림의 의도: 실행 환경이 코드 다운로드 → 환경 초기화 → 호출 → 종료 순으로 흐르고, 앞의 두 단계가 콜드 스타트,
호출 단계가 웜 스타트(환경 재사용)라는 것을 보여 줍니다.
원본 ASCII 그림의 단계 4개와 화살표 3개를 옮깁니다. 4.5절 본문이 "앞의 두 단계가 콜드 스타트"라고 하므로
콜드 스타트 그룹은 코드 다운로드와 환경 초기화를 함께 묶습니다(원본 그림의 괄호는 환경 초기화 줄 옆에만 있었습니다).
각 단계의 세부(Init·Restore·Invoke)는 그림 아래 표가 설명하므로 그림에는 넣지 않습니다.
배치 결정:
- direction="TB". 원본처럼 위에서 아래로 흐릅니다.
예시값: 없음.
"""
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi
with s.diagram(direction="TB", ranksep="0.9", nodesep="0.5"):
    with s.generic_group(bi("콜드 스타트", "Cold start")):
        download = s.layer_box("코드 다운로드", "Download code", width="4.4")
        init = s.layer_box(
            "환경 초기화\n(확장·부트스트랩 런타임·함수 초기화 실행)",
            "Initialize environment\n(extensions, bootstrap runtime, function init)",
            width="4.4",
        )
    with s.generic_group(bi("웜 스타트\n(환경 재사용)", "Warm start\n(environment reused)")):
        invoke = s.layer_box("호출\n(함수 핸들러 실행)", "Invoke\n(run function handler)", width="4.4")
    shutdown = s.layer_box(
        "종료\n(확장 알림·환경 제거)",
        "Shut down\n(notify extensions, remove environment)",
        width="4.4",
    )
    download >> s.request() >> init
    init >> s.request() >> invoke
    invoke >> s.request() >> shutdown
