# M11 다이어그램 변환 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | M11 `M11-Microservices_Summary.md` (ko·en) |
| 범위 | `바뀐 절만`: 6.1절 그림 교체(L8·L9·R9), 이미지 참조 형식, 게이트 |
| 변경 커밋 | `3b44f36` (builder 변환) |
| 변환 직전 커밋 | `1ae665d` (builder 보고서 기준). M11 두 파일은 `1ae665d`와 `3b44f36^` 사이에 바뀌지 않았고, `3b44f36`의 diff만 해당합니다 |
| 기준 커밋 | `3b44f36` (`git log -1 --format=%h`) |
| 다시 읽은 출처 수 | 0. 그림 교체로 출처 줄·인용 URL이 바뀌지 않았고, 지시에 따라 이 모듈의 다른 재검증 내용은 다시 보지 않았습니다 |
| 대조 자료 | ASCII 원본(`git show 1ae665d:webapp/public/content/M11-Microservices_Summary.md` 6.1절, en 동일), 그림 소스 `pipeline/diagrams/src/m11-notes-publish-workflow.py`, 원문 대장 `pipeline/extracted/M11.txt`의 노트 게시 워크플로 슬라이드(595~634줄) |

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 2, 판단 보류 2)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M11-Microservices_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M11-Microservices_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| 게시 PNG와 `pipeline/diagrams/out/` 해시 | ko `3ee6619…`, en `527c117…` 모두 일치 |
| 이미지 참조 형식 | ko 549줄 `![…](/diagrams/m11-notes-publish-workflow.ko.png)`, en 549줄 `…en.png`. alt 있음, 언어 접미사 맞음 |

## 4. 항목별 확인 결과

### L8 그림과 ASCII 원본·본문 대조 (차단 없음)

| ASCII 원본 요소 | ko 그림 | en 그림 | 소스 | 판정 |
|---|---|---|---|---|
| 클라이언트 --POST--> API Gateway | 클라이언트 → ① POST → Amazon API Gateway | Client → ① POST → Amazon API Gateway | `client >> … >> api` | 일치 |
| API Gateway --시작--> 워크플로 | → ② 시작 → 워크플로 / AWS Step Functions | → ② Start → Workflow / AWS Step Functions | `api >> … >> wf` | 일치 |
| 워크플로 → 병렬 실행(로그 기록, 감정 탐지(Comprehend)) | 워크플로에서 ③ 병렬 실행 그룹 안 두 노드로 화살표 2개 | 같음 | `wf >> log`, `wf >> sentiment` | 일치 |
| 두 작업 → 합류 → [좋은가 나쁜가?] | 두 노드에서 판단 상자로 화살표 2개 | 같음 | `log >> check`, `sentiment >> check` | 일치(원본의 하단 합류선을 화살표 두 개로 표현) |
| 좋음 → 트랜잭션 기록, 나쁨 → 관리자 알림(SES) | ④ 좋음 → 트랜잭션 기록, ④ 나쁨 → 관리자 알림 / Amazon SES | ④ Good / ④ Bad, 같은 대상 | `check >> record`, `check >> notify` | 일치 |

- 화살표 방향은 PNG와 소스의 `>>` 모두 ASCII와 같습니다. `<<` 간선은 없습니다.
- 본문에 없는 관계를 더하지 않았습니다. 노드 8개, 간선 8개, 그룹 1개가 ASCII와 1:1로 대응합니다. builder 보고서에는 "간선 9개"라고 적혀 있지만 실제는 8개이고, 내용 차이는 없습니다.
- 서비스 이름 병기: 워크플로 노드의 `AWS Step Functions`는 6장 제목, 본문 "AWS Step Functions는 이러한 상호 작용의 서버리스 오케스트레이션을 제공합니다", 원문 대장 슬라이드의 "AWS Step Functions · 노트 게시 워크플로"가 뒷받침합니다. `Amazon Comprehend`, `Amazon SES`는 ASCII의 Comprehend·SES와 원문 대장("AmazonComprehend", "Amazon SES")에 있습니다.
- ko·en 구조: 소스에 언어 분기가 없고 모든 라벨이 `bi()` 또는 `s.node(…, ko, en)`라서 구조가 같습니다. 두 PNG를 열어 노드 배치와 화살표가 같음을 확인했습니다.

### L9 그림 품질 (권고 없음)

- 두 PNG를 통째로 보고, 워크플로·감정 탐지·관리자 알림 아이콘 아래 라벨과 판단 상자 주변 분기 라벨(④ 좋음/나쁨, ④ Good/Bad)을 2배로 잘라 확대해 봤습니다.
- 겹침, 잘림, 한글 깨짐이 없습니다. 아이콘 아래 라벨은 아이콘 가장자리와 가깝지만 닿지 않습니다. 분기 라벨은 간선 위쪽에 떨어져 있고 선에 닿지 않습니다.
- 아이콘 의미: Client, API Gateway, Step Functions, Comprehend, SES 아이콘이 각 노드와 맞습니다. 서비스가 아닌 단계(로그 기록, 판단, 트랜잭션 기록)는 아이콘 없는 상자라 서비스로 오해할 여지가 없습니다.
- ko PNG는 RGBA, en PNG는 RGB입니다. ko의 반투명 픽셀은 오른쪽 끝 한 열(x=2116)뿐이고 배경은 불투명 흰색이라 화면 영향이 없습니다.

### R9 ASCII 대체 부작용 (권고 없음)

- ASCII의 정보(노드 8개, POST·시작 라벨, 병렬 실행 구간, 합류, 좋음·나쁨 분기, Comprehend·SES)가 그림에 모두 있습니다.
- 새 번호 목록 1~4는 ASCII의 정보만 옮겼고 새 사실을 더하지 않았습니다. 그림의 ①~④와 목록 번호가 맞습니다(③ = 병렬 실행 그룹, ④ = 두 분기).
- 그림 앞 문장 "흐름은 다음과 같습니다."와 목록 뒤 "이 흐름의 주제는…"이 자연스럽게 이어집니다. "위 그림" 같은 참조 문구는 없고, 깨진 번호 참조도 없습니다.

## 5. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | R9 | webapp/public/content/en/M11-Microservices_Summary.md:553 | "The workflow runs log writing and sentiment detection (Comprehend) in parallel." | 그림 라벨 "Write log entry", ASCII 원본 "write log entry", en alt "writes a log entry" | 그림·원본과 같은 표현인 "The workflow writes a log entry and runs sentiment detection (Comprehend) in parallel."을 고려합니다. 윤문 단계에서 처리해도 됩니다 |
| 참고 | 문체 | webapp/public/content/en/M11-Microservices_Summary.md:554 | "records a transaction (good) or notifies an admin (bad, SES)" | ko 554줄 "좋으면 트랜잭션을 기록하고, 나쁘면 관리자에게 알립니다(SES)" | "records a transaction if the result is good, or notifies an admin through SES if it is bad"처럼 ko 구조에 맞추는 것을 고려합니다. 윤문 단계 몫입니다 |

## 6. 검증 불가 목록

없음.

## 7. 판단 보류 목록

| 항목 | 내용 | 의견 |
|---|---|---|
| 표시 크기에서 글자 가독성 | 그림 폭이 ko 2,117px, en 2,148px라 본문 폭에서 많이 축소됩니다. `check:render`의 `그림=n(최소 축소 …%)` 값이 프롬프트에 없어 판단하지 않았습니다 | 메인 에이전트가 묶음 렌더 검사의 최소 축소 값으로 다른 모듈 그림과 비슷한 수준인지 확인하면 됩니다. 라벨이 원본에서 22px 안팎이라 40%대로 축소되면 작게 보일 수 있습니다 |
| "② 시작"의 의미 | 원문 대장 슬라이드에는 "시작"(Rectangle 35)과 "종료"(Rectangle 37), "{데이터로부터}"·"{응답}"이 따로 있어, 원 슬라이드의 "시작"은 워크플로의 시작 상태였을 수 있습니다. ASCII 원본은 이를 "API Gateway --시작--> 워크플로"로 그렸고, 그림과 목록 2번("API Gateway가 워크플로를 시작합니다")은 그 해석을 그대로 옮겼습니다 | 그림 변환 기준(ASCII 원본)으로는 L8 위반이 아닙니다. 같은 절 본문이 API Gateway를 Step Functions 호출 진입점으로 설명하고 출처를 달고 있어 내용도 틀리지 않습니다. 고치지 않아도 된다고 봅니다. "종료"·응답 경로를 그림에 넣을지는 다이어그램 변환 범위 밖입니다 |

## 8. 기타

- 확대본은 `/tmp/m11v/`에 만들었습니다. 이 세션의 권한 규칙이 `rm`을 막아 지우지 못했습니다. 저장소 밖 임시 파일이라 작업에 영향은 없습니다.
