# M01 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M01 과정 개요. `webapp/public/content/M01-Intro_Summary.md`, `webapp/public/content/en/M01-Intro_Summary.md` |
| 대장 | `pipeline/facts/citations/M01.json`(23건), `pipeline/facts/deprecations/M01.yaml`(13건) |
| 범위 | `전체` (ko·en 전체, 절차 1~4. 절차 5 문체 잔존은 지시에 따라 건너뜀) |
| 기준 커밋 | `cd1f48e` (`git log -1 --format=%h`). 직전 커밋 `d84602a` 와의 diff 도 함께 확인 |
| builder 보고서 | `.agents/tasks/builder/20261222-0259-M01-revalidation.md` |
| 다시 읽은 출처 | 본문 출처 URL 23개 전부. tier1 16개는 AWS Documentation MCP(`read_documentation`·`search_table`), tier2 4개는 `web_fetch`, 강의실 과정 페이지 3개는 `curl` 로 응답 코드·리다이렉트 확인. 여기에 citations 에만 있는 `aws-builder-labs` 리다이렉트 1건과 블로그 3건의 게시일 메타데이터(`datePublished`)를 더 확인 |
| 검증일 | 2026-12-22 |

### 관련성 판단의 기준 범위

M01은 과정 운영 모듈입니다. 과정 목표 세 가지, 수강 전 권장 사항(선수 과정 두 개·언어), 실습 애플리케이션 Pollynotes와 그 구성 서비스의 한 줄 소개, 3일 어젠다, 실습 환경 접근을 다룹니다. 서비스별 기술 세부는 M02~M14가 맡습니다. `navigationTree.js` 의 태그도 `Pollynotes` 하나입니다.

## 2. 판정

**FAIL (차단 5)**. 권고 9, 참고 5.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M01-Intro_Summary` | `M01-Intro_Summary.md` 통과, `en/M01-Intro_Summary.md` 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M01-Intro_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 3건. 아래 셋 모두 사용자가 M16 재집계 때 맞추기로 한 항목이라 `참고`로만 적음 |

```text
README 근거 기록: 문서 742건 / citations 744건
README 출처 인용 합계: 문서 1,414건 / 본문 1420건
README 로케일별 출처: 문서 707건 / ko 710건, en 710건
집계 검사: 불일치 3건
```

`--stats` 의 M01 행은 `총 13 incorrect 8 changed 4 discouraged 1 ended 0` 이고 M16 2.1 표 74행(`| M01 과정 개요 | 13 | 8 | 4 | 1 | 0 |`)과 같습니다.

## 4. 발견

### 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | C3 | ko:245 / en:245 | 5.2 `AWS CloudFormation 표기` 행 ("현재 문서의 제목과 본문은 접두사 없는 `CloudFormation` 을 씁니다") | `deprecations/M01.yaml` 13건 중 CloudFormation 항목이 없음. `git log -S cloudformation -- pipeline/facts/deprecations/M01.yaml` 결과도 비어 있어 한 번도 등재된 적이 없음. citations `cloudformation-what-is` 에는 `corrects_courseware` 가 있음 | `changed` 항목(예: `cloudformation-name-prefix`, evidence `https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html`)을 등재하거나, 변경으로 보지 않는다면 5.2 표에서 이 행을 빼고 3.3 행에만 둔다. 등재하면 M01 `changed` 가 4→5 로 바뀌므로 M16 2.1 표·README 집계도 재집계 때 함께 맞춘다 |
| 차단 | R6 | ko:51 / en:51 | ko "교재는 두 곳에서 `.NET` 과 `C#` 을 섞어 적는데…", en "The introductions question on slide 15 asks the same thing as `Java, Python, C#`." | `pipeline/HANDOFF-tone-rewrite.md` 25·27행(본문의 교재 비교 문구·슬라이드 번호 제거). 교재 내부 불일치는 이미 5.1 `언어 목록` 행에 있음 | 본문은 "실습 언어는 Python · .NET(C#) · Java 중에서 고릅니다. 이 선택이 실습 IDE와 SDK를 정합니다" 같은 독립 서술만 남기고 대조 문장은 5.1 링크로 대신한다. en 51행은 ko 51행의 첫 두 문장(언어 선택, 첫날 오전)이 빠지고 슬라이드 15 서술로 바뀌어 있어 ko 를 고친 뒤 그대로 다시 옮긴다 |
| 차단 | R6 | ko:125–127 / en:125–127 | 3.4 표의 `강의 당시` 열: "슬라이드 6 강사 노트는…", "슬라이드 6·12는…", "슬라이드 9~11은…". 이번 커밋에서 새로 들어간 "교재 노트는 이 선택지를 적지 않습니다"(ko:125, en "the courseware notes do not list these choices"), "(교재의 Lambda 함수)"(ko:127, en "(the courseware's Lambda function)") | HANDOFF 25·27행. 다른 모듈(M02~M11)은 N장 전 본문에 교재·슬라이드 언급이 목차·표기 설명 두 줄뿐인데 M01은 6곳이 남음 | 3.4는 현재 사실만 서술한다(`강의 당시` 열 삭제, `지금` 열만). 교재와의 대조는 같은 내용이 이미 5.2·5.3 표에 있으므로 옮길 것은 없다. 새로 넣은 두 구절은 삭제한다 |
| 차단 | R6 | ko:163, 167 / en:163, 167 | "(노트는 "빅 데이터 애플리케이션 워크로드에 적합한 AWS 솔루션 파악" 이라고 적어 상자 제목과 어긋남)", "실습 2는 교재가 제목과 설명에서 서로 다른 실습을 가리킵니다." | HANDOFF 25행. 같은 내용이 5.1 `실습 2 (슬라이드 8)` 행에 있음 | 4.2 표의 학습 목표 칸은 비우거나 "Amazon S3 SDK로 노트 저장소를 다루는 실습" 수준의 중립 서술로 두고, 167행은 삭제하거나 "자세한 내용은 5.1절" 한 줄로 줄인다 |
| 차단 | R6 | en:145, 159, 171, 182, 192, 205 | 4.1~4.6 표 머리글 `Learning objective from the instructor notes` | ko 같은 위치는 `학습 목표` 로 교재 언급이 없음. en 에만 남은 대조 문구(번역 중 생긴 차이) | `Learning objective` 로 바꾼다 |

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:66, 243, 273 / en:66, 243, 273 | "세 주소 모두 HTTP 200으로 응답하지만 요청이 Skill Builder의 과정 페이지로 리다이렉트됩니다" | `curl -sI https://aws.amazon.com/training/classroom/developing-on-aws/` → `HTTP/2 301`, `location: https://skillbuilder.aws/learn/U51ZKKV5H8/developing-on-aws/RT7GZ2JGNN`. 리다이렉트를 따라간 최종 응답이 200. 나머지 두 주소도 `redirects=1`, 최종 200 | "세 주소는 Skill Builder 과정 페이지로 리다이렉트(HTTP 301)되고, 그 페이지가 HTTP 200으로 응답합니다"로 고친다. citations `classroom-*-live` 3건의 claim 과 deprecations `classroom-pages-moved-to-skillbuilder` detail 의 "HTTP 200 으로 응답하되" 도 같이 맞춘다 |
| 권고 | L3 | ko:259 / en:259 | 5.4 `Amazon Polly의 Generative·Long-form 엔진` 행: "교재의 "음성 모드"가 가리키는 선택지가 네 가지…로 늘었습니다" (절 제목 `교재 이후 추가된 항목`) | builder 는 3.4·5.2에서 "교재 이후 추가" 단정을 거뒀고(citations `polly-voice-engines` recheck_note) 이유로 교재 날짜를 알 수 없다고 적음. 문서 이력: Long-form 2023-11-16, Generative 2024-03-28 (https://docs.aws.amazon.com/polly/latest/dg/doc-history.html). README 14행은 교재를 "2023년 기준"이라고만 적어 Long-form 은 교재 시점과 겹칠 수 있음 | 5.4 행도 3.4·5.2와 같은 틀로 바꾼다: "문서 이력상 Long-form 은 2023년 11월 16일, Generative 는 2024년 3월 28일에 추가되었습니다". "늘었습니다"는 뺀다 |
| 권고 | L7 | ko:262 / en:262 | 5.4 `Lambda Web Functions` 행: "Node.js 코드가 포트를 열고 HTTP 요청을 직접 처리하며, Lambda가 HTTPS 엔드포인트를 제공합니다" (근거 칸은 문서 이력만) | 문서 이력의 `Lambda Web Functions` 항목(2026-10-12)은 "run web applications and API backends as HTTP servers with automatic scaling and a public HTTPS endpoint"까지만 적고 Node.js 는 없음. Node.js·포트 서술은 https://docs.aws.amazon.com/lambda/latest/dg/welcome.html 에 있음 | 근거 칸에 What is AWS Lambda? 링크를 더하거나 Node.js 구절을 뺀다. citations `lambda-two-primitives` claim 에도 Node.js 언급이 없으므로 남긴다면 claim 에 더한다 |
| 권고 | L3 | ko:213 / en:213 | "**실습 7은 이제 CloudWatch 콘솔에서 진행합니다.**" | https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html 는 "You can use either the Amazon CloudWatch console … or the X-Ray console" 이라고 하고 X-Ray 콘솔은 "no longer developing" 일 뿐 아직 있음. 실습 절차는 5.5 마지막 행에서 "이 문서의 대상이 아닙니다"라고 적어 확인하지 않은 상태 | "실습 7의 추적 화면은 CloudWatch 콘솔의 `X-Ray traces` → `Trace Map` 에서도 볼 수 있습니다. AWS는 X-Ray 콘솔을 더 이상 개발하지 않습니다"처럼 문서가 말하는 범위로 줄인다 |
| 권고 | R3 | ko:109·111, 125–127, 213 / en 같은 줄 | X-Ray 콘솔 상태가 3.3(111)·3.4(126)·4.6(213)·5.3(251)에, Lambda 세 프리미티브가 3.3(109)·3.4(127)·5.2(242)·5.4(261–262)에, Polly 엔진이 3.4(125)·5.2(241)·5.4(259)에 반복 | 5장 행은 지우지 않는 대상. 본문 안 반복만 대상 | 3.3 행은 서비스 한 줄 정의만 두고 "달라진 점은 3.4" 로 넘긴다. 4.6 단락(213)은 한 문장과 3.4 링크로 줄인다. 위 R6(3.4) 수정과 함께 하면 된다 |
| 권고 | R1·R2 | ko:127, 262 / en:127, 262 | 3.4 Lambda 행의 Web Functions·MicroVMs 설명과 API 이름(`CreateFunction`, `Invoke`, `AWS::Lambda::Function`), 5.4 Web Functions 행의 Node.js·포트·HTTPS 엔드포인트 세부 | 과정 개요 모듈의 범위를 넘는 세부. Lambda 는 M02(274·466·487행)와 M09(156·1897행)가 다룸 | M01 에는 "Lambda 함수 유형 이름이 Lambda Event Functions(이전 이름 Lambda functions)로 바뀌었고 이 과정의 실습은 이 유형을 씀, 같은 문서에 Web Functions·MicroVMs 도 있음" 정도만 두고 세부는 M09(또는 M02)로 넘긴다. 줄이더라도 5.4 행 자체는 유지 가능 |
| 권고 | R7 | ko:25 / en:25 | "기술 서비스를 직접 다루지 않으므로 이 문서도 짧습니다." | 정보 없는 메타 서술 | 삭제 |
| 권고 | C4 | M16 ko:668, 716, 861 / en:675, 723, 870 | "Lambda 컴퓨팅 프리미티브 두 가지 … 최대 8시간까지 상태 유지", "앞의 두 개가 교재 이후 추가되었습니다", "Lambda 프리미티브 두 가지" | M01 본문(3.4·5.2·5.4)은 이제 세 가지, "실행·일시 중지를 합쳐 최대 8시간", 날짜만 적고 "교재 이후"를 단정하지 않음 | M16 재집계 때 M01 서술에 맞춘다(지금 M01 단위에서 고칠 필요는 없음) |
| 권고 | C5 | README.md:39, 366 | "검증일 | 2026년 8월 25일", "검증일은 2026년 8월 25일입니다." | M01 ko·en 표기 설명, citations `verified_on`, deprecations `verified_on`, `rechecked_on` 최댓값이 모두 2026-12-22 | README 검증일은 모듈마다 달라지므로 M16·README 재집계 때 "모듈별 검증일" 또는 범위 표기로 바꾼다 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README.md:36–37, 274 | 근거 기록 742 / 출처 인용 1,414 / 로케일별 707 | `check_consistency.py`: 744 / 1420 / 710·710. M01 citations +2, 출처 줄 로케일별 +3 때문 | 사용자 결정대로 M16 재집계 때 맞춘다 |
| 참고 | L5 (판단 보류) | ko:115 / en:115 | "버전 2가 최신 주요 버전이며" / "Version 2 is the most recent major version" | 문서 원문 "The AWS CLI version 2 is the most recent major version" (https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html). content-rules 2장은 날짜 없는 "최신"을 금지하지만 문서 표현 그대로이고 문서 상단에 검증일이 있음 | 차단 기준에 해당하는지 확신이 없어 보류. 고친다면 "(2026년 12월 22일 확인)"을 붙인다 |
| 참고 | R6 (판단 보류) | ko:201 / en:201 | "여기 적힌 모듈 11·12의 제목은 각 모듈 표지의 제목과 조금씩 다릅니다." | "모듈 표지"가 교재 덱 표지를 가리키면 대조 문구지만, 이 사이트의 M11·M12 제목(`navigationTree.js`)과도 실제로 다르므로 독립 학습자료 안내로도 읽힘 | 남긴다면 "이 사이트의 모듈 11·12 제목은 '모던 애플리케이션 구축', '내 애플리케이션의 사용자에게 액세스 권한 부여하기'입니다" 처럼 사이트 기준으로 쓴다 |
| 참고 | L7 | `citations/M01.json` `lambda-doc-history` | "Lambda Web Functions 문서가 2026년 9월 23일 항목(배포·할당량)부터 2026년 10월 12일 항목…까지 올라 있다" | 문서 이력에 Web Functions 관련 항목이 그 뒤에도 있음(2026-11-04 Service-managed Elastic IP addresses 가 Web Functions networking 을 언급). 본문 262행은 두 날짜가 "올라 있다"고만 해서 틀리지 않음 | claim 의 "까지"를 "두 항목이 있다"로 바꾸면 정확하다 |
| 참고 | 모듈 간 | M02 ko:274, 466, 487, 498 | "Lambda Functions | Lambda MicroVMs", "두 컴퓨팅 프리미티브", "MicroVMs는 최대 8시간 상태 유지" | M01 재검증으로 M01은 세 프리미티브·"실행·일시 중지를 합쳐 최대 8시간"으로 바뀜 | M02 재검증 때 builder 가 같은 기준으로 맞춘다 |

## 5. 거짓 탐지 세부 (L1~L7)

builder 가 특히 확인을 바란 항목의 결과입니다.

| 확인 대상 | 결과 | 근거 |
|---|---|---|
| 3.3·3.4·5.2·5.4의 Lambda 세 프리미티브 | 일치. 문서는 "Lambda provides three compute primitives" 로 Event Functions·Web Functions·MicroVMs 를 제시하고, Note 에서 Event Functions 를 "the name for the original Lambda function type" 이라 하며 `CreateFunction`·`Invoke`·`AWS::Lambda::Function` 이 계속 *function* 을 쓴다고 적음 | https://docs.aws.amazon.com/lambda/latest/dg/welcome.html |
| "실행·일시 중지를 합쳐 최대 8시간" | 일치. 원문 "a total lifespan of up to 8 hours (including both running and suspended time)". 같은 페이지 비교 표의 Duration 칸은 "Up to 8 hours per session; suspend and resume across sessions" 로 표현이 다르지만 본문은 목록 문장을 따랐으므로 문제 없음 | 같은 페이지 |
| Event Functions 개명 날짜, Web Functions 날짜 | 일치. 문서 이력에 "AWS Lambda Event Functions" 2026-06-23, "Web Functions deployment and quotas" 2026-09-23, "Lambda Web Functions" 2026-10-12. MicroVMs 문서 추가는 2026-07-24 | https://docs.aws.amazon.com/lambda/latest/dg/lambda-releases.html (`search_table`) |
| Polly 문서 이력 날짜 | 일치. "New long-form voice engine added" 2023-11-16, "New generative voice engine added" 2024-03-28. 엔진 네 가지도 voice-engines 페이지와 일치 | https://docs.aws.amazon.com/polly/latest/dg/doc-history.html, https://docs.aws.amazon.com/polly/latest/dg/voice-engines-polly.html |
| 2.1 Cloud Practitioner Essentials 게시일 (L5) | 일치. `article:published_time` 2025-06-24T09:00:57-07:00. 13개 모듈, AI·ML·데이터 분석 레슨, 콘솔 시연, Cloud in Real Life, Coursera·edX 모두 본문에 있음. 날짜를 밝혀 L5 해소 | https://aws.amazon.com/blogs/training-and-certification/new-aws-cloud-practitioner-essentials/ |
| 3.4 새 출처 줄 3개 | 대응함. Polly 문서 이력 → 음성 모드 행의 날짜, What is AWS Lambda? → Lambda 행, Lambda 문서 이력 → "이전 이름 Lambda functions" | 위 세 페이지 |
| `lambda-two-primitives` id 유지 (L7) | claim 이 세 프리미티브 기준으로 다시 쓰였고 본문 3.3·3.4·5.2·5.4와 일치. id 이름만 "two"로 남은 것은 본문 참조 유지 목적이라 문제 삼지 않음 | `citations/M01.json` |
| 나머지 tier1 12개 (S3, DynamoDB, IAM, STS, Cognito, API Gateway, Polly what-is, X-Ray, CloudWatch, SAM, CloudFormation, CLI) | 본문 서술과 일치. Cognito 사용자 풀의 "인증·권한 부여"는 "Create a user pool when you want to authenticate and authorize users" 와 맞음 | 각 페이지 |
| tier2 (블로그 3, 몰입형 학습) | 일치. Technical Essentials 게시일 2021-06-23, Builder Labs 무료 학습 계획 블로그 2025-08-04(본문은 날짜 없이 내용만 인용, "최근" 표현 없음) | 각 페이지 |
| L4 지원 종료 | M01 의 `ended` 0건. `discouraged` 인 X-Ray 콘솔은 3.4·4.6·5.3에 상태와 대체(CloudWatch 콘솔 Trace Map)가 적혀 있음 | `deprecations/M01.yaml` |
| L6 ko·en | 숫자·날짜·서비스 이름·부정 긍정은 두 로케일이 같음. 서술 차이는 en:51(위 R6 차단 항목)과 en 4장 표 머리글(위 R6 차단 항목) | — |

### deprecations `confirmed` 판정 재확인

`confirmed` 11건 중 날짜·수치·위치가 있는 항목을 직접 다시 봤습니다.

| id | 다시 본 것 | 판정 |
|---|---|---|
| `xray-console-no-longer-developed` | "AWS is no longer developing the X-Ray console", Trace Map 위치, Insights, Application Signals | 맞음 |
| `classroom-pages-moved-to-skillbuilder` | curl 3건(301 → skillbuilder.aws, 최종 200), 13개 모듈·Coursera·edX | 판정은 맞음. detail 의 "HTTP 200 으로 응답하되"는 위 L3 권고 |
| `builder-labs-now-immersive-learning` | "over 200 guided, interactive experiences", Learning Assistant, `/training/digital/aws-builder-labs/` → `/training/digital/immersive-learning/` 리다이렉트 | 맞음 |
| `api-gateway-name-spacing` | 문서 제목 `Amazon API Gateway`. 추출본 68·329행 `Amazon APIGateway`, 236·242·249행 올바른 표기 | 맞음 |
| `iam-abbreviation-aws-iam` | 문서 제목 `AWS Identity and Access Management (IAM)`. 추출본 140행 `(AWS IAM)` | 맞음 |
| 교재 내부 6건 | 추출본 14행(과정 개요)·137행(과정 소개), 141행(영어 한 줄), 159·175행(실습 2), 259·263행과 M11 추출본 1행(어젠다 제목), 119·142행(접속 방법), 38·383행(언어 목록) | 맞음 |

## 6. 일관성 세부 (C1~C8)

| 코드 | 결과 |
|---|---|
| C1 | `check_parity.py` 일치 |
| C2 | README 3건 불일치(참고). M16 2.1 표 M01 행은 deprecations 와 일치 |
| C3 | 5.1 표 8행 ↔ `incorrect` 8건 일치. 5.3 표 1행 ↔ `discouraged` 1건 일치. 5.2 표 5행 ↔ `changed` 4건: **CloudFormation 표기 행에 대응 항목 없음(차단)** |
| C4 | M16 의 M01 관련 3곳이 옛 서술(권고) |
| C5 | M01 내부(ko 표기 설명 19행 "2026년 12월 22일", en 19행 "December 22, 2026", citations `verified_on` 2026-12-22, deprecations `verified_on` 2026-12-22, `rechecked_on` 최댓값 2026-12-22)는 모두 일치. README 는 2026-08-25(권고) |
| C6 | `navigationTree.js` `title` ko "모듈 1: 과정 개요" / en "Module 1: Course Overview", H1, README 모듈 표 모두 같음 |
| C7 | 본문 상호 참조 9곳(5장, 5.1, 5.5, 3.4, 4.1)이 가리키는 절에 해당 내용이 있음 |
| C8 | 수치·날짜 모순 없음. 5.4 Polly 행의 "교재 이후" 틀은 3.4·5.2와 어긋나지만 날짜끼리 모순은 아니어서 L3 권고로 둠 |

### 직전 검증일 확인 (2026-08-30 vs 2026-08-25)

M01 의 직전 검증일은 **2026-08-30** 입니다. `d84602a` 시점에 네 곳이 모두 이 값이었습니다.

| 위치 (d84602a) | 값 |
|---|---|
| `webapp/public/content/M01-Intro_Summary.md:19` | 검증일: 2026년 8월 30일 |
| `webapp/public/content/en/M01-Intro_Summary.md:19` | Verified on: August 30, 2026 |
| `pipeline/facts/citations/M01.json` `verified_on` | 2026-08-30 |
| `pipeline/facts/deprecations/M01.yaml` `verified_on` | 2026-08-30 |

2026-08-25 는 README(39·366행)의 프로젝트 전체 검증일과 `fact-check` 스킬 모드 2 5단계의 예시 값입니다. 모듈별 citations `verified_on` 은 재검증 전부터 2026-08-25(6개), 2026-08-30(6개), 2026-08-31(1개), 2026-09-01(2개)로 나뉘어 있었습니다. builder 보고서의 "직전 검증일 2026-08-30"은 맞습니다.

## 7. 불필요한 내용 요약 (R1~R8)

- ko 281줄, en 281줄. 위 권고·차단 제안을 모두 받아들이면 줄 수는 2~4줄 줄고(167행 단락, 25행 문장), 대부분은 3.4·4.6·3.3 표 칸의 글자 수가 줄어듭니다. 제안대로 고쳐도 h2 5개, 표 5개 이상, 출처 5개 이상은 유지됩니다. 코드 블록은 원래 없습니다.
- builder 가 범위 밖으로 제외한 항목(CloudWatch Omni, Polly 음성 복제, durable functions, Managed Instances 90분 제한)은 ko·en 본문 어디에도 없습니다(`grep -i "omni|복제|cloning|durable|Managed Instances"` 결과 없음).
- 1단계 초안 `pipeline/drafts/M01.stage1.md` 는 로컬에 있습니다. R4(근거 없는 확장)는 찾지 못했습니다. 5.4 행은 모두 근거가 있습니다.

## 8. 검증 불가 목록

| 출처 | 사유 |
|---|---|
| `aws.amazon.com/training/classroom/` 세 페이지의 본문 | Skill Builder 로 리다이렉트된 뒤 클라이언트 렌더링이라 본문을 읽지 못함. 본문도 5.5에 그렇게 적고 있음 |

## 9. 판단 보류 목록

| 항목 | 이유 |
|---|---|
| ko:115 / en:115 AWS CLI "최신 주요 버전" (L5) | 문서 원문 표현이고 문서 상단에 검증일이 있음. 날짜 없는 "최신" 금지 규칙에 걸리는지 확신이 없음 |
| ko:201 / en:201 "각 모듈 표지의 제목" (R6) | 교재 덱 표지를 뜻하는지 사이트 모듈 제목을 뜻하는지 문맥상 둘 다 가능 |
