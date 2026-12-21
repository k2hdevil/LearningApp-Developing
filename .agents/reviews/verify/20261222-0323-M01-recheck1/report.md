# M01 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M01 과정 개요. `webapp/public/content/M01-Intro_Summary.md`, `webapp/public/content/en/M01-Intro_Summary.md` (ko·en 모두 278줄) |
| 대장 | `pipeline/facts/citations/M01.json`(23건), `pipeline/facts/deprecations/M01.yaml`(13건) |
| 범위 | `바뀐 절만`. 비교 기준 `git diff 8715368..df5d0c1`. diff가 H2 다섯 개(1~5장)에 모두 걸쳐 있어 출처 23개를 전부 다시 읽었고, 발견 판정은 diff에 나온 줄과 그 줄이 기대는 표·문장에 한정했습니다 |
| 기준 커밋 | `df5d0c1` (`git log -1 --format=%h`) |
| 이전 산출물 | `.agents/reviews/verify/20261222-0307-M01/report.md`·`findings.json` (FAIL, 차단 5·권고 9·참고 5), builder 보고서 `.agents/tasks/builder/20261222-0317-M01-fix-round1.md` |
| 다시 읽은 출처 | 본문 출처 23개 전부. tier1 16개는 AWS Documentation MCP(`read_documentation`·`search_table`), tier2 4개는 `web_fetch`(블로그 2개는 `curl`로 `article:published_time`도 확인), 강의실 과정 페이지 3개는 `curl`로 응답 코드·리다이렉트 확인. C3 판단을 위해 `https://aws.amazon.com/cloudformation/`(tier2)을 하나 더 읽음 |
| 검증일 | 2026-12-22 |
| 절차 5(문체 잔존) | 건너뜀. M01은 아직 윤문 단계 전입니다(작업 순서: 재검증 → M16 → M17 → 윤문) |

## 2. 판정

**PASS (차단 0)**. 권고 1, 참고 12.

이전 차단 5건은 모두 해소되었고, 수정으로 새로 생긴 차단은 없습니다.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M01-Intro_Summary` | `M01-Intro_Summary.md` 통과, `en/M01-Intro_Summary.md` 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M01-Intro_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 3건. 사용자가 M16 재집계 때 맞추기로 한 항목이라 `참고`로만 적습니다 |

```text
README 근거 기록: 문서 742건 / citations 744건
README 출처 인용 합계: 문서 1,414건 / 본문 1420건
README 로케일별 출처: 문서 707건 / ko 710건, en 710건
집계 검사: 불일치 3건
```

수정 전(cd1f48e)과 같은 3건입니다. 이번 수정은 출처 줄 수와 citations 건수를 바꾸지 않았습니다.

## 4. 이전 차단 5건 해소 여부

| # | 이전 지적 | 판정 | 직접 확인한 내용 |
|---|---|---|---|
| 1 | C3 ko·en:245 5.2 `AWS CloudFormation 표기` 행에 deprecations 대응 없음 | **해소** | 5.2 표는 4행(음성 모드, Lambda 범위, 선수 과정 페이지 위치, Builder Labs 소개 위치)이고 `deprecations/M01.yaml`의 `changed` 4건(`polly-voice-mode-two-engines`, `lambda-two-compute-primitives`, `classroom-pages-moved-to-skillbuilder`, `builder-labs-now-immersive-learning`)과 1:1로 맞습니다. 5.1 8행 ↔ `incorrect` 8건, 5.3 1행 ↔ `discouraged` 1건도 그대로 맞습니다. `cloudformation-what-is`의 `corrects_courseware`가 지워지고 `recheck_note`에 이유가 남았습니다. 판단의 적절성은 7장 (a) |
| 2 | R6 ko·en:51 `.NET`·`C#` 대조 문구, en 문장 구성 차이 | **해소** | ko 51행은 "실습에서 쓸 언어는 … 중에서 고릅니다. 이 선택이 실습 IDE와 SDK를 결정하므로 첫날 오전에 정해 두는 편이 좋습니다. `.NET` 은 플랫폼이고 `C#` 은 그 플랫폼의 언어입니다(5.1절)"로 교재 언급이 없습니다. en 51행도 같은 세 문장 구성이고 슬라이드 15 언급이 사라졌습니다 |
| 3 | R6 ko·en:125–127 3.4 `강의 당시` 열과 새 대조 구절 | **해소** | 3.4 표는 3열(`항목 | 지금 | 근거`, en `Item | Now | Source`)이고 ko·en 행 수와 열 수가 같습니다(`check_parity` 일치). "교재 노트는 이 선택지를 적지 않습니다", "(교재의 Lambda 함수)", en "the courseware notes do not list these choices", "(the courseware's Lambda function)"이 모두 없습니다. 삭제된 `강의 당시` 열의 내용(슬라이드 6 음성 모드, 슬라이드 6·12 X-Ray, 슬라이드 9~11 Lambda)은 5.2 `음성 모드`·`AWS Lambda의 범위` 행과 5.3 X-Ray 행의 교재 기재 열에 이미 있습니다 |
| 4 | R6 ko·en:163, 167 4.2 학습 목표 칸과 167행 단락 | **해소** | ko 163행 학습 목표 칸은 "AWS SDK로 Amazon S3를 사용하는 솔루션 개발", en은 "Develop a solution that uses Amazon S3 through the AWS SDK"로 노트·상자 제목 대조가 없습니다. 167행 단락은 ko·en 모두 삭제되었고 같은 내용은 5.1 `실습 2 (슬라이드 8)` 행에 남아 있습니다 |
| 5 | R6 en:145, 159, 171, 182, 192, 205 표 머리글 `Learning objective from the instructor notes` | **해소** | en 145·159·169·180·190·203행(줄 번호는 수정 뒤) 모두 `| Item | Title | Learning objective |`. `instructor notes`는 en 본문(1~215행)에 더 이상 없습니다 |

본문(N장 앞, ko 1~215행·en 1~215행)에 남은 `교재`·`courseware`는 목차의 5장 링크 제목뿐이고, `슬라이드`·`slide`는 없습니다.

## 5. 발견

### 차단

없음.

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:256 / en:256 (절 제목 ko:252 `### 5.4 교재 이후 추가된 항목`, en:252 `### 5.4 Added After the Courseware`) | "교재 작성 시점과의 선후는 확인하지 못해 날짜만 적습니다" / "We could not establish how these dates relate to when the courseware was written, so we give only the dates" | 절 제목은 "교재 이후 추가"를 단정하고 행은 그 단정을 거둡니다. 행 안에서 밝혔으므로 거짓은 아니지만(L1·L2 아님), 표 자리가 행이 거둔 주장을 다시 합니다. 날짜끼리는 모순이 없어 C8도 아닙니다. 같은 엔진 네 가지와 두 날짜가 5.2 `음성 모드` 행(ko·en:239)에 이미 있습니다. 문서 이력: Long-form "New long-form voice engine added" 2023-11-16, Generative "New generative voice engine added" 2024-03-28 (https://docs.aws.amazon.com/polly/latest/dg/doc-history.html). 교재 날짜를 정할 공식 근거는 없습니다(README 14행 "교재는 2023년 기준"은 이 프로젝트의 서술이고 AWS 근거가 아님) | 5.4에서 이 행을 빼고, 이 행에만 있는 Newscaster 문장(What Is Amazon Polly? 근거)은 5.2 `음성 모드` 행 끝으로 옮기거나 뺍니다. 절 제목·앵커는 그대로 둘 수 있습니다. 행을 남기기로 하면 그 이유를 builder 보고서에 적습니다. 사용자 판단 항목 (b) |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | R6 (해당 없음 판단) | ko:99 / en:99 | "세 서비스는 강의 당시와 화면 경로나 범위가 달라졌습니다(→ 3.4절)" / "Three of them have moved or widened since the class" | R6가 걷어내는 대상은 "교재는 X라고 하지만 Y", 슬라이드 번호처럼 교재 내용을 옮겨 대조하는 서술입니다(`pipeline/HANDOFF-tone-rewrite.md` 1장 2·3번). 이 문장은 교재가 무엇을 적었는지 말하지 않고, 🔄 표기와 같은 뜻으로 3.4를 가리키기만 합니다. 같은 꼴의 본문 문장이 M12:75("강의 당시 이후 Amazon Cognito에 추가·변경된 것이 많습니다")에도 있습니다. 그래서 R6 차단으로 보지 않습니다 | 고치지 않아도 됩니다. 3.4 ko 제목("지금은 달라진 세 지점")과 어조를 맞추려면 "세 서비스는 달라진 점이 있습니다(→ 3.4절)"로 줄일 수 있습니다 |
| 참고 | R6 (해당 없음 판단) | ko:17–18 / en:17–18 | `표기 설명`의 "강의에서 다루지 않은 내용", "강의 당시와 달라져 교정한 항목" | `표기 설명` 블록은 지우지 않는 대상이고(content-relevance-review "지우면 안 되는 것"), M02~M15 표기 설명도 같은 문구입니다 | 그대로 둡니다 |
| 참고 | R6 (헤딩) | en:119 | `### 3.4 Three Things That Have Changed Since the Class 🔄` | ko 헤딩은 "지금은 달라진 세 지점"으로 강의를 언급하지 않는데 en 헤딩만 "Since the Class"를 씁니다. 헤딩이라 앵커(`#34-three-things-that-have-changed-since-the-class`)와 목차·상호 참조 4곳(en:99, 109, 111, 211)이 걸려 있습니다 | 이번 단위에서 바꾸지 않습니다. 영어 윤문 단계에서 바꾸려면 앵커와 참조를 함께 바꿉니다 |
| 참고 | L3 | ko:211 / en:211 | "실습 7의 추적 화면은 CloudWatch 콘솔의 `X-Ray traces` → `Trace Map` 에서도 볼 수 있습니다." | 문서: "The X-Ray Service map and CloudWatch ServiceLens map have been combined into the X-Ray trace map within the Amazon CloudWatch console … choose **Trace Map** under **X-Ray traces**", "You can use either the Amazon CloudWatch console … or the X-Ray console". "에서도"가 X-Ray 콘솔이 남아 있다는 사실과 맞고, 이전 권고(L3 "이제 CloudWatch 콘솔에서 진행")는 해소되었습니다. 다만 `Trace Map`은 맵 화면이고 추적 목록은 같은 `X-Ray traces` 아래 다른 항목이라 "추적 화면"이 조금 넓습니다 | 정밀하게 하려면 "실습 7의 추적 맵은 …"(en "The trace map for lab 7 …")으로 씁니다. 지금 문장도 틀리지 않습니다 |
| 참고 | C7 | ko:99, 110 / en:99, 110 | 3.3 도입은 "세 서비스는 … 달라졌습니다(→ 3.4절)"인데 3.3 표에서 3.4를 가리키는 행은 Lambda(109)·X-Ray(111) 둘뿐이고 Polly(110)에는 링크가 없습니다 | 3.4 표의 세 항목은 음성 모드(Polly)·X-Ray·Lambda | Polly 행 끝에 "음성 엔진은 3.4절"을 붙이면 세 서비스가 모두 이어집니다 |
| 참고 | R7 | ko:114 / en:114 | 3.3 `AWS CloudFormation` 행 "문서 본문 표기는 접두사 없는 `CloudFormation`" | 5.2 행을 지운 뒤 이 구절은 어떤 변경 항목과도 이어지지 않습니다. 사실로는 맞습니다(Welcome 페이지 본문은 `CloudFormation`) | 남겨도 됩니다. 빼려면 "템플릿으로 AWS 리소스를 모델링·프로비저닝"만 남깁니다. 사용자 판단 (a)와 같이 정하면 됩니다 |
| 참고 | C8 (en만) | en:199 | "The wording in the table above can differ slightly" | en 4.5 표의 모듈 12 제목 `Granting Access to Your Application Users`가 `navigationTree.js` en 제목과 똑같습니다. 모듈 11만 다릅니다(`Building Modern Applications` vs `Building a Modern Application`). "can"이라 틀린 말은 아닙니다 | 그대로 두거나, 영어 윤문 때 "Module 11 is titled … on this site"처럼 다른 쪽만 적습니다 |
| 참고 | C2 | README.md:36–37, 274 | 근거 기록 742 / 출처 인용 1,414 / 로케일별 707 | `check_consistency.py`: 744 / 1420 / 710·710 | 사용자 결정대로 M16 재집계 때 맞춥니다 |
| 참고 | C4 | M16 ko:668, 716, 861 / en:675, 723, 870 | "Lambda 컴퓨팅 프리미티브 두 가지 …" 등 | M01은 세 가지 기준 | M16 재집계 때 맞춥니다(builder가 다음 단위로 넘김) |
| 참고 | C5 | README.md:39, 366 | 검증일 2026년 8월 25일 | M01 표기 설명·citations·deprecations `verified_on` 2026-12-22 | M16·README 재집계 때 맞춥니다 |
| 참고 | 모듈 간 | M02 ko:274, 466, 487, 498 | "두 컴퓨팅 프리미티브", "MicroVMs는 최대 8시간 상태 유지" | M01은 세 프리미티브, "실행·일시 중지를 합쳐 최대 8시간" | M02 재검증 때 맞춥니다. builder 보고서 3장 "이동 메모"의 API 이름·`AWS::Lambda::Function` 서술도 그때 옮길 곳을 정합니다 |
| 참고 | L5 | ko:115 / en:115 | "버전 2가 최신 주요 버전" / "Version 2 is the most recent major version" | 문서 원문 "The AWS CLI version 2 is the most recent major version of the AWS CLI" (https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html, 오늘 다시 읽음) | 지시대로 그대로 둡니다 |

## 6. 수정으로 바뀐 절의 거짓 탐지 (L1~L7)

| 확인 대상 | 결과 | 근거 |
|---|---|---|
| 3.4 Lambda 행 축소 | **사실 변경 없음.** "Lambda 함수 유형의 이름이 Lambda Event Functions(이전 이름 Lambda functions)로 바뀌었고 … 같은 문서에 Lambda Web Functions와 Lambda MicroVMs도 있습니다"는 문서의 "Lambda provides three compute primitives", Note의 "Event Functions is the name for the original Lambda function type", 문서 이력 2026-06-23 "AWS Lambda Event Functions (formerly Lambda functions)"와 맞습니다. 뺀 내용(API 이름 `CreateFunction`·`Invoke`, `AWS::Lambda::Function`, 8시간, 각 프리미티브 설명)은 지운 것이지 바꾼 것이 아니고, 8시간·Web Functions 설명은 5.4 행에, 세 프리미티브는 5.2 행에 그대로 있습니다. API 이름은 이제 M01 어디에도 없고 citations `lambda-two-primitives`·deprecations `lambda-two-compute-primitives`에만 남았습니다(본문보다 기록이 넓은 것은 L7 위반이 아님) | https://docs.aws.amazon.com/lambda/latest/dg/welcome.html, https://docs.aws.amazon.com/lambda/latest/dg/lambda-releases.html |
| 3.4 표 구조 | ko·en 모두 3열 3행, 출처 줄 4개(Polly voice engines, Polly 문서 이력, What is AWS Lambda?, Lambda 문서 이력). 4개 모두 3.4 행이 쓰는 사실에 대응합니다 | `check_parity` 일치 |
| 3.3 Lambda·X-Ray 행 | Lambda "서버 프로비저닝·관리 없이 코드를 실행하는 서버리스 컴퓨팅 서비스"는 "AWS Lambda is a serverless compute service. With Lambda, you can run code without provisioning or managing servers"와 일치. X-Ray "애플리케이션이 처리하는 요청을 추적"은 "distributed tracing for application requests"와 일치 | 같은 두 페이지 |
| 4.6(ko·en:211) X-Ray 콘솔 문장 | **일치.** "AWS is no longer developing the X-Ray console", "choose Trace Map under X-Ray traces from the left navigation pane", 두 콘솔 모두 쓸 수 있다는 서술과 맞습니다. 정밀도 참고 1건(5장 참고) | https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html |
| 3.4·5.2·5.4 Polly 날짜 | 일치. 2023-11-16 Long-form, 2024-03-28 Generative. 엔진 네 가지는 voice-engines 페이지, Newscaster는 What Is Amazon Polly?("Neural TTS technology also supports a Newscaster speaking style")와 일치. 문서 이력에 2026-11-19 "Voice cloning (preview)"이 있으나 builder가 범위 밖으로 제외했고 본문에 없음 | https://docs.aws.amazon.com/polly/latest/dg/doc-history.html, https://docs.aws.amazon.com/polly/latest/dg/voice-engines-polly.html, https://docs.aws.amazon.com/polly/latest/dg/what-is.html |
| 5.4 Web Functions 행 근거 추가 (이전 L7) | **해소.** 원문 "Your Node.js code listens on a port and handles HTTP requests directly … Lambda provides an HTTPS endpoint". 문서 이력 2026-09-23 "Web Functions deployment and quotas", 2026-10-12 "Lambda Web Functions". citations `lambda-two-primitives` claim에도 Node.js·포트 구절이 들어갔습니다 | 위 Lambda 두 페이지 |
| 2.1·5.2·5.5 리다이렉트 표현 (이전 L3) | **해소.** curl 결과 세 주소 모두 `HTTP/2 301` → `skillbuilder.aws/learn/…`, 최종 200, redirects=1. 본문 ko·en 66·241·270행, citations `classroom-*-live` 3건, deprecations `classroom-pages-moved-to-skillbuilder` detail이 모두 "301로 리다이렉트, 그 페이지가 200"으로 맞습니다 | `curl -sI`, `curl -sL -w` |
| 1장 R7 삭제 | ko·en 25행의 "이 문서도 짧습니다"가 없습니다 | — |
| 4.5(ko·en:199) 사이트 제목 | ko 제목 두 개가 `navigationTree.js` `title.ko`(접두 "모듈 11:", "모듈 12:" 제외)와 같고, en 두 개도 `title.en`과 같습니다. M11·M12 문서 H1과도 같습니다 | `webapp/src/data/navigationTree.js` 151–170행 |
| citations 7개 항목 | `polly-voice-engines` recheck_note, `lambda-two-primitives` claim, `cloudformation-what-is`(corrects_courseware 삭제, recheck_note 추가), `classroom-*-live` 3건, `lambda-doc-history` claim이 본문과 맞습니다. `lambda-doc-history`의 "두 항목이 있다"는 문서 이력과 맞습니다(Web Functions 관련 항목은 그 밖에도 있으나 "배포·할당량"과 "기능 문서" 두 항목을 고른 서술이라 문제 없음) | `pipeline/facts/citations/M01.json` |
| L4 지원 종료 | M01 `ended` 0건. 변동 없음 | `deprecations/M01.yaml` |
| L6 ko·en | 바뀐 줄의 숫자·날짜·서비스 이름·부정 긍정이 두 로케일에서 같습니다 | — |
| 나머지 3.3 출처 (S3, DynamoDB, IAM, STS, Cognito, API Gateway, CloudWatch, SAM, CLI) | 다시 읽었고 3.3 행 서술과 일치합니다. 이번 diff로 바뀐 행은 아닙니다 | 각 페이지 |
| tier2 4개 | CPE 블로그(13개 모듈, AI·ML·데이터 분석, 콘솔 시연, Cloud in Real Life, Coursera·edX, 게시 2025-06-24), TE 블로그(1일 강의실, 실습 6개, 4시간 디지털, 게시 2021-06-23), 몰입형 학습(200개 이상 Builder Labs, Learning Assistant, Lab Maker·SimuLearn·Jam·Microcredentials), 무료 학습 계획 블로그(실습 10개, 200 Builder Labs·200 SimuLearn·17 Jam Journey) 모두 일치 | 각 페이지 |

## 7. 사용자 판단이 필요한 것

| # | 주제 | builder가 한 것 | 문서 근거로 다시 본 결과 | verifier 의견 |
|---|---|---|---|---|
| (a) | CloudFormation 표기(C3) | deprecations에 등재하지 않고 5.2 표에서 `AWS CloudFormation 표기` 행을 지움. 3.3 행의 "문서 본문 표기는 접두사 없는 `CloudFormation`"은 남김 | Welcome 페이지(https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)는 제목·본문에 `CloudFormation`을 쓰지만, 같은 페이지 Related information은 "the **AWS CloudFormation** product page", "**AWS CloudFormation** pricing"이라고 씁니다. 제품 페이지(https://aws.amazon.com/cloudformation/)도 "check CloudFormation and AWS CDK deployments"와 "the **AWS CloudFormation** Registry"를 함께 씁니다. AWS SAM 문서도 접두사 없이 씁니다. 즉 AWS 자신이 두 표기를 함께 쓰고, 교재의 `AWS CloudFormation`이 틀렸거나 바뀌었다는 근거는 없습니다. `incorrect`로 등재된 `Amazon APIGateway`(공백 누락)·`AWS IAM`(문서 약어와 다름)과는 성격이 다릅니다 | **builder 판단에 동의합니다(삭제 유지, 등재하지 않음).** `changed`로 등재하면 "교재 이후 표기가 바뀌었다"는, 문서가 받쳐 주지 않는 주장이 됩니다. 남은 선택은 3.3 행의 구절을 둘지 뺄지뿐이고(5장 참고 R7), 어느 쪽이든 차단 사유는 아닙니다. 등재하지 않으므로 M16·README 집계에도 영향이 없습니다 |
| (b) | 5.4 Polly 행 문구 | 행을 남기고 "교재 작성 시점과의 선후는 확인하지 못해 날짜만 적습니다"를 넣음. 절 제목은 앵커라 그대로 | 절 제목 `교재 이후 추가된 항목`과 행 문구가 서로 맞지 않습니다. 거짓 사실은 없고 날짜는 문서 이력과 맞습니다. 같은 엔진·날짜가 5.2 `음성 모드` 행에 있어 이 행을 빼도 잃는 사실은 Newscaster 문장 하나입니다 | **권고 1건으로 올렸습니다.** 제안은 5.4에서 이 행을 빼고 Newscaster 문장을 5.2 `음성 모드` 행으로 옮기는 것입니다. 앵커·절 제목은 바꾸지 않아도 되고, en도 같은 행만 빼면 됩니다. 행을 유지하는 것도 사실 오류는 아니므로 사용자가 정하시면 됩니다 |

## 8. 검증 불가 목록

| 출처 | 사유 |
|---|---|
| `aws.amazon.com/training/classroom/` 세 페이지의 본문 | Skill Builder로 리다이렉트된 뒤 클라이언트 렌더링이라 본문을 읽지 못함. 본문 5.5도 그렇게 적고 있음 |
| AWS SAM 문서 이력(`serverless-application-model/latest/developerguide/document-history.html`) | MCP가 개발자 가이드 첫 페이지로 넘겨 "no readable content"로 응답. 아래 판단 보류 항목의 날짜를 확인하지 못함 |

## 9. 판단 보류 목록

| 항목 | 이유 |
|---|---|
| 5.4의 날짜 없는 다른 행(ko·en:257 CloudWatch Application Signals, 260 AWS SAM 커넥터·`sam sync`, 261 Builder Labs Learning Assistant) | 권고 (b)와 같은 구조의 문제가 있을 수 있습니다. 이 행들은 날짜 없이 `교재 이후 추가된 항목`에 들어 있고, 교재 날짜와의 선후를 확인한 근거가 citations에 없습니다. 이번 diff로 바뀐 행이 아니고 SAM 문서 이력을 읽지 못해 판정을 보류합니다. 다음 재검증이나 M16 재집계 때 fact-check 모드 2의 "도입 시점은 그 시점의 발표나 릴리스 노트로 확인" 규칙으로 다시 볼 대상입니다 |
| ko·en:99 "강의 당시"의 R6 해당 여부 | 5장 참고에 적은 이유로 R6가 아니라고 판단했습니다. 사용자가 R6를 "강의·교재를 시점으로 언급하는 모든 본문 문장"까지 넓히기로 하면 이 줄과 en:119 헤딩, M12:75가 같은 대상이 됩니다 |
