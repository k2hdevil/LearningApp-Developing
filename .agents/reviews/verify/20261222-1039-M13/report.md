# M13 검증 보고서 (content-verifier)

## 1. 대상·범위·기준

| 항목 | 값 |
|---|---|
| 대상 | M13 애플리케이션 배포. ko `webapp/public/content/M13-DevOps_Summary.md`(2,606줄), en `webapp/public/content/en/M13-DevOps_Summary.md`(2,617줄), `pipeline/facts/citations/M13.json`(49건), `pipeline/facts/deprecations/M13.yaml`(18건) |
| 범위 | `전체` (ko·en 전체, 절차 1~4. 5번 문체 잔존은 윤문 전이라 생략) |
| 기준 커밋 | `dbb9ac3` (builder 재검증 커밋). 검증 시점 HEAD 는 `b1e85bf` 이고 M13 파일은 `dbb9ac3` 이후 바뀌지 않았다 |
| 비교 | `git diff 015ecc7..dbb9ac3`, builder 보고서 `.agents/tasks/builder/20261222-1018-M13-revalidation.md` |
| 다시 읽은 출처 | 본문·citations 의 고유 URL **45개 전부**(tier1 44개는 AWS Documentation MCP, tier2 1개 `aws.amazon.com/devops/what-is-devops/` 는 `web_fetch`). 판정을 위해 추가로 읽은 tier1 페이지 5개(`concepts-devops-example.html`, `sam-cli-command-reference-sam-local-start-api.html`, `…-sam-local-start-lambda.html`, `…-remote-test-event.html`, CodeCommit `welcome.html`). 옛 주소 2개(`serverless-sam-cli-install.html`, `accelerate.html`)는 `curl` 로 301 뒤 200 을 확인 |
| 중간 산출물 | `_workspace/m13-verify/` (기계 검사 로그, 절별 ko·en 숫자 대조, 절별 메모) |

## 2. 판정

**FAIL (차단 3)** · 권고 22 · 참고 9 · 판단 보류 2

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M13-DevOps_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M13-DevOps_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 28건. 모두 M16 2.1 표(M02~M13, ko·en)와 README 수치다. M13 몫은 M16 2.1 표 M13 행: 문서 (40, 26, 10, 2, 2) / deprecations (18, 14, 2, 0, 2). 지시에 따라 `참고`로 둔다(메모 M13-2 에 이미 있음) |

절별 ko·en 숫자 대조(`_workspace/m13-verify/04_num_diff.txt`)에서 나온 차이는 en 이 숫자를 영어 단어로 쓴 경우뿐이었다. 수치·날짜 불일치(L6)는 없다.

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1·C8 | ko 2567 / en 2578 (11.4 `AWS::Serverless::Function` 의 기본값 행) | "`PackageType: Image` 면 **`ImageUri` 만 적용**되고 `Runtime` · `CodeUri` · `InlineCode` 는 무시" | [AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) `PackageType` 주: "If this property is set to `Image`, then only `ImageUri` applies, and both `CodeUri` and `InlineCode` are ignored." `Runtime`: "only required if the `PackageType` property is set to `Zip`". citation `sam-runtime-any-lambda-runtime` 의 partial 판정이 5.6절 표에는 반영됐지만 이 행에는 안 됐다. 같은 문서 5.6절과 모순 | "`PackageType: Image` 면 `ImageUri` 만 적용되고 `CodeUri` · `InlineCode` 는 무시됩니다. `Runtime` 은 `PackageType` 이 `Zip` 일 때만 필요합니다"로 5.6절과 같게 고친다(en 동일) |
| 차단 | L1·C8 | ko 2592 / en 2603 (11.5 "SAM CLI에 필요한 최소 IAM 권한 목록" 행) | "사전 요구 사항이 **"IAM 자격 증명과 IAM 액세스 키 페어"** 라는 것까지만 확인했습니다" | [AWS SAM prerequisites](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/prerequisites.html): "An AWS account and AWS Identity and Access Management (IAM) credentials." / "The AWS Command Line Interface (AWS CLI) to configure AWS credentials." 콘솔 로그인은 "you don't need an access key". citation `sam-cli-prerequisites` partial 판정이 8.1·11.2절에는 반영됐지만 이 행은 옛 서술 그대로이고 8.1절("액세스 키는 `aws configure` 방식에서 쓰고 콘솔 로그인에서는 필요하지 않습니다")과 모순 | "사전 요구 사항이 AWS 계정·IAM 자격 증명·AWS CLI 라는 것까지만 확인했습니다(액세스 키는 `aws configure` 방식에서만 씀)"로 고친다(en 동일) |
| 차단 | L1 | ko 279 / en 279 (3.2절 CodePipeline 예시 문단) | "CodePipeline 문서의 `DevOps pipeline example` 은 이 세 서비스가 실제로 어떻게 맞물리는지 보여 줍니다. **AWS CodePipeline이 AWS CodeBuild와 AWS CodeDeploy를 오케스트레이션할 수 있다**는 점의 근거입니다" | 예시는 인용한 [What is AWS CodePipeline?](https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html) 에 없고(목차 링크만 있음) [DevOps pipeline example](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-devops-example.html) 에 있다. 그 예시는 빌드·단위 테스트·통합 테스트를 "a build project created in CodeBuild"로, 배포는 "a deploy action … that deploys the application to a production environment"로만 쓰고 **CodeDeploy 를 언급하지 않는다**. 본문이 예시를 CodeDeploy 오케스트레이션의 근거로 내세운 것은 출처가 말하지 않는 내용이다 | 문장을 "CodePipeline 파이프라인이 CodeBuild 빌드·테스트 작업과 배포 작업을 한 흐름으로 묶는 예입니다"처럼 예시가 말하는 범위로 줄이고 출처 줄에 `concepts-devops-example.html` 을 더한다(ko·en). CodeDeploy 를 배포 작업 공급자로 쓴다고 쓰려면 그 내용을 담은 CodePipeline 문서를 조회해 근거를 새로 만든다. citations `codepipeline-what-is` 의 url·claim 도 함께 고친다(권고 9번 참조) |

### 4.2 권고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| 1 | 권고 | C8 | ko 82, 540, 2557 / en 82, 540, 2568, 그리고 1.1 제목(ko 74) | 1.1 "이 모듈에서 가장 크게 달라진 것" 표의 `Globals` 행 · 5.3 "`Globals` 안에 적는 내용은 변수가 아니라 **리소스 속성의 공통값**입니다" · 11.4 "교재가 `Globals` 를 "전역 변수"로 설명하는데 문서는 …" | deprecations 에서 `globals-described-as-variables` 를 뺐는데(교재 오류로 보지 않음) 본문은 여전히 교재 서술을 고치는 틀로 쓴다. [Globals section](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-template-anatomy-globals.html) 은 Overridable properties 절에서 "override globally declared variables"(환경 변수 맵)라는 표현을 쓰므로 "전역 변수" 표현이 틀렸다는 근거가 약하다 → 삭제 판단 자체는 타당 | 삭제를 유지한다면 5.3의 "변수가 아니라" 문장을 "`Globals` 에는 리소스 속성의 공통값을 적습니다"로, 11.4 "왜 더했는가"를 "공통 속성 상속 규칙의 세부를 알아야 해서"로 중립화하고, 1.1 표에서 `Globals` 행을 빼거나 1.1 도입을 "먼저 짚을 아홉 가지"로 두고 "달라진" 표현을 거둔다. 사용자 판단 U1 |
| 2 | 권고 | C8 | ko 2231 / en 2241 (10.3 표 Canary 행) | "**일치.** 문서는 Canary를 트래픽이 **두 번의 증분으로** 이동 …([11.5절])" | 같은 문서 11.5절은 "'2 증분씩'이 번역 표현인지 의도인지는 문서로 판별하지 못했습니다"라고 쓴다. 문서는 "shifted in two increments"이고 "2 증분씩"(2씩)과 표현이 다르므로 한 표에서는 "일치", 다른 표에서는 "판별 못함"이 된다 | 10.3 Canary 행 판정을 "정의는 일치. '2 증분씩' 표현은 [11.5절] 참조"로 바꾼다(en 동일) |
| 3 | 권고 | C3 (등재 기준 일관성) | deprecations `slide6-label-mismatch`, `slide3-slide32-objective-wording`, `slide19-step-count-mismatch`, `objective4-sam-deployment-strategy-gap` / 11.1 해당 4행 | 레이블 표기 차이, 목표 문구 차이, 단계 셈법 차이, 목표 대비 내용 공백을 `incorrect` 로 유지 | builder 는 같은 부류인 `slide2-module12-title-mismatch`(이름 표기 차이)와 `slide7-slide9-ci-cd-inconsistency`(약어·목록 구성 차이)를 "오류가 아니라 판단"으로 N.5 에, `slide12-validate-command-unnamed`(공백)를 "비어 있는 부분"으로 N.4 에 옮겼다. 남은 4건은 그 기준으로 보면 같은 처리 대상이다. 추출 텍스트 대조 결과 4건의 서술 자체는 정확하다 | 기준을 하나로 맞춘다. 사용자 판단 U2 (의견: 앞의 3건은 N.5, `objective4` 는 N.4 또는 유지 이유를 보고서에 적기) |
| 4 | 권고 | C7 | ko 2514, 2519, 2537 / en 2525, 2530, 2548 | 11.1 "터미널 예시의 표기 오류 네 가지 … ([8.4절])", "본문 3단계 vs 설명 4단계 … ([8.1절])", 11.3 python3.9 행 "`sam build` 출력 예시가 런타임을 이 값으로 표시합니다 … ([8.4절])" | 가리키는 8.4·8.1절 본문에는 `>>`·`_init_.py`·스마트 쿼트·`Tests`, 3단계/4단계 셈법, python3.9 를 표시하는 `sam build` 출력 예시가 없다(예시는 `<버전>` 으로 일반화됨) | 참조를 "(본문에는 싣지 않음)"으로 바꾸거나 빼고, python3.9 행은 [8.4절]의 `--runtime` 허용 값 표를 가리키는 문장으로 고친다 |
| 5 | 권고 | L1 (경미) | ko 2513 / en 2524 (11.1 Delete 이벤트 행 "교재의 서술") | "list 함수의 `listFunction` 이벤트 이름과 같음" | 추출 텍스트(슬라이드 14 306행, 슬라이드 15 334행) 기준 list 함수의 이벤트 이름은 `listNotes` 이고 `listFunction` 은 함수 논리 ID 다 | "list 함수(`listFunction`)의 이벤트 이름 `listNotes` 와 같음" |
| 6 | 권고 | L1 (누락) | ko 1250~1253 / en 1255~1258 (8.2 운영 체제별 설치 표) | 표에 Linux·macOS 두 행만 있음 | [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html) 에 Windows 절("Windows Installer (MSI) files")이 있다 | `Windows` · MSI 설치 관리자(64비트) 행을 더한다(ko·en) |
| 7 | 권고 | L1·L3 | ko 1349 / en 1354 (8.4 `--runtime` 표 아래) | "목록에는 Lambda에서 지원이 종료된 런타임(`python3.8` · `python3.9` · `python3.10`)도 들어 있습니다" | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) Deprecated runtimes 표에 같은 허용 값 중 `dotnet6`(2024-12-20), `dotnet8`(2026-11-10), `nodejs16.x`(2024-06-12), `nodejs18.x`(2025-09-01), `nodejs20.x`(2026-04-30), `ruby3.2`(2026-03-31)도 있다. 문장이 Python 셋만 들어 나머지는 지원 중인 것처럼 읽힌다 | "Python 계열 중에는 …"으로 범위를 좁히거나 폐기된 다른 값도 함께 적는다. 날짜를 적으면 citations `lambda-python38-python39-deprecated` 의 claim 에 추가한다 |
| 8 | 권고 | L1 (경미) | ko 2532 / en 2543 (11.3 도입 문단) | "폐기 뒤에도 표에 적힌 차단일까지는 함수를 만들고 업데이트할 수 있습니다" | 같은 페이지 타임라인 표 Deprecation 행: "You can no longer create or update functions using the deprecated runtime in the Lambda console. You can continue to create and update functions through the AWS CLI, AWS SAM, or CloudFormation." | "폐기 뒤에는 Lambda 콘솔에서는 만들거나 업데이트할 수 없고, AWS CLI·AWS SAM·CloudFormation 으로는 표의 차단일까지 할 수 있습니다" |
| 9 | 권고 | L7 | citations `codepipeline-what-is` (url `codepipeline/latest/userguide/welcome.html`) | claim 에 DevOps 파이프라인 예시 전체를 welcome.html 의 내용으로 기록 | welcome.html 은 정의 한 문단과 목차뿐이고 예시는 `concepts-devops-example.html` 에 있다 | 예시 부분을 `concepts-devops-example.html` 을 url 로 하는 별도 항목으로 나누고, 본문 3.2·3.4절 출처 줄에 그 페이지를 더한다(차단 3번과 함께 처리) |
| 10 | 권고 | L7 | ko 1270~1290, 1450~1461 / en 1275~1295, 1455~1466 (8.3·8.6 표 설명) | `sam local start-api` "로컬 HTTP 서버로 함수 실행", `sam local start-lambda` "AWS CLI·SDK와 함께 쓸 로컬 HTTP 서버", `sam remote test-event` "원격 테스트 이벤트 관리", 8.6 "일치. 문서는 '로컬 HTTP 서버로 Lambda 함수 실행'으로 기술" | 출처 줄의 [command reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-command-reference.html) 는 명령 이름 목록뿐이고 [sam local invoke 소개](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-invoke.html) 에도 이 설명이 없다. citation `sam-local-invoke-docker` claim 이 말하는 "로컬 테스트 명령 소개 페이지"는 citations 에 URL 이 없다. 각 명령 참조 페이지(start-api "runs your AWS Lambda Event Functions locally to test through a local HTTP server host", start-lambda "starts a local endpoint to emulate AWS Lambda", remote test-event "shareable test events in the Amazon EventBridge schema registry")로 사실은 확인됨 | 해당 명령 참조 페이지를 citations 에 기록하고 8.3·8.6 출처 줄에 더한다. `sam remote test-event` 는 "EventBridge 스키마 레지스트리의 공유 테스트 이벤트"로 문서 표현에 맞춘다 |
| 11 | 권고 | L3 | ko 483 / en 483 (5.1) | "SAM 템플릿과 CloudFormation 템플릿의 차이는 딱 세 가지입니다" / "There are exactly three differences" | [AWS SAM template anatomy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-template-anatomy.html): "The primary differences … are the following" | "주요 차이는 세 가지입니다" / "The primary differences are these three" |
| 12 | 권고 | L3·ko/en 차이 | ko 2378 / en 2389 (10.6 첫 문장) | ko "실무에서 반드시 걸리는 제약입니다. … 첫 배포는 두 단계로 해야 합니다" / en "There is a constraint on the first gradual deployment." | [Deploying serverless applications gradually](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/automating-updates-to-serverless-apps.html): "your first deployment should be accomplished in two steps". ko 의 "반드시 걸리는"은 문서에 없는 강조이고 en 에는 없다 | ko 를 en 에 맞춰 "첫 점진적 배포에는 제약이 있습니다"로 고친다 |
| 13 | 권고 | L3 | ko 222, 234 / en 222, 234 (2.5) | "🆕 **구성 관리** — 문서가 제시하는 일곱 번째 방식", 표 "지속적 통합 — 확인" 등 | [What is DevOps?](https://aws.amazon.com/devops/what-is-devops/) 는 "Infrastructure automation practices, like infrastructure as code and configuration management"로 한 문장에 함께 언급할 뿐 방식을 번호로 세지 않는다. 또 페이지는 CI·CD·마이크로서비스 등을 이름으로 언급할 뿐 2.5 첫 표의 정의(예: "중앙 리포지토리에 정기적으로 병합")는 싣지 않는다 | "일곱 번째 방식" 대신 "코드형 인프라와 함께 인프라 자동화 방식으로 언급"으로 쓰고, 두 번째 표 머리글을 "문서에 이름이 나오는가" 정도로 범위를 밝힌다 |
| 14 | 권고 | C8 (표기 규칙) | ko 179, 222 / en 179, 222 | 2.3 지속적 배포 행 "🔄 **이 서술은 확인하지 못했습니다**", 2.5 "🔄 **문서는 여기에 하나를 더 제시합니다**" | 표기 설명(ko 25~28): 🔄 는 "교정한 항목", "외부 문서로 판별할 수 없는 항목은 표기를 붙이지 않고". 확인 못 한 행에 🔄, 더한 내용에 🔄 를 붙여 표기 규칙과 어긋난다 | 2.3 행의 🔄 를 빼고, 2.5 문장은 🆕 로 바꾼다(ko·en) |
| 15 | 권고 | C8 (표기 규칙) | ko 26, 179, 181, 322, 435 / en 동일 줄 | 표기 설명 "약어는 **CI 하나만** 씁니다" ↔ 2.3 표 "지속적 배포(CD)", 3.3·4.4 "서버리스 CI/CD" | 같은 문서 안의 표기 약속과 실제 표기가 다르다 | 2.3 행 머리를 "지속적 배포"로, 3.3·4.4 는 "서버리스용 지속적 통합·지속적 전달"로 쓰거나 표기 설명을 "문서 원문 표현(CI/CD)은 예외"로 고친다 |
| 16 | 권고 | C8·L2 (경미) | ko 100, 2577 / en 100, 2588 (1.2, 11.4 용어 정리 행), ko 106·252 | 1.2 도입 "DevOps · 지속적 통합 · …", 11.4 "DevOps · 지속적 통합 · … 를 공식 문서 정의로 정리" | 1.2 표에 DevOps 행이 없다. 또 1.2·3.1 의 "코드형 인프라" 정의(버전 제어나 지속적 통합 같은 기법)는 `What is DevOps?` 에서 온 것인데 두 절의 출처 줄에 그 페이지가 없다 | DevOps 를 도입·11.4 목록에서 빼거나 1.2 에 근거 있는 정의를 더한다. 1.2·3.1 출처 줄에 `What is DevOps?` 를 더한다 |
| 17 | 권고 | R2 | ko 2415~2473 / en 2426~2484 (10.7) | 가중치 별칭 정의·제약 표·`create-alias`/`update-alias` 예시·호출 버전 확인 표·롤링 배포 네 단계 | M09 6.20 "가중치 별칭과 카나리 배포"(M09 1455~1510행)가 같은 출처로 같은 CLI 예시·제약·확인 방법을 이미 자세히 다룬다 | 10.7 은 "가중치 별칭 라우팅이 점진적 배포의 기반"이라는 문장, 제약 표, 모듈 9 6.20 상호 참조로 줄인다. 약 35줄 감소 |
| 18 | 권고 | R3 | ko 1581·2031, 2462~2469, 426~438, 1738·1866, 1958~1962, 142 / en 대응 줄 | 9.1·9.6 "프로덕션 경로로서 … 여전히" 두 번, 10.7 끝 표("[10.4절]의 … 같은 이야기를 다른 각도에서 서술한 것"), 4.4 표(3.3 시나리오 표와 같은 내용), 9.2 끝 문단과 9.4 모범 사례 "빌드 먼저", 9.5 끝 "2.1절 문제 목록과 맞춰 보면" 표, 2.1 끝 문단 | 같은 사실을 여러 절에서 되풀이하거나 절 끝에서 요약한다 | 9.6 의 되풀이 문장, 10.7 끝 표, 9.5 끝 표를 지우고 4.4 는 3.3 으로 합친다. 약 40줄 감소 |
| 19 | 권고 | R7 | ko 500, 1087, 1112, 2212~2217, 399, 444, 1393, 1515 / en 대응 줄 | "관련 참조 문서 `…html` 은 **현재도 유효하며** 페이지 제목은 …", "관련 참조 URL 두 개는 **모두 현재 유효합니다**"(+표), "여섯 행 전부가 현재 문서와 정확히 일치합니다", 4.3 표 "다이어그램 순서 … 일치", "짚어 둘 가치가 있습니다", "별도로 짚어 둘 만합니다" | 교재 인용 URL 의 생존 점검 기록과 교재와의 일치 판정은 독립 학습자료 독자에게 정보가 없다. 근거는 citations(`courseware-url-*`)에 이미 있다 | URL 생존 문장·표와 "현재 문서와 일치" 문장을 지우거나 N장으로 옮기고, "짚어 둘 만합니다"류는 지운다 |
| 20 | 권고 | R8 | ko 1265~1287 (8.3 표의 설명 "—" 행 6개), 569~576 (5.3 `Api` 지원 속성 22개 표), 1355~1366 (8.4 옵션 표) / en 대응 줄 | `sam local callback` 행의 "—" 등 설명 없는 행, 속성 이름 22개 나열 | 설명 없는 행과 문서를 옮겨 적은 긴 목록은 학습 가치가 낮다 | "—" 행은 지우거나 명령 참조 링크로 대체, `Api` 속성 표는 "22개, 목록은 문서 참조"로 줄인다 |
| 21 | 권고 | R6 경계·ko/en 차이 | en 76 | "the comparison with the original course material is in [Section 11]" | ko 74~76 은 "달라진 내용의 대조는 [11장]에 있습니다"로 교재를 직접 부르지 않는다. en 만 본문에 교재를 언급한다 | en 을 "the comparison of what changed is in [Section 11]"로 ko 에 맞춘다 |
| 22 | 권고 | ko/en 차이 | en 2528, en 2608 | en 11.1 공백 누락 행 "The same kind of run-together text was found in M12", en 11.5 도구 키트 행 "The explanation for knowledge check question 5 in the original material cites …" | ko 2517·2597 에는 이 문장이 없다. en 에만 사실 서술이 더 있다 | ko 를 기준으로 en 에서 두 구절을 지운다(또는 ko 에 같은 내용을 근거와 함께 더한다) |

### 4.3 참고

| # | 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|---|
| 1 | 참고 | C2 | README, M16 2.1 표 | check_consistency 28건(M13 행 문서 (40,26,10,2,2) / deprecations (18,14,2,0,2)) | `pipeline/check_consistency.py` 출력 | M16 재집계 때 처리. 메모 M13-2 에 이미 있음 |
| 2 | 참고 | L1 (예시 변형) | ko 1841 / en 1848 | `AWS Region [us-east-1]:` | [Introduction to deploying with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html) 예시는 `AWS Region [us-west-2]` | 문서 예시를 옮긴 블록이면 문서 값으로 맞춘다 |
| 3 | 참고 | L7 | ko 1822 (9.4 옵션 비교 표), 11.1 `--template-file` 행 / en 대응 줄 | `--template-file` 기본값 `template.yaml` 또는 `template.yml` | [sam deploy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html) 에는 기본값이 없고 [sam build](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html) 에 있다 | 9.4 출처 줄에 sam build 를 더하거나 "sam build 기준"이라고 밝힌다 |
| 4 | 참고 | L5 경계 | ko 1744 / en 1749 (9.3 제목) | "sam package 는 이제 별도 단계가 아니다" | 문서 Note 원문이 "sam deploy now implicitly performs …"라 인용 표현으로 볼 수 있다. 제목을 바꾸면 앵커와 참조 3곳(1.1·4.2·8.3)이 바뀐다 | 윤문 때 판단 |
| 5 | 참고 | L3 | ko 2575 / en 2586 (11.4 경고 행) | 경고가 있는 명령 여덟 개 나열 | `sam local start-api`·`start-lambda` 참조 페이지에도 "Don't use … with untrusted code" 경고가 있다 | "여덟 명령 등"으로 쓰거나 두 명령을 더한다 |
| 6 | 참고 | 그림 | ko 1592~1602 / en 대응 줄 (9.1 `text` 흐름도 두 개) | ASCII 흐름도 | `content-rules` 4장(아키텍처 그림은 이미지) | 다이어그램 변환 묶음 D4 에서 처리 |
| 7 | 참고 | L1 (표현) | ko 88 / en 88 | "`python3.8` 은 2024년 10월 14일, `python3.9` 는 2025년 12월 15일에 Lambda 런타임 폐기(deprecation) 표에 오른" | 두 날짜는 표의 Deprecation date 이며 표에 오른 날짜가 아니다 | "폐기일이 각각 … 인"으로 고친다 |
| 8 | 참고 | 범위 | ko 1216 / en 1221 | "도커는 … **로컬 테스트를 하려면 필요**합니다" | SAM 문서 이력 2025-08-19 "Use Finch instead of Docker to build with --use-container and to test your application locally" | 범위상 추가하지 않아도 된다. 다음 재검증 때 한 줄 고려 |
| 9 | 참고 | C8 (표현) | ko 1657 / en 대응 줄 | "`--use-container` 관련 제약은 **하나뿐**입니다" 뒤 표에 `--use-container` 와 함께만 쓰는 옵션 등 제약이 더 있음 | [sam build](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html) | "명시된 비호환은 하나뿐"으로 범위를 밝힌다 |

## 5. 검증 불가 · 판단 보류

### 검증 불가

없다. 45개 URL 을 모두 읽었다. `What is DevOps?` 는 `web_fetch` 결과가 3.5KB(Cultural Philosophy, Practices Explained 두 절)였고, 본문 2.4절과 11.5절의 "가져온 본문에 이점 절이 없었다"는 서술과 맞는다.

### 판단 보류

| # | 코드 | 파일:줄 | 인용 | 보류 이유 |
|---|---|---|---|---|
| H1 | R6 | ko 710 / en 712 (5.5 교정 표 5번) | "원문이 생략 부호로 끊겨 있습니다" / "The original is cut off with an ellipsis" | "원문"이 교재를 가리키는 대조 문구인지, 바로 위 "문제가 있는 형태" 블록을 가리키는지 문맥상 둘 다 읽힌다. "위 형태가 생략 부호로 끊겨 있습니다"로 바꾸면 해소된다 |
| H2 | R6 | ko 175·898·1208·2229 ("자주 쓰이는 설명" 열), 178·668 "설명되기도 함/합니다", 1644 "설명이 돌기도 합니다", 1613 "흔히 그리는 그림", 595 "자주 보이는 형태" / en 대응 줄 | 교재 서술을 출처 없이 "자주 쓰이는 설명"으로 바꿔 대조하는 열·문장 | 교재 이름을 쓰지 않아 M01 패턴 표의 금지 문구에는 해당하지 않지만, 실질은 본문의 교재 대조다. 이 형식을 허용할지 규칙이 정해지지 않았다(사용자 판단 U3) |

## 6. 특히 볼 것에 대한 답

| 항목 | 결과 |
|---|---|
| deprecations 40→18, 뺀 22건 | 22건 모두 추출 텍스트·문서와 다시 대조했다. 교재 내부 공백·누락(10건)→N.4, 판별 불가(6건)→N.5, 교재에 없던 내용(9건 changed·discouraged)→N.4, `sam-package-as-separate-step` discouraged→changed 는 각 행이 N.4·N.5 에 남아 있어 사실이 빠지지 않았다. `broad-managed-policy-for-function` 삭제도 정책 템플릿 페이지·관리형 정책 페이지에 비권장 표현이 없어 규칙에 맞다. 다만 `Globals` 는 본문이 여전히 교정 틀로 쓰고(권고 1), 남은 내부 `incorrect` 4건은 뺀 항목과 기준이 어긋난다(권고 3). 너무 많이 지운 항목은 찾지 못했다 |
| N장 ↔ deprecations 1:1, 상태-절 | 11.1 14행 = incorrect 14, 11.2 2행 = changed 2, 11.3 2행 = ended 2. 양방향 1:1 이고 상태-절 대응도 맞다(C3 통과) |
| `ended` 2건 지원 종료 표시(L4) | python3.8·3.9 가 나오는 1.1, 5.4(코드 2곳·교정 표), 5.5, 8.4(코드·표·허용 값 표), 9.2(문서 예시 앞), 11.1, 11.3 모두 지원 종료 표시와 대체(`python3.12`)가 있다. 날짜(2024-10-14, 2025-12-15, 차단 2027-07-29/2027-08-31)는 문서와 일치. L4 통과 |
| 6.1·8.3 앵커·제목 | ko `#61-리소스-유형-14개`·`#83-cli-명령-23개`, en `#61-fourteen-resource-types`·`#83-twenty-three-cli-commands` 를 쓰는 참조 5곳(1.1, 3.3, 4.1, 4.5)이 ko·en 모두 같은 위치에 있고 문맥도 맞다. 다른 모듈에서 이 앵커를 가리키는 링크는 없다 |
| partial 13건·time_sensitive 1건 | 13건 모두 문서와 대조했다. 본문 반영은 11건이 맞고, 2건(`sam-runtime-any-lambda-runtime`, `sam-cli-prerequisites`)은 N장 한 곳에 옛 서술이 남았다(차단 1·2). `lambda-supported-python-runtimes`(time_sensitive)의 날짜(python3.11 2027-06-30 등)는 문서와 일치 |
| 새 🆕 와 범위 | 6.1 14개·문서 이력 날짜 7개, 6.3 속성 4개, 6.4 `SimpleTable` 기본값, `--output json`(2026-08-19), `--express`(2026-07-01, 최대 4배), 신뢰할 수 없는 코드 경고, `--no-skip-deploy-sync`, `Resource` `*` 모두 문서와 일치하고 배포 학습 목표 안이다. M01 5.4 의 SAM 커넥터·`sam sync` 행과는 M13 이 문서 이력 날짜를 "출시일과 다를 수 있음" 단서와 함께 적어 충돌하지 않는다. M01 쪽 날짜 문제는 메모 7·M13-1 에 이미 있다 |
| SAM·CloudFormation·CodePipeline 수치·CLI | 리소스 14, 명령 23, `sam local` 6, `Globals` 9종·`Api` 22속성, 정책 템플릿 78행·DynamoDB 7, Lambda 사전 정의 구성 9·EC2 3·기본값 `OneAtATime`, 51,200바이트, 7일, VS Code 1.73.0, AWS CLI 2.32.0, macOS 13.x, Homebrew 2023-09 모두 문서와 일치. CodePipeline 예시의 CodeDeploy 단정만 차단 3 |
| 액세스 키 예시 마스킹 | M13 ko·en·citations 에 AWS 예시 액세스 키·주체 ID 형태 문자열은 없다(접두사 grep 0건). 사전 요구 사항 페이지의 예시 키는 본문에 옮겨지지 않았다. 이 보고서에도 인용하지 않았다 |
| 모듈 간 메모 | 관련 행 7, M09-2(처리함), M11-3(M13 은 Well-Architected 를 인용하지 않음, 해당 없음), M13-1~4 가 이미 있다. 새 행은 추가하지 않았다 |

## 7. 사용자 판단이 필요한 항목 (메인 에이전트용, "자율 진행" 표 기준)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| U1 | `Globals` "전역 변수" 서술(권고 1) | A. 삭제 유지, 본문 5.3·1.1·11.4 의 교정 틀을 중립 문장으로 바꿈 / B. `incorrect` 로 되살려 N.1 에 행 추가 | A. 문서 Globals 페이지도 "globally declared variables"라는 표현을 쓰므로 교재가 틀렸다는 근거가 약하다. "근거가 약하면 등재하지 않는다"는 자율 진행 방침과 맞다 |
| U2 | 남은 내부 `incorrect` 4건의 기준(권고 3) | A. `slide6-label-mismatch`·`slide3-slide32-objective-wording`·`slide19-step-count-mismatch` 는 N.5 로, `objective4-sam-deployment-strategy-gap` 은 N.4 로 / B. 4건 유지하고 유지 이유를 builder 보고서에 적음 | A. 표기·셈법 차이는 builder 가 이미 옮긴 `slide2`·`slide7-slide9` 와 같은 부류다. `objective4` 는 목표 대비 내용 공백이라 `slide12-validate-command-unnamed` 와 같은 N.4 처리가 일관된다. 옮기면 deprecations 18→14, 교재 오류 14→10 이 되어 M16·README 집계(메모 M13-2)도 다시 바뀐다 |
| U3 | "자주 쓰이는 설명" 열·"설명되기도 합니다" 같은 우회 대조 문구(판단 보류 H2) | A. R6 로 보고 N장으로 옮김 / B. 교재 이름이 없으면 허용 | 이 모듈만의 문제가 아니라 규칙 해석 문제다. 정하지 않으면 모듈마다 판정이 갈린다. 의견은 B(현행 유지)로 두되 `content-rules`·M01 패턴 표에 한 줄로 명시하는 것 |
