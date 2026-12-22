# M11 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M11 모던 애플리케이션 구축: `webapp/public/content/M11-Microservices_Summary.md`(ko), `webapp/public/content/en/M11-Microservices_Summary.md`(en), `pipeline/facts/citations/M11.json`, `pipeline/facts/deprecations/M11.yaml` |
| 범위 | `바뀐 절만`. 비교 `git diff b763459..4db67c6`. 바뀐 절은 2.1, 2.3, 2.4, 3.9, 4.2, 4.5, 4.6, 7.5, 7.7, 8.2, 9장 머리, 9.2, 10.1, 10.4(바뀐 행), 10.5(바뀐 행)입니다. 같은 H2 안에서 바뀌지 않은 절은 오늘(2026-12-22) 이전 검증에서 확인했고 `b763459` 이후 바뀌지 않았으므로 다시 보지 않았습니다 |
| 기준 커밋 | `4db67c6`(builder 수정 1차). 현재 HEAD `ba30955`이고, `4db67c6..HEAD`에서 M11 파일 4개는 바뀌지 않았습니다 |
| 이전 산출물 | `.agents/reviews/verify/20261222-1012-M11/report.md`, `findings.json` (FAIL: 차단 1, 권고 10) |
| builder 보고서 | `.agents/tasks/builder/20261222-1023-M11-fix-round1.md`. 처리표는 참고만 하고 항목마다 diff와 문서로 직접 확인했습니다 |
| 다시 읽은 출처 | **13개**. tier1 12개는 AWS Documentation MCP(`read_documentation`·`read_sections`)로 읽었습니다: `lambda/latest/dg/nodejs-handler.html`, `step-functions/latest/dg/tutorial-create-iterate-pattern-section.html`, `whitepapers/latest/microservices-on-aws/microservices-on-aws.html`, `lambda/latest/dg/lambda-concurrency.html`, `decision-guides/.../fargate-or-lambda.html`, `decision-guides/.../choosing-aws-serverless-service.html`, `step-functions/latest/dg/state-choice.html`, `step-functions/latest/dg/supported-services-awssdk.html`, `step-functions/latest/dg/integrate-services.html`, `step-functions/latest/dg/monitoring-logging.html`, `IAM/latest/UserGuide/reference-arns.html`, `accounts/latest/reference/manage-acct-identifiers.html`. tier2 1개(`aws.amazon.com/serverless/`)는 `web_fetch`로 읽었습니다 |
| 그 밖에 읽은 것 | `pipeline/extracted/M11.txt`(교재 추출본, 2.1 정의·4.2 끝 문장·슬라이드 27 인용부호 확인), `M09-Compute_Summary.md` 2.4·4.7절(상호 참조 대상), `.agents/tasks/cross-module-notes.md` |
| 생략한 단계 | 다이어그램 검증(L8·L9·R9): M11은 그림을 바꾸지 않았습니다. 문체 잔존: 윤문 전입니다 |

모듈 범위(학습 목표): 기존 아키텍처의 과제, 마이크로서비스 아키텍처와 이점, 마이크로서비스 설계, 모놀리스 디커플링, AWS Step Functions로 Lambda 함수를 조정하는 방법입니다. Lambda 자체의 동시성·시간 제한은 모듈 9가 다룹니다.

## 2. 판정

**PASS (차단 0)**. 권고 1, 참고 4.

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M11-Microservices_Summary` | 통과 2 · 실패 0 (ko, en) |
| `python3 pipeline/check_parity.py M11-Microservices_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 28건. M11 몫은 M16(ko·en) 2.1 표 M11 행 `문서 (15, 8, 5, 1, 1) / deprecations (7, 7, 0, 0, 0)` 두 줄입니다. 나머지는 다른 모듈과 README 합계입니다. 지시에 따라 `참고`로 둡니다(cross-module-notes `M11-4`에 새 수치가 기록됨) |

## 4. 이전 지적의 해소 확인

| # | 이전 등급·코드 | 지적 | 판정 | 직접 확인한 것 |
|---|---|---|---|---|
| 1 | 차단 L4 | 7.7 콜백 핸들러(Node.js 24 이상 미지원) | **해소** | ko·en 945~969행. 코드가 `export const handler = async (event) => { let { index, step, count } = event.iterator … return { index, step, count, continue: index < count } }`로 바뀌었습니다. 문서의 async 서명(`export const handler = async (event) => { };`, "async function handlers (recommended)")과 형태가 같고, 입력 구조(`event.iterator`)와 반환 필드는 튜토리얼 Step 1 코드·Step 2 테스트 출력(`index`, `step`, `count`, `continue`)과 같습니다. 코드 앞 표시 문장(951행)은 문서의 "Callback-based function handlers are only supported up to Node.js 22. Starting from Node.js 24, asynchronous tasks should be implemented using async function handlers."와 "We recommend that you use async/await … instead of using callbacks"를 범위를 넘지 않고 옮겼고, 튜토리얼 원문과 다르다는 점을 밝힙니다. 코드 뒤 출처 줄 `Define Lambda Event Function handler in Node.js`(ko·en)가 있고, citations `nodejs-handler-callback`(mcp, confirmed)이 더해졌으며 `iterate-tutorial` `recheck_note`도 갱신됐습니다. 교재에 핸들러 코드가 없으므로 deprecations 미등재는 맞고 10.4에 행이 있습니다 |
| 2 | 권고 L3 | 2.1 "AWS의 정의" 단정 | 해소(결정 사항) | 97~99행. 단정을 거두고 10.5로 안내합니다. 10.5 첫 행이 "본문 2.1은 이 정의를 출처 없이 옮기고 이 절로 안내합니다"로 실제 처리와 맞습니다. 교재 원문(추출본 127행)과 같은 문장이라 사실이 더해지지 않았습니다 |
| 3 | 권고 L3 | 2.3 "다섯 특징이 백서와 일치" | 해소 | 138행 "작고 소결합된 서비스라는 점은 백서의 서술과 같은 방향". 백서 "small, loosely coupled services"와 맞습니다. 이어지는 "투 피자 팀", "생성부터 배포·유지 관리까지 전적인 책임"은 백서 Modernizing to microservices 절("two pizza teams", "Teams take full responsibility for their services, from creation to deployment and maintenance")에 있습니다 |
| 4 | 권고 L3 | 8.2·7.5·10.4 `Choice`의 빈도·무조건 실패 단정 | 해소 | 8.2(1060행) "실패할 수 있습니다", 7.5(826행) "`Default`를 빠뜨리면 … 멈출 수 있어", 10.4 `Choice`·SDK 행도 같은 수준입니다. `supported-services-awssdk.html` "Step Functions cannot autogenerate IAM policies for AWS SDK integrations…", `state-choice.html` "If no Choices evaluate to true … and no Default is provided, the state machine will throw an error"와 맞습니다 |
| 5 | 권고 L7 | 4.5 출처 줄 제목 | 해소 | ko·en 488행과 10.4 동시성 행 링크 제목이 "Understanding Lambda Event Function scaling"입니다. 현재 페이지 제목과 같습니다 |
| 6 | 권고 R2 | 4.5 동시성 표 중복 | 해소 | 486행 두 문장. "리전당 … 기본 1,000, 증액 요청 가능 … 같은 계정의 마이크로서비스들이 이 한도를 함께 씁니다"는 문서 "total concurrency limit of 1,000 concurrent executions across all Event Functions in an AWS Region", "request a quota increase"와 맞습니다. 빠진 정의·계산식·예약/프로비저닝 동시성은 M09 4.7절(571행~)에 모두 있어 정보 손실이 없습니다 |
| 7 | 권고 R2 | 4.6 비교 표·"문서마다 수치가 다릅니다" 문단 중복 | 해소(결정 사항) | 492~494행. 첫 문단은 `fargate-or-lambda.html`("serverless compute engine for containers", "ideal for long-running applications, microservices, or batch processing", "runs your code as functions in response to events", "best suited for event-driven applications")과, 둘째 문단은 `choosing-aws-serverless-service.html`("Fargate suits a microservice that primarily handles batch data processing. Lambda is simpler to deploy and maintain for on-demand processing")과 맞습니다. 빠진 실행 시간·상태·동시성 비교는 M09 2.4절 표에 있습니다. 15분·30분 차이는 4.6에 "문서마다 15분·30분"으로 남고 10.5에 근거가 있습니다 |
| 8 | 권고 R3 | 2.2·2.3 백서 문장, 2.3·3.9 "전적인 책임" 반복 | 해소 | 2.3의 백서 요약 인용이 빠졌고(2.2에 남음), 3.9(385행)에서 책임 구절이 빠졌습니다(2.3에 남음). 3.9의 "애자일 개발 촉진"은 백서 "It encourages agile development, where teams work in quick cycles"와 맞습니다 |
| 9 | 권고 R3 | 4.1·4.2 제품 페이지 문장, 9.2 표 아래 되풀이 | 해소 | 4.2(417행)에서 제품 페이지 문장이 빠지고 4.1 링크로 바뀌었습니다. 9.2 표 아래 문단이 없어졌습니다. 4.2 끝의 "이러한 오버헤드가 줄어들면…"은 교재 강사 노트(추출본 424행) 문장이고, 4.2의 출처 줄 `Serverless on AWS`는 표의 "인스턴스 프로비저닝·서버 패치가 없어짐" 행을 받칩니다("eliminate infrastructure management tasks like capacity provisioning and patching") |
| 10 | 권고 R6 | 9장 머리 데모 대조 문장 | 해소 | 1258행 "상태 머신을 배포하기 전에 개별 상태를 확인하는 방법은 다음과 같습니다." en 같은 위치도 같습니다 |
| 11 | 권고 R7 | 2.4 강사 대상 메타 서술 | 해소 | 146행 "이 단서가 중요한 이유는 두 가지입니다." / en "This caveat matters for two reasons." |
| H1 | 판단 보류 | `slide16-strikethrough-lost`, `slide27-smart-quotes` | 처리됨(결정 사항) | 아래 5장 |

## 5. 수정으로 새로 생긴 문제 점검

| 점검 | 결과 |
|---|---|
| N장 행 ↔ deprecations 1:1 (C3) | deprecations 7건이 모두 `incorrect`이고 10.1 7행과 순서·내용이 1:1입니다(`workflow-studio-name`, `account-id-five-digits`, `state-types-seven-vs-eight`, `io-fields-mismatch`, `slide18-three-layers-vs-nine`, `slide36-title-and-comment`, `slide27-smart-quotes`). `changed`·`discouraged`·`ended` 0건이고 10.2·10.3은 "해당 없음"입니다. `slide16-strikethrough-lost`는 YAML·본문·citations 어디에도 id가 남지 않았습니다 |
| 이동한 항목의 사실 보존 | 취소선 소실 행은 10.5 새 행으로 옮겨졌고 "7개 항목이 같은 텍스트로 추출", "취소선을 넣었을 수 있으나 텍스트만으로 구분 안 됨", "4.2 표는 이 자료가 정리한 것"을 모두 유지합니다. 옛 deprecations `detail`의 근거(서버리스 정의 문장)는 4.2 본문에 "4.1절의 서버리스 컴퓨팅 정의"로 남아 있습니다. 4.2의 분류 안내 링크도 10.1에서 10.5로 바뀌어 행 위치와 맞습니다 |
| `slide27-smart-quotes` 근거 | 추출본 774·779·784·785행은 `“`, 791행 `"Next": "Iterator"`는 곧은 인용부호입니다. 10.1 "확인된 내용"과 YAML `detail`의 서술이 추출본과 맞습니다 |
| 10.1 머리 문장 건수 | "앞의 네 항목 … 뒤의 세 항목"(ko·en). 실제 행은 외부 근거 4행 + `—` 3행으로 맞습니다. 10.5 "교재 자체의 표기 오류 세 건"의 세 항목도 10.1 뒤 세 행과 같습니다 |
| 4.5·4.6 축약의 정보 손실 | 위 4장 6·7번. 빠진 내용은 모두 M09 2.4·4.7절에 있고 상호 참조(C7)가 가리키는 절이 실제 그 내용을 담고 있습니다. 4.5·4.6은 🆕 절이고 출처 줄이 남아 있습니다 |
| L5·시점어 | 바뀐 문장에 "최신·최근·새로운"이나 미래형 날짜가 없습니다. "현재 런타임"은 Node.js 24 지원 문서에 기댄 표현입니다 |
| L6 ko·en | 바뀐 문장 전부를 diff로 대조했습니다. 숫자(1,000, 15분·30분, Node.js 22·24), 절 번호, 부정·긍정이 두 로케일에서 같습니다 |
| R6 잔존 | N장 밖 본문에 "교재는·슬라이드·강사 노트·책에는·강의에서·데모에서" 대조 문구가 남지 않았습니다(표기 설명 22행과 이전 참고 6.7 문장 제외) |
| 자격 증명 형태 문자열 | 바뀐 부분에 `AKIA`·`AIDA`·`ASIA` 문자열이 없습니다. 계정 ID 예시 `123456789012`만 있습니다 |

## 6. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 권고 | L7 | `pipeline/facts/citations/M11.json:397` (`fargate-vs-lambda-reuse-m09`의 `recheck_note`) | "본문 4.6 표는 Lambda 문서의 30분을 주 수치로 쓰고 15분을 병기, 차이를 밝히고 N.4·N.5 에 반영" | ko·en 4.6(490~498행)에는 이제 표가 없고, 한쪽 수치를 주 수치로 쓰지 않으며 "문서마다 15분·30분"만 쓴 뒤 모듈 9 2.4절로 안내합니다(10.5 해당 행도 그렇게 적음). 기록이 바뀐 본문을 따라가지 않았습니다 | `recheck_note` 끝에 "검증 수정 1차(2026-12-22): 4.6의 비교 표와 문단을 지우고 용도 구분 두 문장과 모듈 9 2.4절 참조로 줄임. 본문은 '문서마다 15분·30분'만 쓰고 한쪽 수치를 단정하지 않음."을 더하고 "본문 4.6 표는 …" 구절을 과거 처리로 고칩니다 |
| 참고 | C2 | `M16-NewFeatures_Summary.md` 2.1 표 M11 행(ko·en), README 합계 | `문서 (15, 8, 5, 1, 1) / deprecations (7, 7, 0, 0, 0)` | `check_consistency.py` | M16 재집계 때 처리(cross-module-notes `M11-4`) |
| 참고 | C7 | `.agents/tasks/cross-module-notes.md:41` (행 `M09-3` 상태 칸) | "M11 처리함(2026-12-22): 4.6절 표에 Lambda 호출당 최대 30분(Lambda 문서)을 주 수치로, … 15분을 병기" | 4.6 표가 지워져 상태 칸 설명이 지금 본문과 다릅니다 | 메모 파일이므로 고치지 않아도 됩니다. builder가 다음에 M11 몫을 손볼 때 상태 칸을 "4.6은 문서마다 15분·30분만 쓰고 M09 2.4절로 안내"로 바꾸면 됩니다 |
| 참고 | L2(판단 보류) | ko·en 494행 (4.6) | "Lambda 호출당 시간 제한(문서마다 15분·30분)" | 30분의 근거 `lambda-services.html`의 출처 줄이 4.6에서 빠졌습니다. 같은 H2(4장)의 4.4 출처 줄(482행)과 citations `lambda-event-sources-reuse-m09`("Event Function 이 최대 30분")에는 남아 있어 게이트 기준(H2 단위)으로는 출처가 있습니다 | 그대로 둬도 됩니다. 절 단위로 근거를 바로 보이게 하려면 4.6 끝에 `Invoking Lambda with events from other AWS services` 출처 줄을 되살립니다(ko·en) |
| 참고 | L3 | ko 951·1406행, en 951·1406행 (7.7, 10.4) | "Node.js 24부터는 비동기 작업을 async 핸들러로 구현해야 합니다" / "must be implemented with async function handlers" | 문서 원문은 "should be implemented using async function handlers"입니다. 같은 노트가 콜백 방식은 "only supported up to Node.js 22"라고 하므로 실질적인 의미는 같습니다 | 고치지 않아도 됩니다. 영어 윤문 때 원문에 맞춰 "should"로 바꿀지 볼 수 있습니다 |

이전 보고서의 참고 항목(6.7 "처음에 느리게 느껴진다면", 6~7장 "흔한 오해" 구조, README 모듈 11 제목, M09:140 갱신일, en em dash)은 이번 수정 범위 밖이라 변동이 없고 다시 세지 않았습니다.

## 7. 검증 불가 · 판단 보류 · 판단 필요 항목

### 검증 불가

없습니다. 이번에 읽으려 한 13개 출처를 모두 읽었습니다.

### 판단 보류

| # | 항목 | 이유 |
|---|---|---|
| P1 | 4.6의 30분 수치 출처 줄 위치(6장 참고 L2) | H2 단위로는 출처가 있어 규칙 위반이 아닙니다. 절 단위로 근거를 보여야 하는지는 규칙에 정해져 있지 않습니다 |

### 판단이 필요한 항목 (의견)

| # | 항목 | 선택지 | verifier 의견 |
|---|---|---|---|
| 1 | 권고 L7(`fargate-vs-lambda-reuse-m09` `recheck_note`) | (가) 지금 고친다 (나) 재검증이 PASS이므로 run-log에 "남은 권고"로 남긴다 | 자율 진행 방침상 (나)가 기본입니다. 고치는 데 한 줄이면 되므로 다음에 M11을 여는 작업(윤문 등)에서 함께 고치기를 권합니다. 본문 사실에는 영향이 없습니다 |
| 2 | 결정 사항 확인: 4.6 축약, `slide16`·`slide27` 처리, 2.1 단정 거둠 | 결정대로 둠 | 모두 결정대로 처리됐고 사실 손실이 없음을 확인했습니다. 차단으로 올리지 않았습니다 |

## 8. 분량

ko·en 각 1,456줄에서 1,433줄로 줄었습니다(builder 보고와 같음). 남은 권고는 citations 기록 한 줄이고 본문 분량에 영향이 없습니다.
