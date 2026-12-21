# M02 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M02 AWS에 웹 애플리케이션 구축. `webapp/public/content/M02-WebApp_Summary.md`, `webapp/public/content/en/M02-WebApp_Summary.md` (ko·en 각 515줄) |
| 대장 | `pipeline/facts/citations/M02.json`(26건), `pipeline/facts/deprecations/M02.yaml`(15건, 교재 내부 5건 포함) |
| 범위 | `바뀐 절만`. `git diff 3cb6692..3c80ea2`에 나온 3.3, 5.3(헤딩), 6.2, 6.3(헤딩), 7.2, 7.5, 8.1, 8.2, 9장 전체(9.1~9.5)와 대장 변경분. 절차 5(문체)는 윤문 전이라 건너뜀 |
| 기준 커밋 | `git log -1 --format=%h` = `339d765`(M04 수정 커밋). M02 파일 4개는 `3c80ea2` 이후 바뀌지 않음(`git diff 3c80ea2..HEAD -- <M02 파일>` 출력 없음) |
| 이전 보고서 | `.agents/reviews/verify/20261222-0409-M02/report.md`(FAIL: 차단 1, 권고 13) |
| builder 보고서 | `.agents/tasks/builder/20261222-0419-M02-fix-round1.md` (처리표는 참고만 하고 아래에서 직접 확인) |
| 다시 읽은 출처 | 21개, 모두 tier1(AWS Documentation MCP `read_documentation`·`search_table`). 바뀐 절과 9장이 인용한 URL 전부: Cognito feature plans, Cognito managed login, X-Ray console, 서버리스 선택 안내서, Lambda 할당량, REST vs HTTP 비교, API Gateway 문서 이력, API Gateway welcome, CloudWatch What is, CLI welcome, IAM introduction, DynamoDB on-demand, Lambda welcome, Lambda timeout, S3 WebsiteHosting, 컴퓨팅 결정 안내서, SAM what-is, sdkref overview, Polly doc-history·voice-engines·what-is. 추가로 DynamoDB 문서 이력(`DocumentHistory.html`, `search_table` "on-demand") 1건 |
| 검증일 | 2026-12-22 |

## 2. 판정

**PASS (차단 0)**. 권고 4, 참고 9, 판단 보류 3.

이전 차단(C3 9장 절 구성)과 권고 13건은 모두 해소되었습니다. 새 권고 4건은 수정 과정에서 남거나 생긴 범위 표현·상호 참조 문제와, 이전 판단 보류 H2 가운데 이번 결정 기준으로 판단이 가능해진 1건입니다.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M02-WebApp_Summary` | `M02-WebApp_Summary.md` 통과, `en/M02-WebApp_Summary.md` 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M02-WebApp_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 10건. M02 해당분은 M16 2.1 표 한 행(ko·en)뿐. 지시에 따라 `참고`로만 적음 |

```text
M16(ko) 2.1 표 M02: 문서 (18, 9, 8, 1, 0) / deprecations (15, 9, 5, 1, 0)
M16(ko) 2.1 표 M03: 문서 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5)
M16(ko) 2.1 표 M04: 문서 (23, 7, 10, 3, 3) / deprecations (19, 7, 7, 4, 1)
M16(en) 2.1 표 M02·M03·M04: ko와 같음
README 근거 기록: 문서 742건 / citations 769건
README 교재 대비 변경 사항: 문서 (344, 154, 125, 39, 26) / deprecations (339, 155, 120, 40, 24)
README 출처 인용 합계: 문서 1,414건 / 본문 1432건
README 로케일별 출처: 문서 707건 / ko 716건, en 716건
집계 검사: 불일치 10건
```

## 4. 이전 지적 해소 확인

| 이전 등급 | 지적 | 확인 결과 | 근거 |
|---|---|---|---|
| 차단 C3 | 9장이 세 절, 상태와 절 불일치 | **해소.** 9.1 교재와 다른 점 / 9.2 동작·기본값이 변경된 항목 / 9.3 비권장·지원 종료된 항목 / 9.4 이 자료에서 더한 점 / 9.5 검증하지 못한 항목. M03·M05와 같은 절 이름. 9.1 4행 ↔ `incorrect` 비내부 4건(`apigateway-rest-api-only`, `console-supports-all-functions`, `api-gateway-name-spacing`, `iam-abbreviation-aws-iam`), 9.2 5행 ↔ `changed` 5건(`dynamodb-capacity-sizing-default-mode`, `lambda-two-compute-primitives`, `ec2-vs-lambda-cost-framing`, `s3-frontend-hosting-recommendation`, `cloudwatch-xray-separate-services`), 9.3 1행 ↔ `discouraged` 1건(`xray-console-no-longer-developed`). 양방향 1:1. `ended` 0건이고 9.3에 "지원이 종료된 항목은 이 모듈에 없습니다" 한 줄. 총 15건 = 비내부 10 + 교재 내부 5 | ko·en 456–481행, `deprecations/M02.yaml` |
| 권고 (a) | DynamoDB 정의 `changed` | **해소.** deprecations·9장 행 삭제. 6.1 정의 문장 그대로 | diff |
| 권고 (b) | Cognito 로그인 화면 `changed` | **해소.** 삭제. 9.4 행 "브랜딩 버전이 두 가지 … 달라 보일 수 있으므로" | ko·en 493 |
| 권고 (c) | Cognito 요금제 `changed` | **해소.** 삭제. 9.4 행만 남음 | ko·en 492 |
| 권고 L3 | "반드시 만나는 선택" | **해소.** 9.4·7.5가 "Settings 메뉴 → Feature plans 탭에서 확인하고 바꿉니다"로 씀. 문서 절차 3~6단계("Choose an existing user pool from the list, or create a user pool. Select the Settings menu and review the Feature plans tab … To change your plan, select Switch to Essentials, or Switch to Plus")와 일치. citations `cognito-feature-plans` corrects_courseware도 같은 틀 | https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html |
| 권고 L3 | 3.3 "Pollynotes의 경로와 같습니다" | **해소.** "Pollynotes의 API 경로(API Gateway → Lambda → DynamoDB)가 이 구성에 해당합니다" | 서버리스 선택 안내서 |
| 권고 C3 표기 | 5.3 🔄, 6.3 표기 없음 | **해소.** 5.3 🆕, 6.3 🔄. 7.5도 🆕로 바뀌었고 9.4 두 행이 대응함(아래 6장) | ko·en 220, 274, 376 |
| 권고 L5 | "추가된 기능" | **해소.** "관측 영역에는 다음 기능도 있습니다" | ko·en 419 |
| 권고 L3 | X-Ray 457·482 "옮겨졌다", "화면 경로가 달라지는" | **해소.** 8.2 끝 "…`Trace Map`에서도 볼 수 있습니다", 9.3 대체 칸 "에서도 볼 수 있습니다". 다만 같은 절 첫 문단(433)에 같은 유형의 문장이 남음(새 권고 A1) | X-Ray console 문서 |
| 권고 R2·R8 | 7.5 두 표 | **해소.** 문장으로 줄이고 모듈 12 참조. 줄인 문장의 쿠키 1시간, 프로필 관리 미지원은 문서("users can sign in again with the same authentication method for one hour", "Managed login doesn't support user self-service profile management")와 일치. 다만 참조 하나가 M12에 없는 내용을 가리킴(새 권고 A2) | managed login 문서, M12 3.4·3.5 |
| 권고 R2 | 7.2 비교 문장 | **해소.** 권한 부여 문장만 남음. IAM·Lambda·JWT 두 유형 Yes, Cognito "Yes¹ … with a JWT authorizer" 일치. M10 115–125행에 엔드포인트 유형·캐싱·카나리가 있어 참조도 맞음 | http-api-vs-rest 문서 |
| 권고 R2 | 6.2 `모드 전환` 행 | **해소.** 행 삭제. 남은 4행 표는 말이 됨 | — |
| 권고 L7 | `ec2-vs-lambda-cost-framing` replacement | **해소.** "Lambda Event Functions" | yaml |
| 권고 L7 | `cognito-managed-login` corrects_courseware "교재 이후 달라졌다" | **해소.** "도입 날짜를 적지 않으므로 교재 이후의 변화라고 단정하지 않고" | citations |

이전 참고 중 builder가 고친 것(405 따옴표, en "branding editor", `lambda-two-primitives` recheck_note, 9.5 할당량 문서 추가, 3.3 "일곱 범주", 8.1 헤딩)도 확인했습니다. 새 8.1 헤딩 "CloudWatch는 추적을 관찰 가능성의 일부로 다룹니다"는 CloudWatch 문서(교차 계정 관찰 "view metrics, logs, and traces", OTLP "ingesting metrics, logs, and traces")보다 넓지 않습니다. 서버리스 안내서 Understand 탭은 Serverless compute, API layer, Application integration, Orchestration, Data storage, Deployment and IaC, Observability 일곱 개로 "일곱 범주"와 맞습니다. Lambda 할당량 문서는 "Function timeout 1,800 seconds (30 minutes)", 개요 문단 "Code can run for up to 30 minutes in a single invocation"으로 새 citation `lambda-quotas-function-timeout`과 맞습니다.

## 5. 발견

### 차단

없음.

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 (A1) | ko:433 / en:433 | "X-Ray 서비스는 종료되지 않았습니다. 달라진 것은 **화면 경로**입니다." / "What changed is the **screen path**." | 문서는 "You can use either the Amazon CloudWatch console … or the X-Ray console to interact with X-Ray"이고, 바뀐 것은 "AWS is no longer developing the X-Ray console"과 Service map이 CloudWatch 콘솔의 trace map으로 합쳐진 것입니다. 같은 절 표(사용 가능한 콘솔: CloudWatch 또는 X-Ray)와 builder가 이번에 고친 deprecations detail("본문은 CloudWatch 콘솔에서도 볼 수 있다고 씁니다")과도 어긋납니다. 이전 권고 #8과 같은 유형이 같은 절 첫 문단에 남은 것입니다 (https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html) | "X-Ray 서비스는 종료되지 않았습니다. 달라진 것은 X-Ray 콘솔의 개발 상태입니다. 문서는 …" / en "What changed is the development status of the X-Ray console." 처럼 문서 범위로 좁힙니다 |
| 권고 | C7 (A2) | ko:399 / en:399 | "`UserPoolTier` 같은 API 설정과 **요금제 전환 규칙**은 모듈 12가 자세히 다룹니다" / "and the rules for switching plans" | M12 3.5(ko 295–312)는 `UserPoolTier`·`--user-pool-tier`·CLI 예제를 다루지만 요금제 전환 규칙("You can switch between feature plans at any time … Some changes between plans require that you turn off active features")은 M12에 없습니다(`grep` 0건). 이번 수정에서 M02 표의 `전환` 행을 지우면서 이 사실이 두 모듈 어디에도 남지 않게 되었습니다 | (1) "요금제는 언제든 바꿀 수 있지만 일부 전환은 활성 기능을 먼저 꺼야 합니다." 한 문장을 M02에 두고 참조는 "`UserPoolTier` 같은 API 설정은 모듈 12"로 줄이거나, (2) "요금제 전환 규칙" 부분을 참조에서 뺍니다. M12 쪽 보강이 필요하면 cross-module-notes에 행을 추가합니다 |
| 권고 | R3 (A3) | ko:399 / en:399 | "신규 사용자 풀의 기본값은 Essentials이고, 콘솔에서는 …" | 바로 위 표 Essentials 행(ko·en 395)이 이미 "**신규 사용자 풀의 기본값.**"이라고 굵게 적습니다. 수정으로 생긴 같은 절 안의 반복입니다 | "신규 사용자 풀의 기본값은 Essentials이고," 를 지우고 "콘솔에서는 사용자 풀의 `Settings` 메뉴 → `Feature plans` 탭에서 …"로 시작합니다 |
| 권고 | C3·L7 (A4, 이전 판단 보류 H2 일부) | ko:460 / en:460, `deprecations/M02.yaml` `apigateway-rest-api-only` (`incorrect`) | 9.1 `API 유형` 행 "`REST API` 하나만 제시" | 교재 위치는 Pollynotes 다이어그램의 "REST API / API Gateway가 요청을 AWS 리소스로 라우팅"(슬라이드 10)이고, 이 과정의 API는 실제로 REST API입니다. 항목 detail도 "이 과정이 REST API 를 쓰는 것은 잘못된 선택이 아니지만, 교재는 선택 자체가 존재한다는 사실을 다루지 않습니다"라고 적어 오류가 아니라 생략임을 인정합니다. 이번에 (b)·(c)를 뺀 기준, steering "교재가 틀렸다는 근거 없이 등재하지 않습니다"와 자율 진행 방침 "지금도 참인 교재 서술을 등재한 항목은 등재하지 않고 N.4로 옮긴다"에 해당합니다. 같은 내용은 9.4 `API Gateway HTTP·WebSocket API` 행(ko·en 490)에 이미 있습니다 | deprecations에서 빼고 9.1 행을 지웁니다. 9.4 490행은 그대로 둡니다. 그러면 7.2 🔄의 대응 행이 없어지므로 7.2를 🆕로 바꿉니다(끝 이모지라 앵커 `#72-…` 불변). 집계는 M02 총 15→14, `incorrect` 9→8이 되고 M16 재집계 때 맞춥니다. 9장 머리말 "프레이밍 교정" 문장은 그대로 둬도 됩니다 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | M16 2.1 표 M02 행(ko·en) | 문서 (18, 9, 8, 1, 0) / deprecations (15, 9, 5, 1, 0) | `check_consistency.py`. 사용자 결정대로 M16 재집계 때 맞춤. cross-module-notes 행 11에 있음 | 위 권고 A4를 반영하면 (14, 8, 5, 1, 0)이 됩니다 |
| 참고 | L7 (보강) | `deprecations/M02.yaml` `dynamodb-capacity-sizing-default-mode` (이전 판단 보류 H2 일부) | detail "기본 설정으로 테이블을 만들면 온디맨드 모드가 되므로 예전 화면 캡처와 실습 화면이 다를 수 있습니다" | DynamoDB 문서 이력에 2025-02-24 항목 "When you create a table with default settings, DynamoDB creates a table that uses on-demand capacity mode instead of provisioned capacity mode."가 있습니다(https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DocumentHistory.html). 기본값이 실제로 바뀐 근거가 있으므로 `changed`(N.2) 유지가 타당합니다 | 원하면 detail·citations에 이 문서 이력 항목을 기본값 변경의 근거로 더합니다(새 citation, `fetched_with: mcp`). 필수 아님 |
| 참고 | L7 | `deprecations/M02.yaml` 머리 주석 8–16행 | "(2) … 항목 / 교재 서술이 지금도 맞거나 … 등재하지 않고 … / (3) 교재 내부 … / 세 종류입니다." | 새 주석이 (2)와 (3) 사이에 들어가 "세 종류" 열거가 끊겨 읽힙니다 | 새 주석을 "세 종류입니다." 뒤로 옮깁니다 |
| 참고 | L7 | `citations/M02.json` `lambda-quotas-function-timeout` corrects_courseware | "교재 M02 는 시간 제한을 서술하지 않는다. …" | 교재와 다른 점이 없으므로 이 필드의 용도(교재와 다른 점, 해당하는 경우)에 맞지 않습니다. 내용 자체는 맞습니다 | 필드를 빼거나 `claim` 끝으로 옮깁니다 |
| 참고 | L7 | `citations/M02.json` `compute-decision-guide-management-and-cost` recheck_note, `serverless-devguide-core-services` recheck_note | "본문 6.4·9.1 의 '열 가지'를…", "…9.3 에 남겼다" | 9장 번호가 바뀌어 지금은 9.2(EC2와 Lambda 대비), 9.5(검증하지 못한 항목)입니다. `lambda-two-primitives`는 새 번호로 고쳤으므로 대장 안에서 기준이 엇갈립니다. 재검증 당시 기록으로 읽을 수도 있어 참고로 둡니다 | 두 recheck_note의 절 번호를 새 번호로 고치거나 "(당시 9.1, 현재 9.2)"처럼 적습니다 |
| 참고 | L6 (표현) | ko:511 / en:511 | ko "두 문서 사이의 차이가 어느 쪽 갱신 때문인지" / en "which page's update accounts for the difference" | 할당량 문서를 더해 Lambda 쪽 문서가 셋이 되었는데 ko만 "두 문서"로 남았습니다. 사실 차이는 없습니다 | ko를 "Lambda 문서들과 안내서 사이의 차이가"로 바꿉니다 |
| 참고 | L1 (정밀도) | ko:489 / en:489 | 9.4 "서버리스 선택 안내서의 범주(컴퓨팅·API 계층·데이터 스토리지·배포와 IaC·관측)" | 3.3은 "일곱 범주 가운데 다섯"으로 고쳤는데 9.4 행은 다섯을 안내서의 범주 전체처럼 적습니다 | "안내서의 일곱 범주 가운데 Pollynotes가 쓰는 다섯(…)"으로 맞춥니다 |
| 참고 | L6 (표현, 이번 diff 밖) | en:378 | "there are two places where the console screen looks different in the labs" | ko "달라 보일 지점이 두 곳"은 가능성 표현이고 en은 단정입니다. 9.4 en 493행은 "can make the lab console look different"로 가능성 표현입니다 | en을 "two places where the console screen may look different in the labs"로 맞춥니다 |
| 참고 | C4 | M16 ko:505·531, M10 ko:121–122, M12 ko:80·278 | — | cross-module-notes 행 9·10·11에 있음. 확인만 함 | 없음 |

## 6. 바뀐 절 세부 확인

| 절 | 확인 | 결과 |
|---|---|---|
| 3.3 | "일곱 범주", 다섯 범주 표, Introduction 문장, `Synchronous request/response` 시나리오, API 경로 문장 | 안내서(Last updated September 4, 2026)와 일치 |
| 5.3 (헤딩만) | 🆕. 9.4 마지막 행이 Polly 엔진 날짜를 더한 점으로 둠. 9.1~9.3에 Polly 행 없음 | 맞음. 엔진 네 가지, "you only pay for the text you synthesize … cache and replay … at no additional cost", Newscaster, 2023-11-16 long-form·2024-03-28 generative 다시 확인 |
| 6.2 | 행 삭제 뒤 표 4행 | 문서("default and recommended throughput option", 요청당 과금, 0 트래픽 무과금, 같은 지연 시간·SLA·보안)와 일치 |
| 6.3 (헤딩만) | 🔄 ↔ 9.2 `AWS Lambda의 범위` | 맞음. Lambda 개요 Note·비교 표 다시 확인 |
| 7.2 | 권한 부여 문장, 모듈 10 참조 | 문서·M10과 일치 |
| 7.5 | 🆕 ↔ 9.4 두 행. managed login 1세대·나중 도입("Later, Amazon Cognito introduced managed login"), 쿠키 1시간, 프로필 관리 미지원, 기능 요금제 적용 단위·기본값·콘솔 절차 | 문서와 일치. 권고 A2·A3 |
| 8.1 | 새 헤딩과 첫 문장 | 문서보다 넓지 않음 |
| 8.2 | 끝 문장 "에서도 볼 수 있습니다" | 일치. 첫 문단은 권고 A1 |
| 9장 | 절 구성, 상태 ↔ 절 1:1, 🔄 헤딩 ↔ 9.1~9.3 행(4.2·7.2 ↔ 9.1, 5.2·6.2·6.3·6.4·8.1 ↔ 9.2, 8.2 ↔ 9.3), 🆕 헤딩 ↔ 9.4 행(3.3, 4.3, 4.4, 5.3, 7.3, 7.5) | 모두 대응. 9장 표의 근거 URL 13개를 다시 읽었고 서술과 일치 |
| 앵커 | 9장 h3 번호 변경, 8.1 제목 변경 | M02 목차는 h2만 담고 `#81-`·`#9x-` 참조가 콘텐츠·`webapp/src`·대장에 없음. `validate.py` 2번 검사 통과, `check_parity.py` 일치 |
| R6 | 1~449행 본문에 `교재`·`슬라이드`·`강사`·`책에` | 없음(목차 9장 링크 제목, 표기 설명 제외). 7.5 첫 문장 "그대로이고"는 대조 문구가 아니라 판단해 올리지 않음 |
| L4·L5 | `ended` 0건, 9.3에 종료 없음 명시. 날짜 없는 시점어 | 새로 생긴 곳 없음. 405행 "최신"은 따옴표 인용으로 바뀜 |
| ko·en | 바뀐 문장 단위 대조 | 수치·부정·서비스 이름 일치. 차이는 참고 두 건(511, en 378) |

## 7. 검증 불가 목록

없음. 바뀐 절과 9장이 인용한 출처 21개를 모두 읽었습니다.

## 8. 판단 보류 목록

| # | 항목 | 이유 |
|---|---|---|
| H1 | 교재 내부 5건(`module4-title-permissions-vs-authorization`, `module2-title-build-vs-construct`, `slide2-no-title`, `slide2-connection-three-options`, `diagram-label-language-mix`)이 9장에 없음 | 이전과 같음. M01은 N장에 넣고 M03·M05 이후 모듈은 대부분 넣지 않아 프로젝트 기준이 정해지지 않았습니다 |
| H2' | `cloudwatch-xray-separate-services` (`changed`) | 교재 "관찰 기능 CloudWatch, 추적 X-Ray"는 지금도 각 서비스의 역할로는 맞고, 문서는 CloudWatch가 추적도 다룬다고 적습니다. 서비스 단위 배정이라는 교재의 틀이 바뀐 것으로 볼 수도, 추가 정보로 볼 수도 있어 등급을 올리지 않았습니다. 권고 A4와 같은 기준을 적용할지는 메인 에이전트가 정합니다 |
| H3 | 8.1 표 `CloudWatch 에이전트 … 지표·로그·추적을 함께 수집` | 이전과 같음. 문서 절 제목은 "gather metrics, logs, and traces"이고 그 아래 문단은 지표·로그만 적습니다 |

이전 H2의 `dynamodb-capacity-sizing-default-mode`는 DynamoDB 문서 이력(2025-02-24)으로 기본값 변경 근거를 찾아 판단 보류에서 뺐습니다(참고 L7 보강). `apigateway-rest-api-only`는 권고 A4로 올렸습니다.
