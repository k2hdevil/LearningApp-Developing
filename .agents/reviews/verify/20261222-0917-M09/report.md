# M09 검증 보고서 (전체)

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | M09 `M09-Compute_Summary.md` (ko `webapp/public/content/`, en `webapp/public/content/en/`), `pipeline/facts/citations/M09.json`(71건), `pipeline/facts/deprecations/M09.yaml`(22건) |
| 범위 | `전체` (윤문 전이라 절차 5 문체 잔존은 생략) |
| 기준 커밋 | `a7f3f39` (`git log -1 --format=%h`). 비교 기준 `8e98db6` |
| builder 보고서 | `.agents/tasks/builder/20261222-0900-M09-revalidation.md` (읽었으나 "처리함"은 직접 다시 확인) |
| 다시 읽은 출처 | 문서 61건 전부(표본 없음). citations URL 58건 + 본문에만 있는 URL 2건(`with-eventbridge-scheduler.html`, `csharp-handler.html`) + 6.2 문장 대조용 `configuration-function-zip.html` 1건. tier1 60건은 AWS Documentation MCP, tier2 1건(`aws.amazon.com/lambda/pricing/`)은 `web_fetch`. 리디렉션 주장 11건은 `curl -sI`로 확인 |
| 중간 산출물 | `_workspace/m09-verify/` (`fetch_notes.md` 출처별 대조 메모, `ko_en_numdiff.txt` 줄 단위 숫자 대조, `curl.txt`, `validate.txt`, `parity.txt`, `consistency.txt`, `old_deprecations.yaml`) |
| 오늘 | 2026-12-22 |

## 2. 판정

**PASS (차단 0)** — 권고 18, 참고 7

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M09-Compute_Summary` | 통과. ko·en 각각 "통과", citations 게이트는 "통과 (경고만)" (경고는 M08 `dotnet-v4-async-createtable` 1건으로 M09와 무관) |
| `python3 pipeline/check_parity.py M09-Compute_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 22건(종료 코드 1). M09 몫은 M16 2.1 표 M09 행 문서 (27, 4, 15, 3, 5) / deprecations (22, 6, 10, 3, 3)(ko·en)과 README 합계. 작업 지시에 따라 README·M16 집계는 `참고`로만 둡니다(모듈 간 메모 M09-1에 이미 있음) |

## 4. 발견

### 4.1 차단

없음.

### 4.2 권고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| 1 | 권고 | L1(부분) | ko·en:750 (5.3) | "S3에서 알림을 구성하는 경우에는 Lambda API로 정책을 업데이트합니다." | [with-s3.html](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html): "When you add a Lambda function destination to an event notification in the Amazon S3 console, the Amazon S3 console also sets up this permission for you." S3 API·CLI·IaC로 구성할 때만 "first add a statement to the function's resource-based policy". 이 문장은 1단계 초안(원문)에도 없음 | "S3 콘솔에서 Lambda 대상을 추가하면 S3 콘솔도 권한을 설정합니다. S3 API·CLI·IaC로 알림을 구성할 때는 먼저 함수의 리소스 기반 정책에 S3 호출 허용 문장을 추가합니다"로 바꿉니다(ko·en). API·CLI 경로에서는 맞는 서술이라 차단으로 올리지 않았습니다 |
| 2 | 권고 | L1(부분) | ko·en:951 (6.4 표 `하위 세그먼트` 행) | "함수 세그먼트 하위에 `Initialization`, `Invocation`, `Overhead`(+ SnapStart는 `Restore`)" | [services-xray.html](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html): 구형(Old-style) 구조가 이것이고, 신형(New-style)은 `Init` 하위 세그먼트만 있고 "There is no invocation segment in the new format", 모든 리전(중국·GovCloud 제외) 함수가 신형으로 전환된다고 안내 | 행을 "구형 구조는 `Initialization`·`Invocation`·`Overhead`, 신형 구조는 `Init` 하위 세그먼트와 `AWS::Lambda::Function` 세그먼트에 직접 붙는 하위 세그먼트(Invocation 세그먼트 없음). 문서가 신형으로 전환 중이라고 안내합니다"로 바꾸고 citations `xray-integration` claim에도 반영합니다 |
| 3 | 권고 | L4(위치) | ko·en:1354–1360 (6.17) | 코드 앞 문장 "흔히 걸리는 두 가지 함정이 있습니다. 아래는 그 함정을 담은 형태입니다." 다음 코드가 `--runtime python3.8` | `content-rules` 3-1 "지원 종료 SDK·런타임을 쓰는 예제 코드는 그 앞에 같은 표시를 두고". 지원 종료 사실은 코드 뒤 표(1366)에 있음. 첫 등장(3.4, 297·307)은 표시됨 | 코드 앞 문장에 "`python3.8`은 2024년 10월 14일 지원이 종료된 런타임입니다"를 한 문장 더합니다(ko·en). 코드가 "그대로 쓰면 실패" 예시로 명시되어 있고 바로 뒤 표가 종료 사실·대체를 밝히므로 현재 기능처럼 쓴 것은 아니어서 차단으로 올리지 않았습니다 |
| 4 | 권고 | L3 | ko·en:297, 321 (3.4·3.5) | "폐기 이후에도 함수는 호출할 수 있지만 보안 패치와 기술 지원이 중단됩니다" | [runtime-support-policy.html](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html): "we may no longer apply security patches or updates to that runtime, and functions using that runtime are no longer eligible for technical support" | "보안 패치가 더 이상 적용되지 않을 수 있고 기술 지원 대상에서 빠집니다"로 문서 범위에 맞춥니다(3.5 표 `폐기` 행 "보안 업데이트 중단"도 같은 방식) |
| 5 | 권고 | L3 | ko·en:811 (5.5) | "`SourceArn`·`SourceAccount`로 반드시 제한해야 합니다" | [API_AddPermission.html](https://docs.aws.amazon.com/lambda/latest/api/API_AddPermission.html): "If you specify a service, use `SourceArn` or `SourceAccount` to limit who can invoke…", "other accounts could potentially configure resources…" | "…로 범위를 제한합니다(문서는 소스를 지정하지 않으면 다른 계정이 자기 리소스로 이 함수를 호출하도록 구성할 수 있다고 경고합니다)"처럼 문서 표현 범위로 씁니다 |
| 6 | 권고 | L3 | ko·en:1031 (6.7) | "예약된 동시성을 0으로 설정하는 조치와 CloudWatch 경보·청구 경보·AWS Cost Anomaly Detection을 병행하는 것이 문서의 권장입니다" | [invocation-recursion.html](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html): 권장("we recommend")은 CloudWatch 경보이고 청구 경보·Cost Anomaly Detection은 "Or, you can". 동시성 0은 감지 알림을 받은 뒤의 대응 절차("Responding to recursive loop detection notifications")에 있음. 함수 동시성 0 즉시 설정은 [python-handler.html](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html) 모범 사례에도 있음 | "감지되지 않는 루프에 대비해 문서는 CloudWatch 경보를 권장하고 청구 경보나 Cost Anomaly Detection도 쓸 수 있다고 안내합니다. 의도치 않은 호출이 보이면 예약된 동시성을 0으로 설정하는 조치는 여전히 문서의 모범 사례입니다"로 두 근거를 나눕니다 |
| 7 | 권고 | L3 | ko·en:1886 (10.2 `함수 시간 제한 최댓값` 행), `deprecations/M09.yaml` `function-timeout-15min` detail | "서버리스 서비스 선택 안내서는 아직 15분이라고 적어" / en "still states 15 minutes" / YAML "아직 호출당 15분이라고 적어" | 같은 행과 2.4·10.5가 "차이의 원인은 확인하지 못했습니다"라고 적음. "아직"은 안내서가 갱신이 늦은 쪽이라고 판단한 표현이라 확인 범위보다 넓음 | "아직"/"still"을 빼고 "15분이라고 적어"로 둡니다(ko·en·YAML) |
| 8 | 권고 | L3 | ko·en:25 (표기 설명), ko·en:1868 (10장 도입) | "이 모듈은 이 과정에서 강의 당시와 현재의 차이가 가장 큰 모듈입니다" / "이 모듈은 이 과정에서 delta가 가장 큰 모듈입니다" | `check_consistency.py` 출력의 deprecations 건수: M06 24건, M09 22건, M04 19건, M03·M08·M10 18건. 재검증 뒤에는 M09가 가장 크지 않음. 문서 표 기준(이전 27건)으로 쓴 문장 | 두 문장에서 "가장 큰"을 빼고 "Lambda의 할당량, 런타임 목록, SnapStart 지원 범위, 비동기 페이로드 한도가 바뀌었습니다"처럼 사실만 남깁니다. 10장의 "delta"는 한국어 문장 안의 영어 단어라 함께 고칩니다. `표기 설명` 블록이지만 이 줄은 교재 대조 기록이 아니라 비교 주장이라 고칠 대상으로 봅니다 |
| 9 | 권고 | L7 | ko·en:647 (4.8 출처), ko·en:1167 (6.9 C# 출처) | `> — 출처: [Invoke a Lambda Event Function on a schedule](…/with-eventbridge-scheduler.html)`, `> — 출처: [Define Lambda function handler in C#](…/csharp-handler.html)` | 두 URL 모두 `citations/M09.json`에 항목이 없음. `csharp-handler.html`은 `courseware-url-redirects`(fetched_with `link_check`)에 "리디렉션 없이 200"으로만 있어 내용 근거가 될 수 없음(`content-rules` 2-2). 두 페이지를 다시 읽어 본문 주장(Scheduler 비동기 호출, C# 클래스 라이브러리 핸들러·`DefaultLambdaJsonSerializer` 예제)은 확인함 | 두 URL을 `fetched_with: mcp` 항목으로 citations에 더합니다 |
| 10 | 권고 | L7 | ko·en:449–452 (4.2), 465–480 (4.3 설정 표·CLI), 1035–1074 (6.8 .NET 열), 1165 (6.9 "현재 공식 컨텍스트 문서 예제"), 917 (6.2), 1678–1683 (7.6 오류 표), 1671–1674 (7.6 1,000 증액) | 4.2 보충 설명, 4.3 `MaximumEventAgeInSeconds`·`put-…`/`update-…` 서술, 6.8 `RemainingTime (TimeSpan)` 등, "콘솔은 단일 소스 파일로 함수를 만들고…", `Sandbox.Timedout` 행, "증액 요청으로 수만 단위까지" | 내용은 각각 [invocation-retries.html](https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html), [invocation-async-configuring.html](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html), [csharp-context.html](https://docs.aws.amazon.com/lambda/latest/dg/csharp-context.html), [configuration-function-zip.html](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html), [troubleshooting-invocation.html](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-invocation.html), [gettingstarted-limits.html](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)과 일치. 그러나 해당 절의 출처 줄은 다른 페이지(4.3은 `invocation-async-error-handling`, 6.8은 Python·Java 컨텍스트, 6.2는 `python-package`, 7.6은 `troubleshooting-execution`)만 가리킴. 앞의 세 URL은 citations에 있으나 본문 어디에도 출처 줄이 없고, `configuration-function-zip.html`은 citations에도 URL이 없음(`console-code-editor` section 메모에만 있음) | 각 절 끝에 해당 출처 줄을 더하고(ko·en 같은 URL), `configuration-function-zip.html`은 citations 항목으로 등록합니다 |
| 11 | 권고 | L7 | `citations/M09.json` `function-vs-invocation-errors` | claim 끝부분 "lambda:InvokeFunction 권한이 없으면 'is not authorized to perform…' 오류가 발생하며…" | 이 서술은 [troubleshooting-execution.html](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-execution.html)에 없고 [troubleshooting-invocation.html](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-invocation.html)(`invoke-permission-required`)에 있음 | claim에서 그 문장을 빼고 `invoke-permission-required`에만 둡니다 |
| 12 | 권고 | R6(간접) | ko·en:258 (3.4), 342 (3.6), 621 (4.7), 910 (6.2), 1019 (6.7), 1775–1784 (8.4 표 `이전 값(2021년 9월경)` 열), en:393만 | "…로 나열하기도 하지만 이 목록은 현재와 다릅니다", "…는 서술은 전제는 맞지만 결론이 현재 권장과 반대", "이 항목은 한때 '버스트 동시성'으로 불렸고", "'콘솔 인라인 편집은 3MB까지'라는 한도는 과거 이야기이며", "재귀 코드에 대한 전통적인 대응은 …이었습니다", 8.4 비교 열, en 393 "A common `invoke` example passes a JSON string directly to `--payload`." (ko 393에는 없음) | `pipeline/HANDOFF-tone-rewrite.md` 1장, `agent-delegation` "M01에서 나온 지적 패턴" 첫 행. "교재·슬라이드·강사 노트·책에는" 같은 명시어는 없어(목차·표기 설명 제외 `grep` 0건) M02~M07 보고서 선례대로 차단으로 올리지 않음. 같은 대조는 10.1~10.4에 이미 있음 | 본문은 현재 사실만 서술합니다. 예: 3.4 첫 문장은 "`.NET Core` 계열과 `go1.x`는 지원이 종료되었습니다…"로 시작, 8.4는 `이전 값`·`판정` 열을 빼고 현재 값만(대조는 10.2 표가 가짐), en 393은 ko와 같게 "When you pass a JSON string directly to `--payload`, AWS CLI version 2 requires…"로 맞춥니다. 8.4 열을 빼면 표 수가 줄지만 렌더 최소 기준(표 5개)에는 영향 없음 |
| 13 | 권고 | R3 | ko·en:578 (4.7), 1780 (8.4) / ko·en:1394 (6.17), 1733 (8.2) | 시간 제한 문서 간 차이가 2.4(140)·4.7·8.4 세 곳에 반복 / "…50MB 미만이면 로컬에서 업로드…같은 리전" 문단이 6.17·8.2에 거의 같게 반복 | 문서 안 반복 | 4.7·8.4는 "문서 간 차이는 [2.4절] 참조" 한 구절로 줄이고, 50MB 문단은 8.2에만 두고 6.17은 참조로 바꿉니다 |
| 14 | 권고 | R2 | ko·en:1489–1504 (6.20 롤링 배포 문단과 SAM YAML) | "AWS CodeDeploy와 AWS SAM으로 롤링 배포를 자동화할 수 있습니다…" | M13 `10.4 SAM 템플릿에서 배포 전략 선언하기`와 2245–2249행 배포 구성 표가 `AutoPublishAlias`·`DeploymentPreference`·`Linear10PercentEvery2Minutes`를 자세히 다룸 | 한두 문장과 "모듈 13의 10.4절 참조"로 줄이고 YAML은 M13에 맡깁니다(코드 블록 수가 줄어도 M09에 코드 블록이 많아 렌더 기준에는 영향 없음) |
| 15 | 권고 | R7·L3 | ko·en:319 (3.5), 557 (4.6), 795 (5.5), 943 (6.4), 1312 (6.15) | "런타임 폐기는 실무에서 가장 자주 부딪히는 주제이므로 정리합니다." / "두 용어의 정의만이 아니라 얼마나 자주, 얼마나 오래 걸리는지까지 함께 봅니다." / "…를 정리합니다", "…의 세부입니다" | 정보 없는 메타 도입문. 3.5 첫 문장의 "가장 자주"는 근거 없는 최상급 | 3.5·4.6 도입문은 삭제합니다. 나머지는 윤문 단계에서 처리해도 됩니다 |
| 16 | 권고 | 표기 | ko·en:640–647 (4.8) | "EventBridge 예약 규칙(scheduled rules)은 레거시 기능입니다. 문서는 … EventBridge Scheduler를 쓰기를 권장하며…" | 강의에 없던 내용을 이번 재검증에서 더했는데(10.4 `EventBridge Scheduler 권장` 행) 4.8 제목·문단에 🆕가 없음. 근거([eb-run-lambda-schedule.html](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-run-lambda-schedule.html) "We recommend that you use Scheduler")는 확인함 | 문단 앞에 🆕를 붙입니다(ko·en) |
| 17 | 권고 | C1(문장) | en:123 (2.4), en:150 (2.5) | en "Beyond comparing containers with serverless, it helps to compare the two serverless options directly. Here is the comparison from the current decision guide." / ko "두 서버리스 옵션 Fargate와 Lambda 사이의 선택은 다음 비교로 판단합니다." | `check_parity.py`가 잡지 못하는 문장 차이. 사실 차이는 없음(`_workspace/m09-verify/ko_en_numdiff.txt`: 숫자 차이 106줄은 모두 한국어 월·억 단위 표기 차이) | en을 ko 문장 구성에 맞춥니다(영어 윤문 단계에서 함께 해도 됩니다) |
| 18 | 권고 | R8 | ko·en:1347 (6.16 `그 밖의 파라미터` 행) | "`DurableConfig`, `CapacityProviderConfig`, `TenancyConfig` 등" | 설명 없이 파라미터 이름만 나열. 모듈 학습 목표(함수 개발·배포)에 쓰이지 않음 | 행을 빼거나 "그 밖의 선택 파라미터는 API 참조를 보세요" 한 줄로 줄입니다 |

### 4.3 참고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| 1 | 참고 | C2 | `check_consistency.py` | M16 2.1 표 M09 행 문서 (27, 4, 15, 3, 5) / deprecations (22, 6, 10, 3, 3), README 합계 | 작업 지시: README·M16은 참고로만. 모듈 간 메모 M09-1에 이미 있음 | M16 재집계 때 맞춤 |
| 2 | 참고 | 모듈 간 | M11 ko:503 | "\| 실행 시간 제한 \| **하드 제한이 없습니다** \| 호출당 **15분** \|" | 모듈 간 메모 M09-3은 M11 1447행만 적음. 503행도 같은 서술 | M11 재검증 때 1447행과 함께 처리(새 행은 추가하지 않음) |
| 3 | 참고 | L7 | ko·en:1963 (10.5 `Lambda 요금의 실제 단가` 행) | "구체적인 달러 단가는 페이지가 리전 선택기로 동적 렌더링해 원문 HTML에 값이 들어 있지 않아 조회하지 못했습니다" | `web_fetch` 결과 요금 예제 본문에 "$0.0000166667"(GB-초), "$0.20 per 1 million requests" 같은 미국 동부(버지니아 북부) 기준 값이 텍스트로 있음. 단가 표 자체는 여전히 동적 | "단가 표는 동적 렌더링이라 조회하지 못했습니다(예제 본문에는 미국 동부 기준 값이 있음)"로 바꾸면 정확합니다. 본문 사실 주장이 아니어서 참고 |
| 4 | 참고 | 보안 | `deprecations/M09.yaml` `en-dash-role-flag` courseware_location | "`-–role arn:aws:iam::563926481938:role/lambdaPollyRole`" | 본문은 `111122223333`으로 바꿨으나(커밋 `3957d69`) YAML에는 교재 계정 ID가 남음. 8e98db6에도 있던 값이고 webapp에 게시되지 않음 | 다음 수정 때 `111122223333`으로 바꾸거나 `-–role arn:...`으로 줄입니다 |
| 5 | 참고 | 판단 보류 | ko·en:399 (4.1 ESM) | "일반적으로 Lambda 함수를 직접 호출하지 않는 서비스를 위해 설계되었습니다" | 현재 [invocation-eventsourcemapping.html](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html)은 "designed for processing high-volume streaming data or messages from queues"라고 적고 이 문장은 없음. 1단계 초안 228행(교재 원문)에 있는 문장이고 문서와 모순되지도 않음 | 그대로 두어도 됩니다 |
| 6 | 참고 | 범위 | 2.5·8.4 (선택) | — | [요금 페이지](https://aws.amazon.com/lambda/pricing/): 비동기 이벤트는 첫 256KB까지 요청 1건, 초과분은 64KB마다 요청 1건 추가(최대 1MB) | 비동기 페이로드 1MB 변경과 함께 알아 둘 과금 사실이지만 넣을지는 범위 판단입니다 |
| 7 | 참고 | 확인 | 모듈 간 메모 1·2, M02 9.5, M03 | — | 1번: [configuration-timeout.html](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html)·[gettingstarted-limits.html](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)·[welcome.html](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)·[API_Invoke.html](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html)("Synchronous invocations can run for up to 30 minutes")·[invocation-async.html](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html)·[lambda-services.html](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html)·[lambda-runtime-environment.html](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) 모두 30분, [fargate-or-lambda.html](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/fargate-or-lambda.html)(2026-08-21 갱신)만 15분. M09는 2.4·4.7·8.4·10.2·10.5에서 30분을 주 수치로 쓰고 차이를 밝혀 M02 9.5와 같은 틀. 2번: 세 프리미티브 표, Event Functions 이름, `CreateFunction`·`Invoke`·`AWS::Lambda::Function`·ARN이 계속 function, MicroVMs 실행·일시 중지 합산 8시간이 3.1에 있고 welcome.html과 일치. M02 9.5 "M09도 같은 항목을 같은 이유로 남겼습니다"는 M09 10.5 마지막에서 둘째 행으로 사실. M03 Node.js 일자(nodejs22.x 2027-05-30, nodejs26.x 2029-04-30)와 M09 3.4 표 충돌 없음 | 조치 없음 |

## 5. 확인 결과 요약

### 5.1 거짓 탐지 (L1~L7)

| 항목 | 결과 |
|---|---|
| 출처 61건 재조회 | 상세는 `_workspace/m09-verify/fetch_notes.md`. 수치·날짜·조건이 틀린 문장은 찾지 못함. 부분 불일치 2건(권고 1·2) |
| `partial` 12건 전·후 | 12건 모두 현재 문서와 일치. `lambda-runtimes-table` 21행(search_table로 전 행 대조), `python38-deprecated` 2027-07-29·2027-08-31, `runtime-deprecation-policy` 늦춘 차단일·customer-managed runtime, `quota-compute-storage` ENI 3,000, `quota-function-config` 1,800초·5,400초, `snapstart-current` ZIP·컨테이너 이미지, `arm64-graviton` 세대 미보장, `recursive-loop-detection` EventBridge 사용자 지정 이벤트 버스, `lambda-event-sources-table` 28행(Secrets Manager 포함, search_table로 전 행 대조), `lambda-pricing-structure` 60억 GB-초(오하이오)만 확인, `fargate-vs-lambda` 15분, `compute-service-choice` 2026-11-13 갱신·Graviton5·4·Trn3·Trn2·P6-B200·G6f·ECS Express Mode 등 |
| 신규 9건 | `lambda-three-primitives`, `function-timeout-1800`, `runtimes-recent-deprecated`(폐기 표 33행 대조), `async-event-invoke-config-api`, `s3-key-url-encoded`, `eventbridge-scheduler-recommended`, `lambda-sync-caller-timeouts`(29초·30초·5초), `microvm-session-limit`(28,800초), `latest-uppercase-qualifier`(패턴) 모두 확인 |
| 🆕 항목 | 3.1 세 프리미티브, 3.4 폐기 표·예정 런타임(Ruby 4.1 2027-03 등), 3.5 늦춘 차단일·customer-managed, 4.7 호출자 대기 시간, 4.8 Scheduler(🆕 누락, 권고 16), 6.6 출처, 8.4 별도 할당량 안내 모두 근거 확인 |
| Lambda 런타임 종료일 | M03과 충돌 없음 |
| L4 지원 종료 표시(ended 3건) | `python3.8`: 3.4(297·307)·6.17 표(1366)·9.3(1851)·10.3(1900)에 종료일·차단일·대체 표시. 6.17 코드(1359)는 앞 문장에 표시 없음(권고 3). `.NET Core`: 3.4(258·309·311)·8.2 표 머리글(1715) 바로 뒤 🔄 주석(1721)·10.3(1901). `go1.x`: 3.4(258·308)·10.3(1902), OS 전용 런타임 대체 명시. 현재 기능처럼 쓴 곳 없음 |
| L5 시점 | 지난 날짜를 미래형으로 쓴 곳 없음(AL2 EOL 과거형, 2026년 폐기 런타임 과거형). 날짜 없는 "최신·최근·새로운"은 문서 인용(659 "최신 런타임·보안 업데이트", 1201 boto3 인용)과 일반 명사(184·575·1604 `$LATEST`의 "최신 버전")뿐 |
| L6 ko·en 사실 | `ko_en_numdiff.txt`로 1,964줄 숫자 대조. 차이는 모두 한국어 월(12월↔December)·억/만 단위(60억↔6 billion) 표기. 서비스 이름·부정·긍정 차이 없음 |
| 301·200 표현 | 10.2·deprecations가 "301 뒤 200", "302 뒤 200"으로 씀. curl 11건으로 모두 확인(`AWSToolkitEclipse` 교재 URL은 http→https 301 뒤 404) |
| 액세스 키 마스킹 | M09 본문에 액세스 키 예시 없음. 6.6 S3 이벤트의 `principalId`는 `AWS:AIDA_EXAMPLE_PRINCIPAL_ID` 자리표시자(문서 원문 `AWS:AIDA####NIXQXHT3IKHL2`), 이유를 본문에 밝힘 |

### 5.2 불필요한 내용 (R1~R8)

모듈 범위(1장 목표): Lambda 작동 방식, SDK로 함수 개발, 트리거·권한 구성, 테스트·배포·모니터링. 2장의 컴퓨팅 서비스 비교는 교재 범위.

- R1·R4: 범위 밖 확장이나 근거 없는 확장은 찾지 못했습니다. Web Functions·MicroVMs·durable functions는 존재와 상위 특성만 두고 N.5에 범위 밖이라고 밝혔습니다.
- R6 명시형: 목차·표기 설명·10장 밖에서 "교재", "슬라이드", "강사", "책에는"(en "courseware", "slide", "instructor", "the class") 0건. 간접 대조는 권고 12.
- 발견: 권고 12~16, 18. 제안을 모두 받아들이면 ko·en 각각 약 35~45줄 줄어듭니다(8.4 비교 열 정리, 6.20 YAML, 반복 문단, 메타 도입문). 현재 1,964줄.

### 5.3 일관성 (C1~C8)

| 코드 | 결과 |
|---|---|
| C1 | `check_parity.py` 일치. 문장 차이 권고 17, en 393(권고 12) |
| C2 | 참고 1 |
| C3 | deprecations 22건 ↔ 10장 22행 양방향 1:1. `incorrect` 6 ↔ 10.1 6행, `changed` 10 ↔ 10.2 10행, `discouraged` 3 + `ended` 3 ↔ 10.3 6행. 상태와 절이 모두 맞음 |
| C3 (27→22 정리) | 뺀 8건을 1단계 초안·현재 문서와 대조: `quota-tmp-10gb-fixed`(10GB는 지금도 최댓값), `snapstart-no-additional-cost`(교재는 "Java용"이라 지금도 참), `snapstart-java-only`(교재 "Java 11·17 관리형 런타임 지원"은 지금도 참), `concurrency-limit-1000-fixed`(기본 할당량 1,000 유효), `recursive-code-manual-only`(python-handler.html 모범 사례에 동시성 0 즉시 설정이 남아 있음), `event-source-list-alexa-cloudtrail`(교재가 "국한되지 않는" 예시라고 단서) → 지금도 참이라 N.4로 옮긴 것이 규칙에 맞음. 사실은 10.4 `/tmp 스토리지 구성`·`SnapStart 지원 범위·요금`·`동시 실행 한도 1,000의 의미`·`재귀 루프 감지`·`이벤트 소스 표의 현재 구성` 행에 남아 있음. `snapstart-10x`는 10.5에, `csharp-package-toolkit-page`는 `outdated-doc-urls`(302 뒤 개발자 안내서 루트 도착)에 합쳐짐. 새 `incorrect` 2건은 교재가 틀렸다는 근거(Qualifier 패턴에서 `$Latest`는 별칭 이름으로만 해석됨, `PutFunctionEventInvokeConfig`에 간격 파라미터 없음)가 있음. 새 `changed` 1건(`function-timeout-15min`)은 교재 당시 참이던 값이 바뀐 것 |
| C4 | M16은 범위 밖(참고 1). M16의 M09 관련 서술은 모듈 간 메모 M09-1에 있음 |
| C5 | 표기 설명 검증일 2026-12-22(ko·en), citations `verified_on` 2026-12-22, `rechecked_on` 최댓값 2026-12-22(71건 모두 있음), deprecations `verified_on` 2026-12-22. 일치 |
| C6 | `navigationTree.js` `title.ko` "모듈 9: 애플리케이션 로직 처리", `title.en` "Module 9: Processing Your Application Logic", H1·README 55행과 같음 |
| C7 | 본문 상호 참조(2.4→10.5·3.4, 3.4→6.13·3.5, 4.8→4.7, 6.3→3.6, 6.5→6.7, 6.17→7.2, 7.6→5.2, 9.3 표 등)가 가리키는 절에 해당 내용이 있음 |
| C8 | 문서 안 수치 모순 없음(30분·90분·15분, ENI 3,000, 페이로드 1MB, 폐기일). "아직"의 판단 표현은 권고 7 |

## 6. 검증 불가

없음. 61건 모두 읽었습니다.

## 7. 판단 보류

| 항목 | 이유 |
|---|---|
| 권고 12의 R6 등급 | "교재" 같은 명시어가 없는 본문 대조(특히 8.4 `이전 값(2021년 9월경)` 열)를 M01의 `강의 당시` 열(차단)과 같게 볼지. M02~M07 선례는 명시어가 없으면 권고였으므로 권고로 둠 |
| 참고 5 (ESM "직접 호출하지 않는 서비스") | 교재 원문 서술이고 현재 문서에 없으나 모순도 아님 |

## 8. 사용자 판단이 필요한 항목 (메인 에이전트 결정용)

| # | 항목 | verifier 의견 | 관련 |
|---|---|---|---|
| 1 | 본문의 간접 교재 대조(3.4·3.6·4.7·6.2·6.7 문장, 8.4 `이전 값` 열, en 393)를 R6로 걷어낼지 | 권고로 처리하고, 차단이 없으므로 "자율 진행" 표의 "재검증이 PASS면 남은 권고는 더 고치지 않음" 대상. 윤문 단계에서 문장은 현재 사실 서술로 바꾸고, 8.4 열 정리는 윤문 범위(사실 불변)에 들어가는지 메인 에이전트가 정해야 함 | 권고 12 |
| 2 | 표기 설명·10장의 "가장 큰 모듈" 주장 | 재검증 뒤 건수로는 M06(24)이 더 많아 사실이 아님. 삭제 권고. 표기 설명 블록은 윤문 대상에서 빠지므로 윤문 단계로 미루면 남음 | 권고 8 |
| 3 | 함수 시간 제한 30분 채택과 문서 간 차이 표기 | builder 처리(Lambda 문서 30분 주 수치 + 차이 명시)가 M02 9.5와 같은 틀이고 문서 7건이 30분이라 유지가 맞음. "아직"만 빼기를 권고 | 권고 7, 참고 7 |
| 4 | M11 503행의 15분 | 모듈 간 메모 M09-3이 1447행만 적음. M11 재검증 때 503행도 같이 보도록 메인 에이전트가 M11 위임 프롬프트에 적어 주면 됨(verifier는 새 행을 추가하지 않음) | 참고 2 |
