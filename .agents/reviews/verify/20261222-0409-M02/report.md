# M02 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M02 AWS에 웹 애플리케이션 구축. `webapp/public/content/M02-WebApp_Summary.md`, `webapp/public/content/en/M02-WebApp_Summary.md` (ko·en 각 518줄) |
| 대장 | `pipeline/facts/citations/M02.json`(25건), `pipeline/facts/deprecations/M02.yaml`(18건, 교재 내부 5건 포함) |
| 범위 | `전체`. 절차 1~4. 절차 5(문체 잔존)는 윤문 전이라 지시대로 건너뜀 |
| 기준 커밋 | `c43b973` (`git log -1 --format=%h`). 내용 커밋 `3cb6692`, 비교 `git diff ff1360f..3cb6692` |
| builder 보고서 | `.agents/tasks/builder/20261222-0350-M02-revalidation.md` |
| 다시 읽은 출처 | 본문 출처 URL 24개 전부(모두 tier1, AWS Documentation MCP `read_documentation`·`read_sections`·`search_table`). 추가로 4건: `serverless/latest/devguide/welcome.html` 301 확인(`curl -sI`), Lambda 할당량 문서 `gettingstarted-limits.html`, Lambda 문서 이력 `lambda-releases.html`, DynamoDB 문서 첫 페이지 `https://docs.aws.amazon.com/dynamodb/` |
| 검증일 | 2026-12-22 |

### 관련성 판단의 기준 범위

M02는 아키텍처 워크스루 모듈입니다. 과정 애플리케이션 Pollynotes의 전체 그림을 보이고, 그림을 이루는 서비스(S3, DynamoDB, Lambda, API Gateway, Cognito, Polly, CloudWatch·X-Ray, IAM, SAM)가 각각 무엇을 맡는지 개요 수준으로 소개합니다. 서비스별 상세는 M05~M14가 맡습니다(1장 표). `navigationTree.js` 태그는 `Pollynotes`, `Architecture`, `Serverless`입니다. 1단계 초안 `pipeline/drafts/M02.stage1.md`와 추출본 `pipeline/extracted/M02.txt`가 로컬에 있어 교재 문구 대조에 썼습니다.

## 2. 판정

**FAIL (차단 1)**. 권고 13, 참고 14, 판단 보류 3.

차단은 9장의 절 구성(상태 ↔ 절 대응) 하나입니다. builder가 고친 사실 서술(partial 6건, not_found 1건)은 문서와 모두 맞습니다(5장).

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M02-WebApp_Summary` | `M02-WebApp_Summary.md` 통과, `en/M02-WebApp_Summary.md` 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M02-WebApp_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 8건. M02 행은 없음. 지시대로 `참고`로만 적음 |

```text
M16(ko) 2.1 표 M03: 문서 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5)
M16(ko) 2.1 표 M04: 문서 (23, 7, 10, 3, 3) / deprecations (20, 7, 7, 3, 3)
M16(en) 2.1 표 M03: 같음
M16(en) 2.1 표 M04: 같음
README 근거 기록: 문서 742건 / citations 764건
README 교재 대비 변경 사항: 문서 (344, 154, 125, 39, 26) / deprecations (343, 155, 123, 39, 26)
README 출처 인용 합계: 문서 1,414건 / 본문 1432건
README 로케일별 출처: 문서 707건 / ko 716건, en 716건
집계 검사: 불일치 8건
```

`--stats`의 M02 행은 `총 18 incorrect 9 changed 8 discouraged 1 ended 0`이고 M16 ko 75행(`| M02 웹 애플리케이션 구축 | 18 | 9 | 8 | 1 | 0 |`)과 같습니다. 본문 출처 줄은 ko 24, en 24로 builder 보고와 같습니다.

## 4. 발견

### 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | C3 | ko:469, 487, 505 / en:469, 487, 505 | 9장이 `9.1 교재와 다른 점` / `9.2 이 자료에서 더한 점` / `9.3 검증하지 못한 항목` 세 절뿐이고, 9.1 표 13행에 `incorrect` 4건(473·474·484·485), `changed` 8건(475~481·483), `discouraged` 1건(482)이 한 표에 섞여 있음 | `content-rules` 3장은 N.1 사실과 다른 항목 / N.2 동작·기본값 변경 / N.3 비권장·지원 종료 / N.4 교재 이후 추가 / N.5 검증하지 못한 항목을 요구하고, `module-consistency-review` C3는 "상태와 절이 맞는지(incorrect→N.1, changed→N.2, discouraged·ended→N.3)"를 봅니다. M01·M03~M13은 모두 다섯 절이고 M02만 세 절입니다(`awk` 로 각 모듈 N장 h3 확인). 9.1 행 ↔ deprecations 비내부 13건의 1:1 대응 자체는 맞습니다. 이번 diff 이전부터 있던 구성이지만 범위가 `전체`라 올립니다 | 9장을 다섯 절로 나눕니다. 9.1 교재와 다른 점(`incorrect` 4행), 9.2 동작·기본값이 변경된 항목(`changed` 행. 7장 (a)~(c) 결정 반영 뒤 5~8행), 9.3 비권장·지원 종료된 항목(X-Ray 콘솔 1행, "지원 종료 항목은 없습니다" 한 줄), 9.4 이 자료에서 더한 점(현 9.2), 9.5 검증하지 못한 항목(현 9.3). ko·en 같은 구조로 바꿉니다. `#92-…`·`#93-…` 앵커를 가리키는 링크는 M02·다른 모듈·`src`에 없어서(`grep` 0건) 헤딩 번호를 바꿔도 깨지는 링크가 없습니다. 이때 9.1과 9.2에 같은 내용이 두 번 나오는 Cognito 두 항목(480↔497, 483↔496)도 한쪽으로 정리합니다(7장) |

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | C3·L7 (사용자 판단 (a)) | ko:475 / en:475, `deprecations/M02.yaml` `dynamodb-fast-and-predictable-wording` | 9.1 `DynamoDB 정의` 행 "현재 정의는 … 성능 서술이 구체화되고 `서버리스`·`분산`이 정의에 들어왔습니다", detail "의미가 뒤집히는 오류는 아니지만 … 문장이 달라 보입니다" | DynamoDB 문서 첫 페이지 https://docs.aws.amazon.com/dynamodb/ (MCP, `generated_on: 2026-12-21`)는 지금도 "Amazon DynamoDB is a fully managed NoSQL database service that provides fast and predictable performance with seamless scalability."라고 씁니다. 추출본 `M02.txt` 315행 교재 문장 "완전관리형 NoSQL 데이터베이스 서비스로서 원활한 확장성과 함께 빠르고 예측 가능한 성능을 제공합니다"와 같은 문장입니다. 개발자 안내서(https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)는 다른 문장을 씁니다. AWS가 두 문장을 함께 쓰므로 steering "M01에서 나온 지적 패턴"의 "두 표기가 모두 쓰이면 등재하지 않습니다"에 해당합니다 | deprecations에서 빼고 9장 행도 뺍니다. 6.1 본문 정의 문장은 그대로 둡니다. 빼면 M02 `changed` 8→7, 총 18→17이고 M16 2.1 표 75행과 M16 531행(`[M02] [M07]`)을 M16 재집계 때 맞춥니다 |
| 권고 | C3·L7 (사용자 판단 (b)) | ko:480 / en:480, `cognito-builtin-signup-signin-ui`, citations `cognito-managed-login` `corrects_courseware` | 9.1 `Cognito 로그인 화면` 행, corrects_courseware "화면 이름과 콘솔 경로, 사용자 지정 방식(브랜딩 편집기)이 교재 이후 달라졌다" | 교재 문장(`M02.txt` 468행 "사용자 풀은 애플리케이션 사용자의 기본 제공 가입 및 로그인 옵션을 생성하는 사용자 디렉터리입니다")은 지금도 맞습니다. 문서는 managed login을 "A ready-to-use user interface (UI) for authentication operations"로 설명합니다. 문서의 "Later, Amazon Cognito introduced managed login"에는 날짜가 없어 교재 작성 뒤의 변화인지 확인되지 않습니다(https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). 같은 내용이 9.2 497행 `Cognito managed login과 브랜딩 편집기`에 이미 있습니다 | deprecations에서 빼고 9.1 행을 지우고, 9.4(현 9.2) 497행만 남깁니다. 497행의 "로그인 화면 이름과 사용자 지정 방식이 바뀌어"는 "로그인 화면에 브랜딩 버전이 두 가지 있어"로 바꿉니다. citations의 "교재 이후 달라졌다"도 같은 틀로 고칩니다 |
| 권고 | C3 (사용자 판단 (c)) | ko:483 / en:483, `cognito-feature-plans-added` | 9.1 `Cognito 요금제` 행 "사용자 풀·자격 증명 풀 두 구성 요소만 소개하고 요금제는 다루지 않음" | 교재는 요금 구조를 서술하지 않았으므로 틀린 서술이 없습니다(생략). 같은 내용이 9.2 496행 `Cognito 기능 요금제(Lite·Essentials·Plus)`에 있습니다. 변화의 근거로 쓸 수 있는 것은 문서 Note "Previously, some user pool features were included in an *advanced security features* pricing structure. The features that were included in this structure are now under either the Essentials or Plus plan." 하나입니다(https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) | (a)·(b)와 같이 deprecations에서 빼고 9.4에만 두는 쪽을 권합니다. 남기기로 하면 9.2(새 N.2)에 두고 detail에 위 Note를 변화의 근거로 적습니다 |
| 권고 | L3 | ko:496 / en:496 (관련: ko·en:483, deprecations `cognito-feature-plans-added` detail 끝 문장, citations `cognito-feature-plans` `corrects_courseware`) | "사용자 풀을 만들 때 **반드시** 만나는 선택이고" / "This is a choice you always meet when creating a user pool" | 기능 요금제 문서의 콘솔 절차는 "Choose an existing user pool from the list, or create a user pool. Select the **Settings** menu and review the **Feature plans** tab"입니다. 생성 단계에서 고른다고 쓰지 않고, 기본값은 Essentials입니다. M12 ko:520은 "현재 빠른 시작 문서의 생성 단계에는 기능 요금제를 고르는 지점이 없습니다"라고 적어 M02와 어긋납니다 | "신규 사용자 풀은 기본값 Essentials로 만들어지고, 요금제는 사용자 풀의 Settings → Feature plans 탭에서 확인·변경합니다"처럼 문서 절차대로 씁니다. 483행 "선택 화면을 만날 수 있습니다", deprecations detail "교재에 없는 선택 화면을 만나게 됩니다", citations "선택 화면을 만나게 된다"도 같이 맞춥니다 |
| 권고 | L3 | ko:130 / en:130 | "이 구성이 Pollynotes의 경로와 같습니다." / "This setup is the same as the Pollynotes path." | 서버리스 선택 안내서의 `Synchronous API backend` 시나리오는 API Gateway → Lambda → DynamoDB에 Cognito 인증과 SAM 정의를 더한 구성입니다(https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-serverless-service.html). Pollynotes는 여기에 S3 정적 호스팅, Polly, 자격 증명 풀이 더 있습니다. 3.3의 나머지(최종 업데이트 2026-09-04, 범주 표 다섯 행의 용도, 소개 문장, 시나리오 요약)는 문서와 일치합니다 | "Pollynotes의 API 경로(API Gateway → Lambda → DynamoDB)가 이 구성에 해당합니다"로 범위를 좁힙니다 |
| 권고 | C3 (표기) | ko:220, 275 / en:220, 275 | `### 5.3 MP3를 만드는 쪽: Amazon Polly 🔄`, `### 6.3 AWS Lambda` (표기 없음) | 🔄는 "강의 당시와 달라져 교정한 항목. 무엇이 달라졌는지는 9장"입니다. Polly는 9장에 교정 행도 deprecations 항목도 없고 9.2(더한 점)에만 있습니다(citations `polly-voice-engines` corrects_courseware "교재는 음성 엔진을 언급하지 않고"). 반대로 6.3은 9.1 477행 `AWS Lambda의 범위`(`changed`)의 본문인데 표기가 없습니다 | 5.3을 🆕로, 6.3에 🔄를 붙입니다. 끝 이모지는 슬러그에서 빠지므로 앵커(`#53-…`, `#63-aws-lambda`)는 바뀌지 않습니다 |
| 권고 | L5 | ko:432 / en:432 | "관측 영역에 추가된 기능도 있습니다." / "Some features have also been added to the observability area." | 날짜 없는 "추가된"은 교재 이후라는 시점 주장으로 읽힙니다. 표의 다섯 기능(Application Signals 등)은 https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html 에 있지만 도입일은 확인하지 않았습니다 | "관측 영역에는 다음 기능도 있습니다."로 바꿉니다 |
| 권고 | L3 | ko:457, 482 / en:457, 482 | "실습 7(모듈 14)의 화면 경로가 달라지는 지점입니다.", 9.1 X-Ray 행 "화면은 **CloudWatch 콘솔**의 `X-Ray traces` → `Trace Map`으로 옮겨졌습니다" | 문서는 "You can use either the Amazon CloudWatch console … or the X-Ray console"이고 X-Ray 콘솔은 "no longer developing"일 뿐 남아 있습니다(https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html). M01 재검증에서 같은 문장을 "에서도"로 고쳤습니다 | 457행 "실습 7(모듈 14)의 추적 맵은 CloudWatch 콘솔의 `X-Ray traces` → `Trace Map`에서도 볼 수 있습니다.", 482행 "…CloudWatch 콘솔의 `X-Ray traces` → `Trace Map`에서도 볼 수 있습니다"로 맞춥니다 |
| 권고 | R2·R8 | ko:392–396, 410–412 / en 같은 줄 | 7.5 managed login 제약 표(프로필 관리, 세션 쿠키, TLS, CORS, 브랜딩 스타일 자동 할당)와 요금제 표(적용 단위, `UserPoolTier`·`--user-pool-tier`, 전환) | M12 ko:281–283(TLS·CORS·`CreateManagedLoginBranding`)과 305–316(`UserPoolTier`·`--user-pool-tier`)이 같은 내용을 같은 출처로 자세히 다룹니다. 개요 모듈 범위를 넘는 세부입니다 | 두 표를 한두 문장("사용자 지정 도메인 TLS·CORS·프로필 관리 같은 제약과 API 설정은 모듈 12")으로 줄입니다. 약 10줄이 줄고, 표는 5개 이상 남습니다 |
| 권고 | R2 | ko:340 / en:340 | "주요 차이를 몇 개 더 보면, 엔드포인트 유형에서 … 자동 배포는 HTTP만 지원합니다." | M10 ko:115–125가 같은 비교 표를 갖고 있습니다(M10의 권한 부여 행은 낡음, 참고 N3) | 권한 부여 문장(JWT 포함, 이번에 고친 부분)만 남기고 나머지는 "모듈 10" 참조로 줄입니다 |
| 권고 | R2 | ko:269 / en:269 | 6.2 `모드 전환` 행 "프로비저닝 → 온디맨드는 24시간 롤링 윈도우에서 최대 4회…" | M07 ko:438, M08 ko:204가 같은 규칙을 다룹니다. 6.2 마지막 문장도 "용량 단위와 Auto Scaling은 모듈 7·8"이라고 넘깁니다 | 행을 지웁니다 |
| 권고 | L7 | `deprecations/M02.yaml` `ec2-vs-lambda-cost-framing` replacement | "요청·이벤트 구동 CRUD 는 Lambda Functions" | 본문과 다른 항목은 모두 `Lambda Event Functions`(이전 이름 Lambda functions)로 바뀌었습니다(https://docs.aws.amazon.com/lambda/latest/dg/welcome.html Note) | "Lambda Event Functions"로 바꿉니다 |
| 권고 | L7 | `citations/M02.json` `cognito-managed-login` `corrects_courseware` | "화면 이름과 콘솔 경로, 사용자 지정 방식(브랜딩 편집기)이 교재 이후 달라졌다" | managed login 도입 날짜를 문서 이력으로 확인한 기록이 없습니다. steering 패턴 "도입 시점을 문서 이력·릴리스 노트의 날짜로 확인하지 못하면 '교재 이후'라고 쓰지 않습니다" | (b) 결정과 함께 "교재는 화면 이름을 적지 않는다. 현재 문서에는 두 브랜딩 버전이 있다"로 고칩니다 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README.md, M16 | `check_consistency.py` 불일치 8건 | M02 행은 일치. README 수치와 M03·M04 행 차이 | 사용자 결정대로 M16 재집계 때 맞춥니다 |
| 참고 | C4 | M16 ko:505 / en 대응 줄, M16 ko:531 | "**managed login**(권장 브랜딩 버전)…문서는 classic 을 managed login 의 "더 얇고 덜 사용자 지정 가능한 선행 버전"이라 기술합니다 [M02]", DynamoDB "빠르고 예측 가능한" [M02] [M07] | M02는 "권장" 표현을 걷었고 그 인용은 기능 요금제 문서에 있다고 바로잡았습니다. `cross-module-notes.md`에 이 M16 행은 없습니다(#5는 Lambda만) | builder가 cross-module-notes에 M16 행을 추가합니다. M16 재집계 때 고칩니다 |
| 참고 | C4 | M10 ko:121–122 | REST "Amazon Cognito 직접 지원", "JWT 권한 부여자 미지원(JWT 검증은 Lambda 권한 부여자로)" | 현재 비교 표는 JWT 권한 부여자를 REST·HTTP 모두 "Yes", Cognito는 두 유형 모두 "Yes¹ (JWT 권한 부여자와 함께)"(https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html). 문서 이력 2026-11-17 "JWT authorizers for REST APIs". `cross-module-notes.md`에 M10 행이 없습니다 | builder가 cross-module-notes에 M10 행을 추가합니다 |
| 참고 | C4 | M12 ko:80, 278 | "managed login(최신)", 위치 칸 "managed login의 더 얇고 덜 사용자 지정 가능한 선행 버전" | M02가 같은 출처로 고친 내용(1세대 버전, 인용 위치)과 어긋납니다. cross-module-notes에 행이 없습니다 | M12 재검증에서 같은 기준으로 맞춥니다. builder가 행을 추가합니다 |
| 참고 | C4 | M09 | Lambda 호출당 15분(900초) | cross-module-notes #1에 있음 | 확인만 함 |
| 참고 | C4 | M11 | `serverless/latest/devguide` 인용 | cross-module-notes #3에 있음. `curl -sI` 결과 `HTTP/1.1 301`, `Location: …/choosing-aws-serverless-service.html` | 확인만 함 |
| 참고 | C4 | M01 ko:127, 240, 257 | Lambda 세 프리미티브, "실행·일시 중지 시간을 합쳐 최대 8시간" | M02 6.3·9.1·9.2와 일치합니다. M01이 빼서 넘긴 API 이름·`AWS::Lambda::Function` 서술은 M02 6.3에 있습니다(cross-module-notes #2의 M02 몫은 처리됨으로 볼 수 있음) | 없음 |
| 참고 | L5 | ko:405 / en:405 | "최신 사용자 풀 인증 기능 전체" / "All of the latest user pool authentication features" | 원문 "Essentials has all of the latest user pool authentication features". 문서 표현의 인용이지만 따옴표가 없음 | 따옴표로 인용임을 밝힙니다 |
| 참고 | L3 | ko:422 / en:422 | `### 8.1 추적은 CloudWatch 안으로 들어왔습니다 🔄` / `Tracing Has Moved into CloudWatch` | X-Ray 콘솔이 남아 있어 제목이 문서보다 넓습니다. 본문 첫 문장은 builder가 고쳤습니다 | 헤딩은 윤문 대상이 아니므로 다음 재검증 때 바꿉니다(링크 없음) |
| 참고 | L7 | ko:515 / en:515, citations `lambda-two-primitives` recheck_note | 9.3 "두 문서 사이의 차이가 어느 쪽 갱신 때문인지는 확인하지 못했습니다", recheck_note "Event Functions 의 호출당 시간이 15분에서 30분 … 으로 바뀌었다" | Lambda 할당량 문서도 "Function timeout: 1,800 seconds (30 minutes)"(https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html). Lambda 문서 이력에서 "30 minutes"·"1,800"은 0건이고 2018-10-10 "5 minutes to 15 minutes" 항목만 있습니다. 9.3 서술은 맞고, recheck_note의 "바뀌었다"는 문서 변경 시점을 단정합니다 | 9.3에 할당량 문서를 두 번째 근거로 더할 수 있습니다. recheck_note는 "이전 본문의 15분을 현재 문서의 30분으로 고쳤다"로 씁니다 |
| 참고 | L1 (정밀도) | ko:120 / en:120 | "컴퓨팅, API 계층, 데이터 스토리지, 배포와 IaC, 관측 같은 범주로 나눕니다" | 안내서 Choose 표는 일곱 범주(애플리케이션 통합, 오케스트레이션 포함). "같은"이라 틀리지 않습니다 | "일곱 범주 가운데 Pollynotes가 쓰는 다섯"으로 쓰면 더 정확합니다 |
| 참고 | 용어 (en만) | en:497 | "Cognito managed login and the branding designer" | en 385행과 문서는 "branding editor". ko는 모두 "브랜딩 편집기" | "branding editor"로 통일합니다 |
| 참고 | C7 | ko:513 / en:513 | "M09도 같은 항목을 같은 이유로 남겼습니다" | M09 ko:1913의 10.5 행은 MicroVMs·durable functions만 다루고 Web Functions는 없습니다 | M09 재검증 뒤 맞으면 그대로 둡니다 |
| 참고 | R7 | ko:136 / en:136 | 3.4 "이 모듈에서는 애플리케이션 아키텍처와 개별 구성 요소를 소개했습니다…" | 교재 요약 슬라이드 유래의 정리 문단으로 보입니다 | 남겨도 됩니다 |

## 5. 거짓 탐지 세부 (L1~L7)

builder가 확인을 바란 항목과 partial·not_found 결과입니다.

| 확인 대상 | 결과 | 근거 |
|---|---|---|
| 6.3 Lambda 세 프리미티브, Event Functions 개명, API·리소스 타입이 `function` 유지 | 일치. "Lambda provides three compute primitives", Note "Event Functions is the name for the original Lambda function type … the Lambda console labels it Event function … continue to use *function*" | https://docs.aws.amazon.com/lambda/latest/dg/welcome.html |
| 6.3 표 실행 시간·확장·과금 3열 | 일치. Duration "Up to 30 minutes per invocation … up to a year with Lambda Durable Functions" / "Up to 15 minutes per HTTP request (default 30 seconds)" / "Up to 8 hours per session". MicroVMs 합산은 첫 목록의 "a total lifespan of up to 8 hours (including both running and suspended time)". Web Functions "scaling to zero when idle", 과금 세 칸 모두 같은 표와 일치. 표가 Managed Instances 90분을 뺀 것은 범위 밖 처리로 문제 없음 | 같은 페이지 |
| 6.3 시간 제한 기본 3초, 최대 1,800초 | 일치. "default value … 3 seconds … up to a maximum value of 1,800 seconds (30 minutes)", 콘솔 단계 "between 1 and 1,800 seconds". 할당량 문서도 1,800초 | https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html, https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html |
| 6.4 결정 안내서 2026-11-13, 열두 가지 요소 | 일치. Last updated "November 13, 2026". Consider 탭 12개(Workload type and requirements, Performance needs, Processor architecture, Programming model and isolation, Scalability, Management overhead, Cost optimization, Latency and throughput, Compliance and security, Integration, Reliability and availability, Development and deployment experience). 750종·40%·72%·90%·25%, "the overhead is often justified", "multiple types of compute solutions in a single workload" 모두 일치 | https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-compute-service.html |
| 7.2 권한 부여 비교, JWT 2026-11-17 | 일치. Authorization 표에서 IAM·Lambda·JWT 두 유형 모두 Yes, 리소스 정책 REST만, Cognito 두 유형 Yes¹("You can use Amazon Cognito with a JWT authorizer"). 문서 이력 "JWT authorizers for REST APIs" November 17, 2026. 엔드포인트·테스트 호출·캐싱·요청 검증·카나리·개발자 포털·자동 배포도 표와 일치 | https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html, https://docs.aws.amazon.com/apigateway/latest/developerguide/history.html |
| 7.3 "수십만 건에 이르는 동시 API 호출" | 일치. "accepting and processing up to hundreds of thousands of concurrent API calls". 이전 "초당"은 사라짐 | https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html |
| 7.5 managed login·classic | 일치. "The classic hosted UI is a first-generation version of the managed login services … simpler design and fewer features. For example, passkey sign-in isn't available", "Later, Amazon Cognito introduced managed login, an updated hosted authentication service … a no-code visual editor". 세션 쿠키 1시간, TLS, CORS, `CreateManagedLoginBranding` 일치 | https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html |
| 7.5 Lite 행 인용 위치 | 일치. "a slimmer, less customizable predecessor to managed login"은 기능 요금제 페이지 Lite 설명에 있음. 출처 줄도 그 페이지 | https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html |
| 5.3 Polly 날짜 | 일치. "New long-form voice engine added" November 16, 2023, "New generative voice engine added" March 28, 2024. 엔진 네 가지, 합성 텍스트에만 과금·캐시 재생 무료, Newscaster 일치 | https://docs.aws.amazon.com/polly/latest/dg/doc-history.html, voice-engines-polly.html, what-is.html |
| 3.3 재작성과 새 근거 | 대체로 뒷받침됨. 301 이동은 `curl -sI`로 재확인. 최종 업데이트 September 4, 2026, Introduction 문장, Choose 표의 다섯 범주 용도, `Synchronous API backend` 문단이 본문과 일치. "Pollynotes의 경로와 같습니다" 한 문장만 넓음(권고). 이전 서술(IAM 포함 네 가지, "장기 실행 서버" 정의)을 뺀 것은 옮겨 간 페이지에 그 서술이 없으므로 적절 | https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-serverless-service.html |
| 5.2 웹 사이트 엔드포인트 행 | 일치. "Amazon S3 website endpoints do not support HTTPS or access points", "Requester Pays buckets do not allow access through a website endpoint". Amplify "We recommend", SSE-KMS → CloudFront + OAC 일치 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html, WebsiteHosting.html |
| 나머지(S3 Welcome, DynamoDB 두 페이지, IAM, CLI, sdkref, SAM, Cognito what-is, CloudWatch, X-Ray) | 본문과 일치 | 각 페이지 |
| L4 지원 종료 | M02 `ended` 0건. `validate.py` 9번 경고 없음. `discouraged` X-Ray 콘솔은 8.2·9.1에 상태와 대체가 적혀 있음 | `deprecations/M02.yaml` |
| L5 시점 | 지난 날짜를 미래형으로 쓴 곳 없음. 날짜 없는 시점어는 432행 "추가된"(권고), 405행 "최신"(참고, 원문 인용) | — |
| L6 ko·en | 줄마다 숫자 집합을 비교했고 차이는 월 표기(`12월`↔`December`), `1순위`↔`first`, `1세대`↔`first-generation`, `1년`↔`a year` 같은 표기 차이뿐입니다. 부정·긍정과 서비스 이름도 같습니다 | `python3` 줄 단위 비교 |
| R6 교재 대조 문구 | 본문(1~462행)에 `교재`·`슬라이드`·`강사`·`책에`·`courseware`·`slide`·`instructor` 없음(목차 9장 링크 제목과 표기 설명 제외) | `grep` |

## 6. 일관성 세부 (C1~C8)

| 코드 | 결과 |
|---|---|
| C1 | `check_parity.py` 일치 |
| C2 | M02 행 일치. README·M03·M04 불일치는 참고 |
| C3 | 9.1 13행 ↔ deprecations 비내부 13건은 1:1(473 `apigateway-rest-api-only`, 474 `console-supports-all-functions`, 475 `dynamodb-fast-and-predictable-wording`, 476 `dynamodb-capacity-sizing-default-mode`, 477 `lambda-two-compute-primitives`, 478 `ec2-vs-lambda-cost-framing`, 479 `s3-frontend-hosting-recommendation`, 480 `cognito-builtin-signup-signin-ui`, 481 `cloudwatch-xray-separate-services`, 482 `xray-console-no-longer-developed`, 483 `cognito-feature-plans-added`, 484 `api-gateway-name-spacing`, 485 `iam-abbreviation-aws-iam`). **상태 ↔ 절은 맞지 않음(차단).** 교재 내부 5건은 9장에 없음(판단 보류) |
| C4 | M01 일치. M16 505·531, M10 121–122, M12 80·278은 참고 |
| C5 | ko 23행 "2026년 12월 22일", en "December 22, 2026", citations·deprecations `verified_on` 2026-12-22, `rechecked_on` 최댓값 2026-12-22 일치. README 검증일은 M16 재집계 때 |
| C6 | `navigationTree.js` ko "모듈 2: AWS에 웹 애플리케이션 구축" / en "Module 2: Building a Web Application on AWS", H1, README 48행 모두 같음 |
| C7 | "모듈 6"(M06 1120·1122·1144·1150에 Amplify·HTTPS·액세스 포인트·Requester Pays 있음), "모듈 7·8", "모듈 9", "모듈 10", "모듈 12", "모듈 14" 참조가 가리키는 내용이 있음. 513행 M09 언급만 참고 |
| C8 | 수치·날짜 모순 없음. 30분(6.3·9.1)과 15분(9.3에서 안내서 차이로 밝힘)은 모순이 아니라 문서 간 차이 기록 |

## 7. 사용자 판단이 필요한 것

builder가 넘긴 질문(보고서 8장 3번)에 대한 의견입니다. 규칙은 steering "M01에서 나온 지적 패턴"의 "교재가 틀렸다는 근거 없이 `changed`로 등재하지 않습니다. 두 표기가 모두 쓰이면 등재하지 않습니다"입니다.

| # | 항목 | 교재 문구(추출본) | 문서로 다시 본 결과 | verifier 의견 | 빼면 바뀌는 집계 |
|---|---|---|---|---|---|
| (a) | `dynamodb-fast-and-predictable-wording` (`changed`) | `M02.txt` 315행 "완전관리형 NoSQL 데이터베이스 서비스로서 원활한 확장성과 함께 빠르고 예측 가능한 성능을 제공합니다" | DynamoDB 문서 첫 페이지(https://docs.aws.amazon.com/dynamodb/)가 같은 문장을 지금도 씀. 개발자 안내서는 "serverless, fully managed, distributed NoSQL database with single-digit millisecond performance at any scale" | **빼야 합니다.** 두 문장을 AWS가 함께 쓰므로 등재 기준에 맞지 않습니다. 6.1 본문은 개발자 안내서 정의 그대로 두면 됩니다 | M02 총 −1, `changed` −1. M16 2.1 표 75행, M16 531행(M07과 공유하는 행이므로 M07 재검증 때 같은 판단 필요) |
| (b) | `cognito-builtin-signup-signin-ui` (`changed`) | `M02.txt` 468행 "사용자 풀은 애플리케이션 사용자의 기본 제공 가입 및 로그인 옵션을 생성하는 사용자 디렉터리입니다" | 교재 문장은 지금도 맞음("A ready-to-use user interface (UI) for authentication operations"). managed login은 "Later … introduced"로만 적혀 날짜 없음. 기본 브랜딩 버전이 바뀌었다는 서술도 없음 | **빼고 9.4(더한 점)로 두는 쪽을 권합니다.** 화면 이름이 생겼다는 것은 추가 정보이지 교재 서술의 변경이 아닙니다. 9.2 497행에 이미 같은 항목이 있어 중복도 사라집니다 | M02 총 −1, `changed` −1. M16 505행 |
| (c) | `cognito-feature-plans-added` (`changed`) | `M02.txt` 468행 일대. 교재는 두 구성 요소만 소개하고 요금 구조를 적지 않음 | 문서 Note가 "Previously … advanced security features pricing structure … now under either the Essentials or Plus plan"이라고 요금 구조 변화를 적음. 다만 교재가 옛 구조를 서술하지 않았으므로 교재 문장 중 바뀐 것은 없음 | **빼고 9.4로 두는 쪽을 권합니다.** (b)보다는 변화의 근거가 있어, 남기기로 하면 N.2에 두고 detail에 위 Note를 근거로 적습니다. 9.2 496행과의 중복은 어느 쪽이든 정리합니다 | M02 총 −1, `changed` −1 |

(a)~(c)를 모두 빼면 M02는 `총 15 / incorrect 9 / changed 5 / discouraged 1 / ended 0`이 되고, README 교재 대비 변경 사항 합계와 `changed` 합계가 3씩 줄어듭니다. M16 재집계 때 `check_consistency.py`로 맞춥니다. 같은 성격의 항목이 둘 더 있어 판단 보류에 적었습니다(9장 H2).

## 8. 검증 불가 목록

없음. 본문 출처 24개를 모두 읽었습니다.

## 9. 판단 보류 목록

| # | 항목 | 이유 |
|---|---|---|
| H1 | 교재 내부 5건(`module4-title-permissions-vs-authorization`, `module2-title-build-vs-construct`, `slide2-no-title`, `slide2-connection-three-options`, `diagram-label-language-mix`)이 9장에 없음(C3 역방향) | C3 규칙에는 예외가 없고 M01은 교재 내부 항목을 5.1에 넣었습니다. 반면 M11~M13은 교재 내부 항목 대부분을 N장에 넣지 않았습니다(제목 문자열 대조, M13 21건 중 4건만 확인됨). 프로젝트 전체 기준이 정해져 있지 않아 등급을 올리지 않았습니다. 넣기로 하면 차단 B1의 새 9.1에 다섯 행을 더하고, M16 집계는 그대로입니다 |
| H2 | `dynamodb-capacity-sizing-default-mode`(`changed`), `apigateway-rest-api-only`(`incorrect`) | 둘 다 교재가 생략한 것(용량 모드 구분, HTTP·WebSocket API)을 변경·오류로 둔 항목으로, 7장 (b)·(c)와 같은 유형입니다. 이번 diff로 바뀐 항목이 아니고, 온디맨드가 기본값이 된 날짜를 DynamoDB 문서 이력으로 확인하지 않았습니다. 사용자가 (b)·(c)를 빼기로 하면 같은 기준으로 다시 볼 대상입니다 |
| H3 | ko·en:428 8.1 표 `CloudWatch 에이전트 … 지표·로그·추적을 함께 수집` | 문서 절 제목 "Use the CloudWatch agent to gather metrics, logs, and traces from Amazon EC2 fleets"는 추적을 적지만 그 아래 문단은 지표·로그만 적습니다. 제목을 근거로 맞다고 보았고 발견으로 올리지 않았습니다 |

## 10. 불필요한 내용 요약 (R1~R8)

- ko 518줄, en 518줄. 권고(R2 세 건)를 모두 받아들이면 약 13~15줄이 줄어듭니다(7.5 두 표 약 10줄, 6.2 한 행, 7.2 문단 축약). 차단 B1과 (a)~(c) 결정으로 9장 행이 2~3개 더 줄 수 있습니다. 제안대로 고쳐도 h2 9개, 표 5개 이상, 코드 블록 3개, 출처 5개 이상은 유지됩니다.
- builder가 범위 밖으로 제외한 항목(CloudWatch Omni, Polly 음성 복제, API Portal, DynamoDB 벡터 인덱스, Cognito 세션 관리 등)은 본문에 없습니다.
- R4(근거 없는 확장)와 R6(대조 문구)는 찾지 못했습니다.
