# M13 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상·범위·기준

| 항목 | 값 |
|---|---|
| 대상 | M13 애플리케이션 배포. ko `webapp/public/content/M13-DevOps_Summary.md`(2,535줄), en `webapp/public/content/en/M13-DevOps_Summary.md`(2,546줄), `pipeline/facts/citations/M13.json`(54건), `pipeline/facts/deprecations/M13.yaml`(14건) |
| 범위 | `바뀐 절만`. `git diff dbb9ac3..968950c` 에 나온 절: 표기 설명, 1.1, 1.2, 2.1, 2.3, 2.5, 3.1, 3.2, 3.4, 4.3~4.5, 5.1~5.3, 7.1, 8.2~8.4, 8.6, 8.8, 8.9, 9.2, 9.4~9.6, 10.3, 10.6, 10.7, 11.1~11.5, citations·deprecations. 이 절들이 인용한 출처 전부 |
| 기준 커밋 | `968950c`(builder 수정 1차). 검증 시점 HEAD 는 `84d3b37` 이고 M13 파일 네 개는 `968950c` 뒤로 바뀌지 않았다(`git log -1 -- <파일>` = `968950c`) |
| 입력 | 이전 보고서 `.agents/reviews/verify/20261222-1039-M13/report.md`(FAIL, 차단 3·권고 22), builder 보고서 `.agents/tasks/builder/20261222-1215-M13-fix-round1.md`(처리표는 참고만 하고 항목마다 파일을 직접 확인함) |
| 다시 읽은 출처 | 바뀐 절이 인용한 고유 URL **48개 전부**. 읽은 방법은 아래와 같다 |
| 중간 산출물 | `_workspace/m13-recheck1/` (diff, 기계 검사 로그, 바뀐 절 URL 목록 `11_urls_changed.txt`, 출처 메모 `20_sources_notes.md`, 문구 대조 결과 `21_phrase_check.json`, ko·en 숫자 대조 `30_num_diff.txt`) |

출처를 읽은 방법:

| 방법 | 수 | 대상 |
|---|---|---|
| AWS Documentation MCP(`read_documentation`·`read_sections`·`search_table`) | 20 | 새 근거 5건(백서 IaC, `concepts-devops-example`, `action-reference-CodeDeploy`, `using-sam-cli-local`, `remote-test-event`)과 CodePipeline `welcome`, `install-sam-cli`, `runtime-support-policy`, `sam-resource-function`, `prerequisites`, `sam-specification-template-anatomy`, `…-globals`, `configuring-alias-routing`, `concepts-continuous-delivery-integration`, SAM CLI 명령 참조, `automating-updates-to-serverless-apps`, CodeDeploy `deployment-configurations`·`welcome`, `using-sam-cli-deploy`, `using-sam-cli-local-invoke` |
| `web_fetch` (tier2) | 1 | `aws.amazon.com/devops/what-is-devops/` (3,578바이트. Cultural Philosophy, Practices Explained 두 절만 내려옴) |
| HTML 원문을 `curl` 로 받아 문구 대조 | 27 | 바뀐 내용이 삭제·참조 변경뿐인 절이나 11.4 기존 행이 인용한 tier1 페이지(`sam build`·`sam deploy`·`sam init`·`sam package`·`sam validate`·`sam list`·`sam delete`, `using-sam-cli-sync`, `doc-history`, 변경 세트, CloudFormation `Welcome`, CodeBuild `welcome`, `what-is-sam`, `what-is-sam-overview`, Serverless Application Repository, 정책 템플릿, API 액세스 제어 두 쪽, REST API JWT, `generate-event`, `lambda-runtimes`, Connector, CodeDeploy `primary-components`, 리소스 목록, `AmazonDynamoDBReadOnlyAccess`, API Gateway 리소스 정책, `SimpleTable`). 검사한 문구와 결과는 `21_phrase_check.json`. MCP 가 아닌 경로라 따로 밝혀 둔다 |

## 2. 판정

**PASS (차단 0)** · 권고 3 · 참고 9 · 판단 보류 1

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M13-DevOps_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0, 링크 검사 포함) |
| `python3 pipeline/check_parity.py M13-DevOps_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 28건(종료 코드 1). 모두 M16 2.1 표(M02~M13, ko·en)와 README 수치다. M13 몫은 M16 2.1 표 M13 행: 문서 (40, 26, 10, 2, 2) / deprecations (14, 10, 2, 0, 2). 이미 정해진 결정에 따라 `참고`로 둔다(메모 M13-5) |

절별 ko·en 숫자 대조(`30_num_diff.txt`)에서 나온 차이는 한국어 날짜의 월 숫자("10월")와 en 의 월 이름·숫자 단어 표기뿐이었다. 수치·날짜 불일치(L6)는 없다.

## 4. 이전 지적 처리 확인 (항목마다 파일을 직접 확인)

### 4.1 차단 3건

| # | 이전 지적 | 판정 | 확인한 내용 |
|---|---|---|---|
| 차단 1 | 11.4 `AWS::Serverless::Function` 행 "`Runtime` 도 무시" | **해소** | ko 2493·en 2504 행: "`ImageUri` 만 적용되고 `CodeUri` · `InlineCode` 는 무시. `Runtime` 은 `PackageType` 이 `Zip` 일 때만 필요". 문서 원문 "If this property is set to Image, then only ImageUri applies, and both CodeUri and InlineCode are ignored", Runtime "only required if the PackageType property is set to Zip" 과 일치. 5.6절과 모순 없음 |
| 차단 2 | 11.5 IAM 권한 행 "IAM 액세스 키 페어" | **해소** | ko 2518·en 2529 행: "AWS 계정 · IAM 자격 증명 · AWS CLI … 액세스 키는 `aws configure` 방식에서 쓰고 콘솔 로그인에서는 필요하지 않습니다". 사전 요구 사항 페이지("you don't need an access key", "To configure credentials with an IAM user access key, store it in a profile with the aws configure command")와 8.1절에 맞다 |
| 차단 3 | 3.2 CodePipeline 예시를 CodeDeploy 오케스트레이션 근거로 씀 | **해소** | ko 280·en 280 행이 예시의 범위("CodeBuild의 빌드·테스트 작업과 배포 작업을 한 흐름으로 묶는 예", "배포 작업이 어떤 서비스를 쓰는지는 밝히지 않습니다")로 줄었다. CodeDeploy 문장은 새 출처 `action-reference-CodeDeploy.html`(Category `Deploy`, Owner `AWS`, Provider `CodeDeploy`, Version `1`)로 뒷받침된다. 출처 줄에 `concepts-devops-example.html` 과 action reference 가 붙었고 3.4 출처 줄도 예시 페이지로 바뀌었다. citations 는 정의(`codepipeline-what-is`)·예시(`codepipeline-devops-pipeline-example`)·배포 작업(`codepipeline-codedeploy-deploy-action`) 셋으로 나뉘었고 claim 이 각 페이지와 맞다 |

### 4.2 권고 22건

| # | 이전 지적 | 판정 | 확인한 내용 |
|---|---|---|---|
| 1 | `Globals` 교정 틀(U1-A) | 해소 | 1.1 `Globals` 행 삭제("여덟 가지", 표 8행), 5.3 "`Globals` 에는 리소스 속성의 공통값을 적습니다", 11.4 "공통 속성 상속 규칙의 세부를 알아야 정확히 쓸 수 있어서". 1.1 제목은 앵커 보존을 위해 그대로 두었고 제안의 대안 중 하나(행 삭제)를 택했으므로 해소로 본다 |
| 2 | 10.3 Canary "일치" ↔ 11.5 "판별 못함" | 해소 | ko 2203 "정의는 일치 … '2 증분씩'이라는 표현은 11.5절" |
| 3 | 내부 `incorrect` 4건 기준(U2-A) | 해소 | YAML 에서 4건 삭제(14건 = incorrect 10·changed 2·ended 2). N.5 에 3행 추가(2533~2535), `objective4` 내용은 N.4 `AutoPublishAlias` 행 "왜 더했는가"에 합쳐짐(ko 2470·en 2481). 사실 누락 없음 |
| 4 | N장 참조가 본문에 없는 내용을 가리킴 | 해소 | 터미널 예시 행 "이 예시는 본문에 싣지 않았습니다", 3·4단계 행은 N.5 로 옮김, 11.3 python3.9 행 "그 예시를 싣지 않았습니다. `--runtime` 허용 값 목록에는 이 값이 있습니다(8.4절)" |
| 5 | Delete 이벤트 행 `listFunction` | 해소 | "list 함수(`listFunction`)의 이벤트 이름 `listNotes` 와 같음" |
| 6 | 8.2 Windows 누락 | 해소 | "Windows Installer(MSI) 파일(64비트)". 설치 페이지 Windows 절과 일치 |
| 7 | 8.4 폐기 런타임 범위 | 해소 | "Python 계열 값 가운데 … 다른 계열에도 폐기된 값이 있으므로(예: `dotnet8` · `nodejs20.x`)". 폐기 표 dotnet8 2026-11-10, nodejs20.x 2026-04-30 확인 |
| 8 | 11.3 도입 "차단일까지 만들고 업데이트" | 해소 | "폐기 뒤에는 Lambda 콘솔에서 … 할 수 없고 AWS CLI · AWS SAM · CloudFormation 으로는 표에 적힌 차단일까지". 타임라인 표 Deprecation 행과 일치 |
| 9 | citations `codepipeline-what-is` url·claim | 해소 | 차단 3 참조 |
| 10 | 8.3·8.6 명령 설명 근거 | 해소 | `using-sam-cli-local.html`(start-api "Run your Lambda functions using a local HTTP server", start-lambda "… for use with the AWS CLI or SDKs")과 `remote-test-event`("shareable test events in the Amazon EventBridge schema registry")를 출처 줄과 citations 에 더함 |
| 11 | 5.1 "딱 세 가지" | 해소 | "주요 차이는 세 가지" / "The primary differences … are these three" |
| 12 | 10.6 "반드시 걸리는" | 해소 | "첫 점진적 배포에는 제약이 있습니다" (en 과 같음) |
| 13 | 2.5 "일곱 번째 방식"·정의 범위 | 해소 | "언급", 표 머리글 "페이지에서 확인한 범위", "위 표의 정의 문장은 이 페이지에서 확인한 것이 아닙니다". 다시 받은 페이지도 3,578바이트로 정의 문장이 없다. 부작용은 권고 A3 |
| 14 | 🔄 표기 규칙 | 해소 | 2.3 지속적 배포 행 🔄 제거, 2.5 🆕 |
| 15 | 약어 표기 | 해소 | 표기 설명에 "문서가 쓰는 `CI/CD` 표현은 그대로" 예외. 본문의 `CI/CD` 7곳은 모두 SAM 문서 원문 표현(`what-is-sam` "CI/CD for serverless", `using-sam-cli-sync` "(CI/CD) pipeline", 문서 이력 "CI/CD pipelines")이거나 N장이다 |
| 16 | 1.2 DevOps 행·IaC 정의 근거 | 해소(제안과 다른 방법) | DevOps 를 도입·11.4 목록에서 뺐다. 정의는 `What is DevOps?` 대신 백서 `Infrastructure as code` 로 바꿨다. 백서 원문 "applying the same rigor of application code development to infrastructure provisioning. All configurations should be defined in a declarative way and stored in a source control system"과 1.2·3.1 문장이 맞는다. `What is DevOps?` 가 실제로 정의를 싣지 않는다는 builder 판단도 다시 받은 본문으로 맞다. 부작용은 권고 A3 |
| 17 | 10.7 ↔ M09 6.20 중복 | 해소 | 10.7 이 도입 문장·제약 표·"모듈 9의 6.20절" 참조로 줄었다. M09 ko 1425·en 1425 행 `6.20 가중치 별칭과 카나리 배포` 가 CLI 예시(1439~1452)와 호출 버전 확인(1435)을 담고 있어 참조가 맞다. 부작용은 권고 A1·A2 |
| 18 | 문서 안 반복 | 해소 | 9.6 되풀이 문장, 9.5 끝 표, 10.7 끝 표, 4.4 의 3.3 중복 5행, 9.2 끝 문단(9.4 모범 사례 참조로 바뀜, 9.4 표에 그 문장이 있음), 2.1 끝 문단 삭제 확인. 9.1 "여전히 유효" 는 한 번만 남음 |
| 19 | URL 생존·일치 판정 메타 서술 | 해소 | 5.1·7.1·10.2 의 URL 생존 문장·표, 4.3 다이어그램 행, 7.1 "정확히 일치", "짚어 둘" 표현이 모두 사라졌다(grep 0건). 근거는 citations `courseware-url-*` 에 남아 있다 |
| 20 | 설명 없는 행·긴 목록 | 해소(8.4 옵션 표는 사유를 적고 유지) | 8.3·8.6·8.9 의 "—" 행은 "이 모듈에서 다루지 않는 명령" 한 행으로 합쳐 명령 이름 여섯 개를 모두 남겼으므로 23개 셈과 정보가 유지된다(8.3 표 17행 + 합친 행 6개 = 23). 5.3 `Api` 속성은 "22개"와 대표 4개, 출처 문서 안내로 줄었고 N.4 행도 22개를 유지한다. 8.4 옵션 표는 옵션마다 설명이 있는 표라 유지한다는 사유가 builder 보고서에 있다. 규칙상 "고치지 않는 이유를 적는다"를 충족하고, 표를 남긴 것이라 잃은 정보는 없다 |
| 21 | en 1.1 "original course material" | 해소 | "the comparison of what changed is in [Section 11]" |
| 22 | en 에만 있는 구절 | 해소 | en 11.1 "found in M12", en 11.5 "knowledge check question 5" 구절 삭제 확인 |

## 5. 새 발견

### 5.1 차단

없음.

### 5.2 권고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| A1 | 권고 | C7 | ko 2416 / en 2427 (10.8 표 "Lambda 별칭" 행) | "가중치 별칭으로 소량 트래픽만 노출하고 **빠르게 롤백** \| [10.7절]" | 권고 17 처리로 10.7 에서 "소량의 트래픽으로 새 버전을 테스트하고 필요하면 빠르게 롤백" 행이 빠졌다(ko 2387~2403). 사실은 [Implement Lambda canary deployments using a weighted alias](https://docs.aws.amazon.com/lambda/latest/dg/configuring-alias-routing.html) "test new versions of your functions with a small percentage of traffic and quickly roll back if necessary" 로 맞지만, 10.8 이 가리키는 10.7 본문에는 더 이상 이 서술이 없다 | 10.7 도입 문단에 "소량의 트래픽으로 새 버전을 시험하고 필요하면 빠르게 롤백할 수 있습니다" 한 문장을 되살리거나(출처 줄은 이미 있음), 10.8 행의 참조를 "10.7절 · 모듈 9 6.20절"로 바꾼다(ko·en) |
| A2 | 권고 | C7·L7 | ko 2485 / en 2496 (11.4 "Lambda 별칭 가중치 라우팅의 제약" 행) | "호출된 버전은 `START` 로그의 `Version` · `x-amz-executed-version` 헤더 · `ExecutedVersion` 차원으로 확인" | 11.4 는 "이 자료에서 더한 점"인데 호출 버전 확인 방법은 권고 17 처리로 M13 본문에서 빠져 모듈 9 6.20절로 넘어갔다(ko 2389 "호출된 버전을 확인하는 방법은 모듈 9의 6.20절"). 문서 서술 자체는 같은 페이지 "Determining which version was invoked" 절과 맞다 | 행의 마지막 문장을 지우거나 "호출된 버전 확인 방법은 모듈 9 6.20절"로 바꾼다(ko·en) |
| A3 | 권고 | L3·C8(경미) | ko 230, 2515 / en 230, 2526 (2.5 두 번째 표 코드형 인프라 행, 11.5 "DevOps 방식 여섯 개의 정의 문장" 행), 관련 ko·en 217 | "정의는 [3.1절]에서 별도 페이지로 확인했습니다" / "코드형 인프라의 정의는 DevOps 백서 페이지로 확인했습니다" | 2.5 첫 표 4번 행(ko 217)의 정의 문장은 "버전 제어나 지속적 통합 같은 코드·소프트웨어 개발 기법 … 클라우드의 API 기반 모델"이다. 3.1·1.2 가 새로 인용한 [Infrastructure as code](https://docs.aws.amazon.com/whitepapers/latest/introduction-devops-aws/infrastructure-as-code.html) 는 "same rigor of application code development … declarative … source control system"만 말하고 지속적 통합이나 API 기반 모델은 말하지 않는다. 두 문장이 "확인했습니다"로 끝나서 4번 행의 정의까지 확인된 것으로 읽힌다 | 2.5 행을 "확인. 이 페이지는 코드형 인프라를 인프라 자동화 방식으로 언급합니다. 위 표 4번의 정의 문장은 확인하지 못했고, 백서의 정의는 [3.1절]에 있습니다"로, 11.5 행 끝 문장을 "코드형 인프라는 DevOps 백서의 정의를 3.1절에 따로 실었고, 위 표 4번의 문장과 표현이 다릅니다"로 고친다(ko·en) |

### 5.3 참고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| N1 | 참고 | C2 | README, M16 2.1 표 | check_consistency 28건, M13 행 문서 (40,26,10,2,2) / deprecations (14,10,2,0,2) | `pipeline/check_consistency.py` 출력 | M16 재집계 때 처리. 메모 M13-5 에 이미 있음 |
| N2 | 참고 | L1(표현) | ko 1486(8.7, 범위 밖 절), 2501(11.4 경고 행) / en 1491, 2512 | "신뢰할 수 없는 코드에 SAM CLI의 로컬 호출 기능을 쓰지 않도록 권고하고, 완전한 격리가 필요하면 Lambda 서비스에서 직접 실행" | [Introduction to testing with sam local invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-invoke.html) 의 현재 Important 문구는 "`sam local invoke` runs function code with access to your local environment. Invoke code from an unknown source in the Lambda service, which isolates it from your machine." 뜻은 같지만 "untrusted"·"complete isolation" 표현은 지금 페이지에 없다. citations `sam-local-invoke-docker` claim 도 옛 표현이다 | 다음 재검증이나 윤문 때 "출처를 모르는 코드는 로컬이 아니라 Lambda 서비스에서 호출하라(로컬 환경에 접근하므로)"로 문서 표현에 맞추고 claim 도 갱신 |
| N3 | 참고 | L7 | citations `sam-local-command-intro` | claim 끝 문장 "start-lambda 소개 페이지는 … 로컬 엔드포인트를 시작하고" | url 은 `using-sam-cli-local.html` 하나인데 claim 이 `using-sam-cli-local-start-lambda.html` 내용을 함께 담는다(section 에 적혀 있기는 함) | 필요하면 start-lambda 소개 페이지를 별도 항목으로 나눈다 |
| N4 | 참고 | C7 | ko 2535 / en 2546 (11.5 "사전 요구 사항의 단계 셈법" 행) | "도커가 실제로 필요한 시점은 로컬 테스트와 컨테이너 빌드입니다 ([8.1절])" | 8.1 은 로컬 테스트만 다루고 컨테이너 빌드(`--use-container`)는 9.2 에 있다 | 참조를 "[8.1절] · [9.2절]"로 |
| N5 | 참고 | R3 | ko 1323·1336 / en 대응 줄 (8.4) | 교정 표 1행 "`--runtime` 허용 값 목록에는 `python3.8` · `python3.9` · `python3.10` 이 있지만 이 셋은 … 지원이 종료된 런타임" 과 허용 값 표 아래 문장 | 같은 절에서 같은 사실을 두 번 쓴다(아래 문장은 권고 7 로 새로 쓴 것) | 교정 표 1행은 "`python3.8` 지원 종료([11.3절])"로 줄여도 된다 |
| N6 | 참고 | L7 | ko 2488 / en 2499 (11.4 "컴퓨팅 플랫폼 세 개" 행) | "영역 구성은 EC2 현재 위치 배포 전용" | 인용한 `primary-components.html` 에는 영역 구성(zonal) 서술이 없다. 10.2 가 인용한 `deployment-configurations-create.html` 쪽 내용이다(기존 행, 이번 수정과 무관) | 근거 칸에 `Create a deployment configuration with CodeDeploy` 를 더한다 |
| N7 | 참고 | L7 | ko 2203 / en 2213 (10.3 Canary 행) | "문서는 Canary를 트래픽이 두 번의 증분으로 이동(shifted in two increments)" | 10.3 의 출처 `deployment-configurations.html` 에는 이 문구가 없고 `primary-components.html`("Canary: Traffic is shifted in two increments")과 SAM 점진적 배포 페이지에 있다(기존 서술, 이번 수정은 판정 문구만 바꿈) | 10.3 출처 줄에 SAM 점진적 배포 페이지나 `primary-components` 를 더한다 |
| N8 | 참고 | 표기 | ko·en 208 (2.5 제목) | `### 2.5 DevOps 방식 🆕` | 표기 설명의 🆕 는 "원본 강사용 덱에 없는 내용"인데 2.5 의 본체(여섯 방식 표)는 교재 내용이고 새 내용은 구성 관리 한 문장이다. 게이트(출처 있음)는 통과한다. 제목을 바꾸면 앵커가 바뀌므로 지금 고칠 일은 아니다 | 윤문·다음 재검증 때 전 모듈 기준과 함께 판단 |
| N9 | 참고 | 문체 | en 99 (1.2 도입), en 2445 (11.1 도입) | "Terms that first appear in this module — continuous integration, … — are defined here", "internal inconsistencies — places where …" | 본문 em dash. M13 은 아직 윤문 전이라 문체 단계(절차 5)는 하지 않았고 눈에 띈 것만 적는다 | 영어 윤문 단계에서 처리 |

이전 보고서의 참고 2~9(9.4 Region 예시, `--template-file` 기본값 출처, 9.3 제목, 11.4 경고 명령 수, ASCII 흐름도, 1.1 "표에 오른" 표현, 도커·Finch, `--use-container` "하나뿐")는 이번 수정 대상이 아니었고 상태가 그대로다. 9.1 ASCII 흐름도 두 개는 다이어그램 묶음 D4 몫이다.

## 6. 검증 불가 · 판단 보류

### 검증 불가

없다. 48개 URL 을 모두 읽었다. `What is DevOps?` 는 `web_fetch` 결과가 3,578바이트(Cultural Philosophy, Practices Explained 두 절, "Here is an overview of important DevOps practices." 에서 끝남)였고, 2.4·2.5·11.5 의 "가져온 본문에 이점 절·정의 문장이 없다"는 서술과 맞는다. 백서 목차 페이지(`introduction-devops-aws.html`)는 MCP 가 읽지 못했지만 인용 대상이 아니고, 인용한 `infrastructure-as-code.html` 은 읽었으며 보관(archived) 배너가 없다.

### 판단 보류

| # | 코드 | 파일:줄 | 인용 | 보류 이유 |
|---|---|---|---|---|
| H1 | R6 | ko 699 / en 701 (5.5 교정 표 5번) | "원문이 생략 부호로 끊겨 있습니다" / "The original is cut off with an ellipsis" | 이전 보고서 H1 과 같다. 5.5 는 이번에 바뀐 절이 아니라 다시 판단하지 않았다 |

## 7. 특히 볼 것에 대한 답

| 항목 | 결과 |
|---|---|
| 3.2 CodePipeline·CodeDeploy 문단 | 해소. 예시 범위와 CodeDeploy 배포 작업 공급자 사실을 나눠 썼고 각각 실제로 읽은 페이지가 뒷받침한다. "한 파이프라인에 CodeBuild 작업과 CodeDeploy 배포 작업을 함께 구성할 수 있습니다"는 두 페이지를 합친 추론이지만 각 전제가 문서에 있어 과장으로 보지 않았다. action reference 가 EC2 배포 플랫폼용이라는 점은 본문이 Lambda 를 말하지 않으므로 문제없다 |
| 1.2·3.1 코드형 인프라 정의 교체(백서) | L1·L7 통과. 백서 원문과 citations `devops-whitepaper-iac` claim(CloudFormation·AWS SAM·AWS CDK 등 서비스 목록 포함)이 일치한다. 2.5 표 4번 정의와의 관계가 모호한 점만 권고 A3 |
| 2.5 범위 표시 | "언급", "페이지에서 확인한 범위", 정의 문장 미확인 문장이 다시 받은 페이지 본문과 맞다. 구성 관리 "help to keep computing resources elastic" 일치 |
| 11.1·N.4·N.5 이동(U2-A) | 11.1 10행(외부 4 + 내부 6, 도입 문장 "나머지 여섯 항목"과 맞음), N.5 신규 3행, N.4 `AutoPublishAlias` 행 병합 확인. YAML 헤더 주석에 이동 기록이 있다 |
| 권고 20(8.4 옵션 표 유지) | 정보 손실 없음. 4.2 표 20번 참조 |
| N장 ↔ deprecations 1:1, 상태-절 | 14건 = 11.1 10행(incorrect 10: transform, use-container, template-file, continuous-delivery, code-folder, event-listNotes, terminal-notation, garbled-note, label-spacing, double-space) · 11.2 2행(changed 2: 설치 사전 요구 사항, `sam package`) · 11.3 2행(ended 2: python3.8, python3.9). 양방향 1:1, 상태-절 대응 맞음(C3 통과). YAML 파싱 정상 |
| `ended` 2건 지원 종료 표시(L4) | 바뀐 절의 등장 위치(1.1, 8.4 교정 표·허용 값 표·아래 문장, 9.2 문서 예시 앞, 11.1, 11.3) 모두 지원 종료 표시와 대체(`python3.12`)가 있다. 날짜 2024-10-14 · 2025-12-15, 차단 2027-07-29 · 2027-08-31 은 폐기 표와 일치. L4 통과 |
| 새 근거 5건 | `codepipeline-devops-pipeline-example`, `codepipeline-codedeploy-deploy-action`, `devops-whitepaper-iac`, `sam-local-command-intro`, `sam-remote-test-event` 모두 tier1(`docs.aws.amazon.com`), `fetched_with: mcp`, `verdict: confirmed`, `rechecked_on: 2026-12-22`. 다섯 페이지를 직접 읽어 claim 과 대조했다. `sam-local-command-intro` 의 claim 범위만 참고 N3 |
| ko·en 대응 | 구조 대응 일치, 숫자 차이 없음. 바뀐 문장의 en 대응(3.2, 2.5, 1.2, 8.4, 10.3, 10.7, 11.1~11.5)을 문장 단위로 대조했고 사실 차이는 없다 |
| 검증일(C5) | 표기 설명 2026-12-22, citations·deprecations `verified_on` 2026-12-22, `rechecked_on` 최댓값 2026-12-22 로 맞다 |
| R6 | 11장 앞 본문의 "교재·슬라이드·강사 노트·책에는·원본 자료·덱" 은 11장 앵커 링크와 판단 보류 H1 뿐이다. en 도 같다 |
| 액세스 키 예시 마스킹 | M13 ko·en·citations 에 `AKIA`·`AIDA`·`ASIA` 접두사 문자열 0건. 사전 요구 사항 페이지의 예시 키는 본문에 옮겨지지 않았고 이 보고서에도 인용하지 않았다 |
| 모듈 간 메모 | 메모 M13-5(수치 대체)가 이미 있다. 새 행은 추가하지 않았다 |

## 8. 사용자 판단이 필요한 항목 (메인 에이전트용)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| U4 | 남은 권고 3건(A1~A3) | A. 차단이 없으므로 "자율 진행" 방침대로 run-log 에 "남은 권고"로 기록하고 넘어감 / B. 윤문 단계(묶음 7~12)에서 함께 고침 | B. 세 건 모두 한두 문장 수정이고 사실을 새로 조회할 필요가 없다. 윤문 단계에서 M13 을 열 때 같이 고치면 별도 라운드가 필요 없다 |
