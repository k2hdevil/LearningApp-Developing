# M09 다이어그램 변환 검증 보고

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M09 `M09-Compute_Summary.md` (ko·en) |
| 작업 | 다이어그램 변환(D3), 그림 4개: 3.1 `m09-event-source-flow`, 4.5 `m09-execution-lifecycle`, 5.3 `m09-push-model`, 5.7 `m09-polling-model` |
| 범위 | `바뀐 절만` (L8·L9·R9, 이미지 참조 형식, 기계 검사). 이 모듈의 다른 재검증 내용은 보지 않음 |
| 기준 커밋 | `2fed185` (변환 커밋, HEAD). ASCII 원본은 `1ae665d` |
| builder 보고서 | `.agents/tasks/builder/20261222-1215-M09-diagrams.md` |
| 다시 읽은 출처 | 1건: [Invoke a Lambda Event Function synchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html) (MCP, 3.1 응답 방향 확인용). 그 밖의 대조는 본문 문장과 ASCII 원본, 교재 원문 대장(`pipeline/extracted/M09.txt` 슬라이드 8·19~21) |
| 열어 본 PNG | 8개 전부(ko·en), 라벨이 선에 가까운 3.1·5.7은 2배 확대본으로 확인 |
| 중간 기록 | `_workspace/verify-M09-diagrams/figures.md`, `machine.txt`, `consistency-head.txt` |

## 2. 판정

**PASS** (차단 0, 권고 2, 참고 3)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M09-Compute_Summary` | ko 통과, en 통과 (2개 대상, 실패 0). 그림 파일 존재·alt·언어 접미사 포함 |
| `python3 pipeline/check_parity.py M09-Compute_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 불일치 28건. **변환 직전 커밋 `1ae665d`에서도 28건**이고 M09 행(문서 27 / deprecations 22)이 두 커밋에서 같습니다. `1ae665d..HEAD`에 `pipeline/facts`, README, M16 변경이 없습니다. 이번 변환과 무관한 기존 집계 차이라 이 단위의 차단으로 세지 않았습니다(판단 보류 C) |

이미지 참조 형식: ko·en 모두 `![설명](/diagrams/m09-<이름>.<ko|en>.png)` 4개, 같은 순서(174, 513, 718, 835행). alt가 "그림"·"다이어그램"으로 시작하지 않습니다. 게시 PNG 8개는 `pipeline/diagrams/out/`의 PNG와 바이트가 같습니다.

## 4. 그림별 대조 결과 (L8)

| 그림 | 노드·간선 | 방향 | 본문과 대조 | ko·en |
|---|---|---|---|---|
| 3.1 이벤트 소스 흐름 | 이벤트 소스(S3, DynamoDB, API GW …), AWS Lambda(함수 코드), 서비스, 인터넷 / 호출, Lambda→서비스, Lambda→인터넷, 선택적 응답 | 선택적 응답은 Lambda→이벤트 소스(점선). 소스의 `source << … << fn`이 fn→source이고 PNG 화살촉도 이벤트 소스 쪽 | 본문 "이벤트 소스가 Lambda를 호출하면 … 선택적으로 응답을 반환합니다"와 순서·관계가 같습니다. 동기 호출 문서가 "sends the function's response back to the invoker"라고 하므로 호출한 쪽으로 돌아가는 방향이 맞습니다 | 구조 같음 |
| 4.5 실행 환경 수명 주기 | 코드 다운로드 → 환경 초기화 → 호출 → 종료, 콜드 스타트 그룹(앞 두 단계), 웜 스타트 그룹(호출) | 위→아래, ASCII와 같음 | 본문 "앞의 두 단계가 콜드 스타트, 호출 단계가 웜 스타트", 4.6 표 "코드를 다운로드하고 환경을 시작하는 두 단계"와 그룹 범위가 같습니다 | 구조 같음 |
| 5.3 푸시 모델 | 이벤트 소스 → 리소스 기반 정책 → Lambda → IAM 실행 역할 + 권한 정책 → 서비스, ①② 라벨 | ASCII와 같음 | 본문 "이벤트 소스가 이벤트를 Lambda로 푸시하거나 함수를 직접 호출"과 아래 표의 세 요소(리소스 기반 정책, IAM 실행 역할, 권한 정책)가 모두 있습니다 | 구조 같음 |
| 5.7 폴링 모델 | IAM 실행 역할(양쪽 모두에 필요) ⇢ Lambda, Lambda → 이벤트 소스 "① 이벤트 소스 폴링", Lambda → 서비스 "② 이벤트 처리" | 폴링 화살표가 **Lambda → 이벤트 소스**. ASCII와 같고 본문 "Lambda가 이벤트 소스를 폴링해 이벤트를 가져오고"와 맞습니다. 역할 → Lambda 점선은 ASCII의 ▲ | 본문 "이 두 방향 모두에 IAM 실행 역할이 관여"와 같습니다 | 구조 같음 |

- 소스 4개에 언어 분기(`if mode`/`if lang`)가 없고 라벨이 모두 `bi()`라 ko·en 구조가 같습니다. PNG로도 확인했습니다.
- Lambda 프리미티브: 그림 라벨은 "AWS Lambda(함수 코드)"(3.1)와 "Lambda"(5.3·5.7)입니다. 3.1 본문이 "이 모듈에서 'Lambda 함수'는 Event Functions를 가리킨다"고 밝히고 그림은 Web Functions·MicroVMs를 다루지 않으므로 용어 충돌이 없습니다.
- 본문에 없는 관계나 빠진 관계는 찾지 못했습니다. 서비스 표기 "API GW"는 판단 보류 B로 두었습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | R9 | `webapp/public/content/M09-Compute_Summary.md:718`, en 같은 줄 | 그림 간선 라벨 "① 이벤트 푸시 / 직접 호출", "② 이벤트 처리" | 스킬 6단계: "원래 번호 목록이 없었다면 그림의 번호(①②③)와 같은 번호로 목록을 새로 만들고, 라벨에 있던 정보를 거기에 옮깁니다". 그림 뒤에 ①② 목록이 없습니다. builder는 "간선 라벨에 정보가 다 들어가 있어" 만들지 않았다고 적었습니다 | 그림 바로 뒤에 ASCII 라벨 정보만 담은 목록을 둡니다. 예: "① 이벤트 푸시 / 직접 호출: 이벤트 소스가 리소스 기반 정책을 거쳐 Lambda를 호출합니다." "② 이벤트 처리: Lambda가 IAM 실행 역할과 권한 정책으로 서비스에 접근합니다." en도 같은 구조로. 만들지 않는다면 그 이유(alt와 앞 문단이 같은 정보를 담음)를 보고서에 남깁니다 |
| 권고 | R9 | `webapp/public/content/M09-Compute_Summary.md:835`, en 같은 줄 | 그림 간선 라벨 "① 이벤트 소스 폴링", "② 이벤트 처리" | 위와 같은 스킬 6단계 | 그림 뒤에 "① 이벤트 소스 폴링: Lambda가 이벤트 소스를 폴링합니다." "② 이벤트 처리: Lambda가 처리 결과를 서비스로 보냅니다. 두 방향 모두 IAM 실행 역할을 씁니다." 수준의 목록. 바로 앞 문단과 겹치므로 생략한다면 이유를 기록합니다 |
| 참고 | L9 | `webapp/public/diagrams/m09-event-source-flow.{ko,en}.png` (3.1) | "선택적 응답" / "Optional response" | PNG 확대: 라벨이 실선(호출)과 점선(응답) 사이에 있고 실선 쪽이 조금 더 가깝습니다(원본 픽셀 기준 약 40px 대 60px). 회색이라 점선 라벨로 읽히고 선에 닿지는 않습니다 | 고치려면 라벨 뒤 빈 줄(`\n \n `)을 줄여 점선 쪽으로 붙입니다. 필수 아님 |
| 참고 | L9 | `webapp/public/diagrams/m09-polling-model.{ko,en}.png` (5.7) | "① 이벤트 소스 폴링" / "① Poll event source" | 라벨 오른쪽 끝이 위로 올라가는 간선과 몇 px 간격입니다. 닿지는 않습니다 | 그대로 두어도 됩니다. 고친다면 3.1·5.3처럼 라벨 뒤에 `\n ` 한 줄을 넣습니다 |
| 참고 | — | `pipeline/diagrams/LICENSE-NOTES.md` | 아이콘 이용 조건 | builder 보고서와 스킬 철칙 4: 확인되지 않았음 | 이번 단위에서 할 일 없음. 묶음 보고에 한 줄 유지 |

## 6. 검증 불가

없음.

## 7. 판단 보류

| # | 항목 | 의견 |
|---|---|---|
| A | 3.1 "선택적 응답"의 방향이 ASCII(Lambda 쪽을 향함)와 반대(Lambda → 이벤트 소스) | **수용.** 교재 슬라이드 8은 "선택적 응답" 텍스트 상자만 있어 방향을 알 수 없고, 본문 문장과 [동기 호출 문서](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html)("sends the function's response back to the invoker")가 builder 해석을 뒷받침합니다. L8 위반 아님 |
| B | 3.1 이벤트 소스 상자의 "API GW" 약어. 본문 표는 "Amazon API Gateway", 스킬 철칙 2는 본문 표기를 따르라고 함 | 같은 서비스의 약어이고 ASCII 원본 표기를 그대로 옮긴 것이라 사실 오류(L8 차단)로 보지 않았습니다. 다음 손질 때 "API Gateway"로 바꾸기를 권합니다(en 폭은 1,717px라 여유가 있음) |
| C | `check_consistency.py` 집계 불일치 28건 | `1ae665d`에서도 같은 28건이고 M09 행이 같으므로 이번 변환과 무관합니다. M16·README 재집계 단위에서 처리할 일로 봅니다 |
| D | 5.3 en PNG 폭 2,167px의 표시 크기 | 2,200px 기준 안이지만 4개 중 가장 넓습니다. `check:render`의 `최소 축소` 값을 받지 못해 판단하지 않았습니다 |
| E | 4.5 콜드 스타트 그룹이 ASCII 괄호(환경 초기화 줄만)보다 넓게 "코드 다운로드 + 환경 초기화"를 묶음 | **수용.** 4.5 본문 "앞의 두 단계가 콜드 스타트"와 4.6 표가 두 단계라고 적으므로 그림이 본문에 더 맞습니다 |

## 8. R9 확인 내역

- ASCII 4블록의 노드·라벨이 그림에 모두 있습니다. 3.1의 "AWS Lambda (함수 코드)", 4.5의 단계별 괄호 설명, 5.7의 "양쪽 모두에 필요"까지 옮겨졌습니다.
- 본문에 "위 그림"·"아래 그림" 참조가 없습니다(en 217행 "grouping above"는 3.2 분류 표를 가리킴).
- 변환 뒤 남은 ` ```text ` 블록 7개는 수식, 오류 메시지, 핸들러 시그니처, CLI 구문, 빌드 옵션, 번호 단계 목록이라 그림 대상이 아닙니다. 박스 문자 후보는 0건입니다.
- 그림 앞뒤 본문 문장은 바뀌지 않았습니다(`git diff 1ae665d 2fed185`가 코드 블록 → 이미지 교체만 보여 줌).
