# M14 다이어그램 변환 검증 보고서

## 1. 대상·범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M14-Observability_Summary.md`, `webapp/public/content/en/M14-Observability_Summary.md` |
| 범위 | 바뀐 절만: 3.1절(`m14-three-pillars`), 11.1절(`m14-trace-structure`). L8·L9·R9 중심 |
| 기준 커밋 | `822fce3`(HEAD). 변환 직전 `fed8a50`, 변환 커밋 `c7407f2` |
| builder 보고서 | `.agents/tasks/builder/20261222-1330-M14-diagrams.md` |
| 다시 읽은 출처 | 2건(둘 다 tier1, `@aws-docs` MCP). [Observability with Logs, Traces, and Metrics](https://docs.aws.amazon.com/reference-architecture-diagrams/latest/observability-logs-traces-metrics/observability-logs-traces-metrics.html)(3.1절), [AWS X-Ray concepts](https://docs.aws.amazon.com/xray/latest/devguide/xray-concepts.html)(11.1절) |
| 연 PNG | `m14-three-pillars.ko/en.png`, `m14-trace-structure.ko/en.png` 4개 모두 열어 봄. 라벨이 아이콘에 가까운 곳 3군데는 잘라서 확대해 봄 |

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 2)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M14-Observability_Summary` | ko 통과, en 통과(`2개 대상 검사 완료 · 통과 2 · 실패 0`). 경고는 `AWS SDK for Java 1.x` 지원 종료 알림이 로케일마다 5건이며, 이번 변환 전부터 있던 것입니다 |
| `python3 pipeline/check_parity.py M14-Observability_Summary` | `일치`(`1개 모듈 · 일치 1 · 불일치 0`). 그림 이름과 순서도 ko·en이 같습니다 |
| `python3 pipeline/check_consistency.py` | `집계 검사: 불일치 32건`. M16 2.1 표와 README 수치가 재검증 뒤 facts와 어긋난 상태입니다. 이번 변환 커밋은 N장, 출처 줄, citations, deprecations를 건드리지 않았으므로 이 불일치와 관계가 없습니다. content-rules 5장이 "M01~M15 재검증 뒤 M16·README 재집계에서 0으로 맞춘다"고 정한 일시 상태라서 차단에 넣지 않고 판단 보류에 적습니다 |
| PNG 폭 | `m14-three-pillars` 1,239×1,237(ko·en), `m14-trace-structure` 1,841×461(ko·en). 모두 2,200px 이하 |
| 게시 PNG와 `out/` PNG 해시 | 4개 모두 같음 |
| 박스 문자 grep(`┌└▶▼+---->──`) | ko·en 모두 0건(변환 전 ko 2블록) |

## 4. 대조 결과 요약

### 4.1 `m14-three-pillars` (3.1절)

| 그림 요소 | 근거 | 판정 |
|---|---|---|
| 지표 → CloudWatch 지표, 로그 → CloudWatch Logs, 트레이스 → AWS X-Ray | 3.1절 표 "담당" 열 | 일치. ASCII에서는 "CloudWatch Logs / AWS X-Ray"가 트레이스 줄에 붙어 있어 대응이 모호했는데, 그림이 표 기준으로 정리했습니다. 새 사실은 없습니다 |
| 세 요소 → 관측가능성 화살표 3개, 관측가능성 → "문제의 존재와 이유를 파악" | ASCII 원본(`fed8a50` 161~163행), 그림 앞 문단("상관 관계를 파악해야 성립", "원인을 찾습니다") | 일치. 방향도 같습니다 |
| 세 요소가 지표·로그·트레이스라는 것 | 출처 페이지 "Applications, services, and containers produce three types of signals: logs, metrics, and traces." | 일치 |
| ko·en 구조 | 소스에 언어 분기가 없고 라벨이 모두 `bi()` 형태(`s.node(..., ko, en)`) | 같음 |
| 아이콘 | `Cloudwatch`, `CloudwatchLogs`, `XRay` | 의미에 맞음 |

### 4.2 `m14-trace-structure` (11.1절)

| 그림 요소 | 근거 | 판정 |
|---|---|---|
| 최종 사용자, ① API/PROD 세그먼트, ② AWS::Lambda, ③ listFunction 세그먼트, ④ List 하위 세그먼트, ⑤ Notes 테이블 | ASCII 원본(`fed8a50` 1166~1171행) | 6개 모두 있음. 빠진 노드 없음 |
| ASCII 부가 정보(Stage: Prod GET invoke: listFunction, 초기화 / 호출, 쿼리: Notes) | 그림 아래 번호 목록 1·3·5 | 모두 옮겨졌고 새 정보는 없습니다 |
| API/PROD에 API Gateway 아이콘, Notes 테이블에 DynamoDB 아이콘 | 11.2절 "위 트레이스 구조에는 DynamoDB `Notes 테이블` 노드", 출처의 서비스 그래프 서술 | 맞음 |
| AWS::Lambda(서비스)와 listFunction(함수)을 따로 둔 것 | 출처 "nodes for the API, the Lambda service, and the Lambda function all appear as separate, but connected, nodes on the trace map" | 맞음 |
| ③ → ④ → ⑤ 화살표 체인 | 출처 "A segment can break down the data about the work done into subsegments", 11.1절 세그먼트 표 "수행한 작업: … 하위 세그먼트" | ASCII의 들여쓰기가 뜻하던 "④는 ③ 안에 기록된다"는 포함 관계가 그림에서 사라졌습니다. 권고 R9로 올리고, L8 여부는 판단 보류에 적습니다 |
| 11.2절 "위 트레이스 구조에는 … 노드가 있습니다" | 그림에 ⑤ DynamoDB 테이블 노드 있음 | 참조가 맞습니다 |
| ko·en 구조 | 소스에 언어 분기 없음 | 같음 |

### 4.3 바꾸지 않은 후보 (builder 4장)

남은 `text` 블록 4개를 직접 열어 봤습니다. 5.3절 측정 기준 조합 4줄(값 목록), 8장 비정형 로그 한 줄, 가용성 공식, 13.1절 교재 `put-metric-alarm` 명령입니다. 넷 다 서비스 사이 흐름이 아니므로 그대로 둔 판단이 맞습니다.

### 4.4 본문 흐름

- 3.1절은 그림 앞뒤 문단이 그대로 이어지고 빈 줄도 맞습니다(ko 159·161행, en 161·163행이 빈 줄).
- 11.1절은 "다음과 같습니다" 다음에 그림, 번호 목록 1~5(그림 ①~⑤와 대응), 개념 표 순서입니다. 목록과 표 사이에 빈 줄이 있어 표가 목록에 흡수되지 않습니다.
- alt는 ko·en 모두 있고 "그림"·"다이어그램"으로 시작하지 않습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | R9 | `webapp/public/content/M14-Observability_Summary.md:1161`, `en/…:1205`, `pipeline/diagrams/src/m14-trace-structure.py:25-29` | ko alt "최종 사용자의 요청이 API/PROD 세그먼트, AWS::Lambda, listFunction 세그먼트, List 하위 세그먼트를 거쳐 Notes 테이블 쿼리로 이어지는 트레이스 구조" / en alt "An end user's request passes through … the List subsegment to a query on the Notes table in the trace structure" | ASCII 원본(`git show fed8a50:webapp/public/content/M14-Observability_Summary.md` 1166~1171행)은 `└─` 들여쓰기로 ④ List가 ③ listFunction 세그먼트 **안의** 하위 세그먼트임을 보였습니다. 출처 [AWS X-Ray concepts](https://docs.aws.amazon.com/xray/latest/devguide/xray-concepts.html) Subsegments 절도 "A segment can break down the data about the work done into subsegments"라고 씁니다. 그림은 ④를 ③과 ⑤ 사이의 독립 상자로 두고 화살표로 이어서, 요청이 하위 세그먼트라는 별도 단계를 지나는 것처럼 읽힙니다. alt의 "거쳐"/"passes through"가 이 해석을 굳힙니다. 11.1절은 세그먼트와 하위 세그먼트의 차이를 가르치는 절이라 이 손실이 학습 내용에 바로 닿습니다 | 둘 중 하나를 권합니다. (a) 키트의 `s.group()`으로 "③ listFunction 세그먼트" 그룹을 만들어 ④ List 상자를 그 안에 넣고, ④ → ⑤ 화살표를 둡니다. (b) 그림은 그대로 두고 문장만 고칩니다. ko alt: "listFunction 트레이스에서 최종 사용자, API/PROD 세그먼트, AWS::Lambda, listFunction 세그먼트, 그 안의 List 하위 세그먼트, Notes 테이블이 상위에서 하위로 이어지는 구조". en alt: "In the listFunction trace, the end user, the API/PROD segment, AWS::Lambda, the listFunction segment, the List subsegment inside it, and the Notes table follow from parent to child". 번호 목록 4: "`List` 하위 세그먼트입니다. ③ 세그먼트 안에 기록됩니다." / "`List` subsegment. It is recorded inside segment ③." 둘 다 ASCII와 출처에 있는 정보만 씁니다 |
| 참고 | L9 | `webapp/public/diagrams/m14-trace-structure.{ko,en}.png`(① ③ 라벨), `m14-three-pillars.{ko,en}.png`(지표·트레이스 라벨) | 노드 라벨 첫 줄이 아이콘 아래 가장자리와 수 px 간격 | 확대본으로 확인. 겹치거나 잘리지 않았고 한글 깨짐도 없습니다. 키트 기본 배치입니다 | 고치지 않아도 됩니다 |
| 참고 | L9 | `webapp/public/diagrams/m14-three-pillars.{ko,en}.png` | 로그 아이콘(`CloudwatchLogs`)만 배경 사각형이 없는 선 그림 | 키트가 제공하는 아이콘 그대로입니다. 의미는 맞습니다 | 고치지 않아도 됩니다 |

## 6. 검증 불가·판단 보류

### 검증 불가

없음. 다시 읽은 출처 2건 모두 MCP로 읽었습니다.

### 판단 보류

| 항목 | 이유 |
|---|---|
| `m14-trace-structure`의 ③ → ④ → ⑤ 체인을 L8(본문에 없는 관계, 차단)로 볼지 | 화살표 방향은 ASCII의 상위 → 하위 순서와 같고, 트리를 화살표로 그리는 관례도 있어 "틀린 관계"라고 단정하기 어렵습니다. 다만 출처의 서비스 그래프에는 하위 세그먼트가 별도 노드로 나오지 않고 엣지 정보로 쓰입니다("the edge between the two nodes uses the upstream service's subsegment"). 그래서 위 R9 권고로 올리고 차단으로는 올리지 않았습니다 |
| 표시 크기에서 글자 가독성(`check:render`의 최소 축소율) | 메인 에이전트가 돌린 `check:render` 값이 프롬프트에 없습니다. 원본 PNG에서는 두 언어 모두 라벨이 읽힙니다. `m14-trace-structure`는 폭 1,841px이라 본문 폭에서 줄어들 수 있으니 렌더 결과의 `최소 축소`가 45% 아래인지 확인이 필요합니다 |
| `check_consistency.py` 불일치 32건 | M16·README 집계와 facts의 어긋남입니다. 이번 변환과 관계없고, content-rules 5장에 따라 묶음 6(M16 재집계)에서 맞출 대상입니다 |
| 아이콘 이용 조건 | builder 보고서대로 `pipeline/diagrams/LICENSE-NOTES.md` 기준 미확인 상태입니다. 검증 범위 밖입니다 |
