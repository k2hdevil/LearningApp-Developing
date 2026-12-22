# M07 다이어그램 변환 검증 보고

## 1. 대상·범위

| 항목 | 값 |
|---|---|
| 대상 | M07 `M07-Database1_Summary.md` (ko·en) |
| 작업 | 다이어그램 변환(D2), builder 보고서 `.agents/tasks/builder/20261222-1215-M07-diagrams.md` |
| 범위 | `바뀐 절만`: 5.1 AWS SDK 요청 처리 흐름(그림 `m07-sdk-request-flow`). L8·L9·R9와 기계 검사만 봄 |
| 변환 직전 커밋 | `1ae665d` (ASCII 원본은 `git show 1ae665d:webapp/public/content/M07-Database1_Summary.md`의 5.1절) |
| 변환 커밋 | `3cb7fd2` |
| 기준 커밋(HEAD) | `2fed185` (3cb7fd2 이후 M07 파일·그림·소스 변경 없음, `git diff 3cb7fd2 HEAD` 비어 있음) |
| 다시 읽은 출처 | 2건(tier1, `@aws-docs` MCP): 5.1절이 인용한 [Overview of AWS SDK support for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.SDKOverview.html), 그림 라벨 "REST API" 확인용 [DynamoDB low-level API](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.LowLevelAPI.html) |

## 2. 판정

**PASS** (차단 0 · 권고 2 · 참고 0 · 판단 보류 2)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M07-Database1_Summary` | ko 통과, en 통과(`2개 대상 검사 완료 · 통과 2 · 실패 0`). 경고는 `AWS SDK for Java 1.x` 9번 경고 로케일별 4건뿐이며 이번 변경과 무관 |
| `python3 pipeline/check_parity.py M07-Database1_Summary` | `일치` (`1개 모듈 · 일치 1 · 불일치 0`) |
| 이미지 참조 형식 | ko 781행 `![…](/diagrams/m07-sdk-request-flow.ko.png)`, en 781행 `…en.png`. alt 있음, 언어 접미사 맞음, 파일 존재(ko 1,376×461, en 1,456×461, 둘 다 2,200px 이하) |

`check_consistency.py`는 이번 지시 범위(그림 변환)가 아니어서 돌리지 않았습니다.

## 4. L8 대조 (그림 ↔ ASCII 원본 ↔ 본문 ↔ 출처)

소스 `pipeline/diagrams/src/m07-sdk-request-flow.py`는 언어 분기가 없고 모든 라벨이 `s.node(…, ko, en)`/`bi()`이므로 ko·en 구조가 같습니다. PNG 두 장을 열어 확인한 결과도 같습니다.

| 그림 요소 | 소스 | ASCII 원본 | 본문·출처 | 판정 |
|---|---|---|---|---|
| 노드 애플리케이션(Client 아이콘) | `app` | `애플리케이션` | 표 1단계, 출처 1단계 | 일치 |
| 노드 AWS SDK + "객체 지속성·문서·하위 수준 인터페이스" | `sdk` (ToolsAndSdks) | 상자 안 세 항목 | 표 2단계(네 옵션 중 세 개), 5.2절 "세 인터페이스" | 일치. 상위 수준 인터페이스는 ASCII에도 없었음 |
| 노드 Amazon DynamoDB (AWS 클라우드) | `ddb` | `DynamoDB (AWS 클라우드)` | 본문 전반 | 일치. 서비스 전체 이름 표기 |
| 애플리케이션 → AWS SDK "요청"(실선) | `app >> request >> sdk` | `요청 ───▶` | 본문 "양방향으로 흐릅니다" | 일치 |
| AWS SDK → 애플리케이션 "응답"(점선) | `app << async_flow << sdk` | `◀─── 응답` | 표 6단계 "응답을 처리해 애플리케이션에 전파" | 일치 |
| AWS SDK → DynamoDB "HTTP(S) REST API"(실선) | `sdk >> request >> ddb` | `HTTP(S) ──▶ / REST API` | 표 3·4단계 | 방향 일치. "REST API" 문구는 판단 보류 6-1 |
| DynamoDB → AWS SDK "응답"(점선) | `sdk << async_flow << ddb` | `◀──` (라벨 없음) | 표 5단계 "HTTP 200 … 또는 오류 코드 반환" | 일치. 라벨 "응답"은 5단계로 뒷받침됨 |

본문에 없는 관계 추가, 빠진 관계, 반대 방향 화살표, ko·en 구조 차이는 찾지 못했습니다. 점선은 키트 규약(`style.py` 243행 "응답·비동기·관리 점선")대로 응답을 뜻합니다.

## 5. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L9 | `webapp/public/diagrams/m07-sdk-request-flow.en.png` (본문 en:781) | 두 점선 간선의 라벨 `Response` | PNG를 3배 확대(구간 x 270–630, 830–1180 / y 170–300)해 보니 아래로 휘는 점선이 `Response`의 `p` 아래 꼬리와 글자 밑부분을 지나갑니다. ko의 `응답`은 짧아 선에 닿지 않습니다 | 응답 간선 라벨을 선에서 띄우도록 소스에서 조정합니다(예: 응답 간선 라벨을 `"Response\n "` 처럼 아래쪽 여백 줄을 넣거나 m09 소스처럼 빈 줄로 밀기, 또는 `nodesep`/`ranksep`을 늘려 곡률을 줄이기). 키트 코드는 고치지 않습니다 |
| 권고 | L9 | `m07-sdk-request-flow.ko.png`·`.en.png` (본문 ko·en:781) | 요청 간선 라벨 `HTTP(S)\nREST API`, en `Request` | 확대본에서 `REST API` 글자 밑변이 실선에 붙어 있고(ko·en 모두), en `Request`의 `q` 꼬리가 실선을 가로지릅니다. 읽기는 되지만 스킬 L9의 "라벨이 선에 닿음"에 해당합니다 | 요청 간선 라벨 끝에 빈 줄을 하나 더해(`"HTTP(S)\nREST API\n "`, `"Request\n "`) 라벨을 선 위로 띄웁니다 |

차단·참고 항목은 없습니다.

## 6. R9 점검 (ASCII 대체 부작용)

| 항목 | 결과 |
|---|---|
| ASCII 정보 보존 | 상자 3개, 양방향 화살표 2쌍, 라벨(요청·응답·HTTP(S)·REST API), SDK 세 인터페이스, "(AWS 클라우드)"가 모두 그림에 있습니다. 세 인터페이스는 글머리표 세 줄에서 한 줄 "객체 지속성·문서·하위 수준 인터페이스"로 줄었지만 정보는 같습니다 |
| 번호 목록 | 그림 뒤 6단계 표는 변환 전부터 있던 것(3cb7fd2 diff에 표 변경 없음)으로 새 내용을 더하지 않았습니다 |
| "위 그림"·번호 참조 | M07 ko·en 본문에 "위 그림"·"아래 그림"·figure 참조가 없습니다(`grep` 결과 781행 이미지 한 줄뿐) |
| ASCII 원본 삭제 | ko·en 모두 `text` 코드 블록 8줄이 지워지고 이미지 한 줄로 바뀌었습니다(결정 #28 준수) |

R9 발견은 없습니다.

## 7. 검증 불가 목록

없음.

## 8. 판단 보류 목록

| # | 항목 | 이유 | 의견 |
|---|---|---|---|
| 6-1 | 그림 라벨 "REST API"(ko·en) | 5.1절 출처 [Overview of AWS SDK support for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.SDKOverview.html)는 "HTTP(S) requests for use with the low-level DynamoDB API"라고만 쓰고, [DynamoDB low-level API](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.LowLevelAPI.html)는 "HTTP(S) `POST` requests", "JSON as a wire protocol format"이라고 씁니다. 두 문서 모두 "REST"라는 말을 쓰지 않습니다. 다만 이 라벨은 ASCII 원본(교재 유래)에 이미 있었고 변환이 새로 만든 관계가 아니며, 본문 문장에도 "REST"는 없습니다 | 변환 결함(L8)으로 보지 않습니다. 다음 재검증이나 윤문 전 사실 정리 때 라벨을 출처 표현에 맞춰 `HTTP(S)\n하위 수준 API` / `HTTP(S)\nlow-level API`로 바꾸는 것을 권합니다. 교재 표기와 다르게 바꾸면 N장 대조 여부도 함께 판단해야 하므로 builder가 근거를 다시 읽고 정합니다 |
| 6-2 | 표시 크기에서 글자 판독성 | 부르는 쪽 프롬프트에 `check:render`의 `그림=n(최소 축소 …%)` 값이 없습니다 | 메인 에이전트가 묶음 렌더 검사를 돌린 뒤 M07 값을 확인합니다. 원본 폭 1,376/1,456px에 글자가 크게 그려져 있어 큰 문제는 없을 것으로 봅니다 |

아이콘 이용 조건(builder 보고서 3번 "LICENSE-NOTES 기준으로 확인되지 않음")은 이 검증 범위 밖이라 판정하지 않았습니다.
