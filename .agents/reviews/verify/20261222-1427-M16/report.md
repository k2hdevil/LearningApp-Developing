# 검증 보고서: M16 재집계 + README + M01 5.4 (묶음 6)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M16-NewFeatures_Summary.md`(ko·en), `pipeline/facts/citations/M16.json`, `README.md`, M01 5.4절(`M01-Intro_Summary.md` ko·en) |
| 범위 | 전체(M16 재집계 + README 검증). M01은 5.4절만 |
| 기준 커밋 | 작업 전 `230587c`, builder 콘텐츠 커밋 `58ae97d`, agents 커밋 `8c6d91a`. 검증 시점 HEAD `eed5b97`(`git log -1 --format=%h`). `58ae97d..eed5b97` 사이에 M16·README 변경 없음(M01~M12 윤문만 있음, M01 5.4절은 그대로) |
| builder 보고서 | `.agents/tasks/builder/20261222-1445-M16-readme-batch6.md` |
| 다시 읽은 출처 | M16 본문의 고유 출처 URL **99개 전부**(tier1 93개는 `@aws-docs` MCP, tier2 6개는 `web_fetch`). 추가로 대조용 3개(DynamoDB 문서 이력, API Gateway 실행 로깅, Skill Builder 몰입형 학습). builder가 "직접 다시 읽지 않았다"고 한 citations 29건도 이 99개에 모두 들어 있어 전부 다시 읽음 |
| 사용자 결정 반영 | M16은 N장이 없는 대조 문서이므로 표의 `교재`·`교재 위치` 열과 표 안 슬라이드 번호는 허용(run-log #46). 산문만 지적. 모듈 제목 "교재 이후 신규 기능" 유지 결정(#46)은 참고로만 적음 |

**M16의 범위(관련성 판단 기준).** M16은 M01~M15 `교재 대비 변경 사항`과 각 모듈 N.4 항목을 주제별로 다시 묶은 종합 문서다. 새 사실을 더하지 않고 모듈이 이미 조회한 근거를 이어받는다. 이 기준으로 R1(범위 밖)·R4(근거 없는 확장)를 봤다.

## 2. 판정

**FAIL (차단 2)** · 권고 7 · 참고 6

## 3. 기계 검사

`python3`는 `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`(PyYAML 있음)로 실행했다.

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M16-NewFeatures_Summary` | 2개 대상 통과 2 · 실패 0. 경고 12건(모두 9번: `AWS SDK for Java 1.x`·`AWS SDK for Go V1` 등장 알림) |
| `python3 pipeline/validate.py M01-Intro_Summary` | 2개 대상 통과 2 · 실패 0 |
| `python3 pipeline/validate.py`(전체, 링크 포함) | 34개 대상 통과 34 · 실패 0, 경고 90건 |
| `python3 pipeline/check_parity.py`(전체) | 17개 모듈 일치 17 · 불일치 0 |
| `python3 pipeline/check_consistency.py` / `--stats` | 불일치 0건. citations 946, deprecations 238(125·66·30·17), 출처 줄 ko 959 / en 959 |

기계 검사 실패는 없다. 9번 경고 12건(M16)은 L4로 봤다. M16 3.1절에서 Java 1.x(2025-12-31 지원 종료)·Go V1 모두 지원 종료와 대체 수단(2.x, V2)을 함께 적어 L4 문제는 없다.

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 (C4) | `M16-NewFeatures_Summary.md:744`, `en/M16-NewFeatures_Summary.md:754` | "감지 대상은 Lambda 함수 자신과 **Amazon SQS · S3 · SNS** 사이의 루프, 그리고 Lambda 함수만으로 된 루프입니다" / "Detection covers loops between the function itself and **Amazon SQS, S3, and SNS**" | [Lambda recursive loop detection](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) "Supported AWS services": "detects recursive loops between your functions, Amazon SQS, Amazon S3, Amazon SNS, and **Amazon EventBridge Custom event buses**". M09 996·1886행도 EventBridge 사용자 지정 이벤트 버스를 포함함 | 두 로케일에 "Amazon EventBridge 사용자 지정 이벤트 버스"(en "Amazon EventBridge custom event buses")를 감지 대상에 더한다. 지금 문장은 바로 뒤의 "다른 서비스가 끼면 감지하지 못한다"와 이어져 EventBridge 루프도 감지되지 않는다고 읽힌다 |
| 차단 | R6 | `M16-NewFeatures_Summary.md:358` | `좋다"고 권장하기까지 합니다.` (앞 줄 "예제가 이 인터페이스를 씁니다." 바로 다음에 홀로 남은 줄) | 기준 커밋 `230587c` 349~350행: "교재는 M03 에서 \"간편성 때문에 상위 수준 API 를 사용하는 것이\n좋다\"고 권장하기까지 합니다." builder가 교재 인용 문장의 첫 줄만 지우고 둘째 줄을 남김. en 365~366행에는 해당 문장이 없어 ko·en 문장도 어긋남 | 358행을 지운다. 교재 인용을 남길 생각이면 산문이 아니라 표(예: 4.3 표의 "왜 권장되지 않나" 열이나 M03 N장 참조 한 줄)로 옮기고 en도 같게 맞춘다 |

### 4.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | C7 | `M16-NewFeatures_Summary.md:421`, `en/M16-NewFeatures_Summary.md:429` | "…`TOKEN` 권한 부여자는 교재가 권한 항목이 아니라서 [8.6절]에 두었습니다" / "…are not things the courseware recommends, so they are in Section 8.6" | 8.6절 머리말(728행): "각 모듈은 아래 항목을 교재 오류·변경·비권장이 아니라 `이 자료에서 더한 점`(N.4)으로 두었습니다". ko 문장은 뜻이 통하지 않고("권한 항목"은 "권장 항목"의 오타로 보임), en은 "교재가 권장하지 않는다"로 다른 이유를 댐 | 두 로케일을 8.6 머리말과 같은 이유로 맞춘다. 예: "…`TOKEN` 권한 부여자는 모듈이 교재 오류·변경·비권장으로 분류하지 않은 항목이라 8.6절에 두었습니다" / "…are not classified by their modules as courseware errors, changes, or discouraged items, so they are in Section 8.6" |
| 권고 | L7 | `M16-NewFeatures_Summary.md:755`·815, `en/…:765`·815 | "Data tracing … 프로덕션 API 에는 쓰지 않도록 권장됩니다. 실행 로깅은 `ERROR` 또는 `INFO` 수준으로 씁니다" — 출처 줄은 [Set up CloudWatch logging](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-logging.html) | 다시 읽은 `set-up-logging.html`에는 Data tracing 권장도, `ERROR`/`INFO` 권장도 없다(하위 주제 목록만 있음). `ERROR`/`INFO` 권장은 [Execution logging for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-execution-logging.html)에 있고 M10 1391행도 이 페이지를 인용함(M10.json에 기록 있음) | 8.6절 출처 줄을 `rest-api-execution-logging.html`로 바꾸거나 더한다(ko·en 같은 URL). M16.json `set-up-logging` 항목의 claim·note도 맞춘다 |
| 권고 | L7 | 아래 절들(ko·en 같은 위치) | 절 안의 주장에 대응하는 페이지가 그 절의 출처 줄에 없음 | 아래 페이지는 모두 해당 모듈 citations에 기록이 있어 L2(근거 없음)는 아니다. 다만 M16 독자가 그 절의 출처만 보고 확인할 수 없다 | 각 절에 해당 URL 출처 줄을 더한다(새 조회 불필요, ko·en URL 집합 동일 유지). ① 4.2(315~): JetBrains 툴킷 IAM 인증 인용문 → M04가 인용한 JetBrains 자격 증명 설정 페이지 ② 3.5(257~): ML – Specialty 2026-03-31 → `aws.amazon.com/certification/certified-machine-learning-specialty/`(M15 259행) ③ 6.1(518~): 계정 수준 `BlockPublicAcls`, 웹 사이트 엔드포인트 HTTPS 미지원, presign `X-Amz-*` 파라미터 → M06의 block-public-access·WebsiteEndpoints·presigned URL 페이지 ④ 8.2(649~): 로그 클래스·PromQL·Logs Insights·EMF·Lambda 고급 로깅 → M14 인용 페이지 ⑤ 8.3(674~): Cognito 기능 요금제·managed login(출처가 IAM 페이지 하나뿐) → M12의 feature plans·managed login 페이지 ⑥ 8.4(685~): bulk put items(2026-11-05)·ExtendDB(2026-11-18) 날짜와 "DynamoDB local 문서가 권장" → DynamoDB 문서 이력·DynamoDBLocal 페이지(이번에 문서 이력 다시 읽어 두 날짜 확인) ⑦ 4.7(425~): "PKCE와 호환되지 않음" → M12의 App client types 페이지 ⑧ 8.6: 빈 속성 값 → PutItem API(M08 1538행), 퍼블릭 액세스 차단 네 설정 → block-public-access |
| 권고 | L7 | `pipeline/facts/citations/M16.json` | 10개 항목의 `recheck_note` 끝 "(교재가 권한 항목이 아닌 것은 8.6절로 옮김)"; `id: "welcome"` 4건 중복; 첫 항목 `id`가 URL | `VirtualHosting`·`storage-class-intro`·`ProgrammingWithJava`·`test-and-debug`·JetBrains `welcome` 등 8.6과 관계없는 항목에도 같은 문구가 붙음(문구도 위 C7과 같은 오타). `id` 중복은 `230587c`부터 있던 것 | 문구를 지우거나 항목별 실제 변경으로 바꾼다. `id`를 `cloud9-welcome`·`go-v1-welcome`·`java-v1-welcome`·`jetbrains-welcome`, 첫 항목을 `cli-v1-maintenance`처럼 고유하게 바꾼다 |
| 권고 | L7 | `pipeline/facts/citations/M01.json`(대상: `M01-Intro_Summary.md:255`·257, en 같은 줄) | 5.4 표에 새로 단 [Document history (Amazon CloudWatch)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/DocumentHistory.html), [Document history (AWS SAM)](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/doc-history.html) | M01.json에는 `lambda-doc-history`·`polly-doc-history`만 있고 두 페이지 기록이 없다(M14·M13·M16에는 있음). 날짜 자체는 이번에 다시 읽어 맞음: Application Signals GA 2024-06-10, SAM 커넥터 GA 2022-10-06, 임베디드 구문 2023-02-08 | M01.json에 두 항목(`fetched_with: mcp`, `rechecked_on: 2026-12-22`, `verdict: confirmed`)을 더한다 |
| 권고 | L3 | `M16-NewFeatures_Summary.md:179`, `en/…:181` | "Lambda 문서의 용어는 지원 종료가 아니라 폐기(deprecated)입니다" / "The Lambda documentation says \"deprecated\", not \"end of support\"" | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) "Deprecated runtimes" 표 머리말: "The following runtimes have **reached end of support**". 문서는 두 표현을 함께 쓴다. 같은 문서 10.1 #2(905행)도 "모두 지원 종료"라고 써 문서 안에서 어긋남 | "Lambda 문서는 이 단계를 주로 폐기(deprecated)라고 부르고, 폐기 표 머리말에는 지원 종료(end of support)라고 적습니다"처럼 범위를 줄이거나 문장을 뺀다 |
| 권고 | C7 | `M16-NewFeatures_Summary.md:909`, `en/…:920` | "7 \| .NET 이라면 **비동기 메서드**를 쓰는가 (`*Async`) \| [6.1] · [6.2]" | 6.1(S3)에는 .NET 동기·비동기 내용이 없다(퍼블릭 ACL 행뿐). .NET 동기 메서드는 3.1 표와 6.2에 있다. 기준 커밋에서도 6.1에는 해당 행이 없었음 | 근거 절을 `[3.1] · [6.2]`로 바꾼다(ko·en) |

### 4.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C6 | `M16-NewFeatures_Summary.md:1`, `en/…:1`, `navigationTree.js:222~223`, `README.md` M16 행 | "모듈 16: 교재 이후 신규 기능" / "What Changed Since the Courseware" | 표기 설명 28행과 8장 머리말은 "교재 이후"라고 단정하지 않는다고 적음. run-log #46에서 제목 유지로 정함 | 최종 보고의 후속 결정 항목으로 둔다. 고치지 않음 |
| 참고 | 판단 보류 (C6) | `navigationTree.js:222·236` | M16·M17 `title`에 🆕 없음. H1과 README 모듈 표에는 🆕 있음 | 자율 진행 방침의 M17 제목은 🆕 포함. 내비게이션이 의도적으로 이모지를 빼는지 확인하지 못함(기준 커밋 전부터 같은 상태) | 내비게이션 표기 정책을 정한 뒤 처리. 판단 보류 |
| 참고 | 판단 보류 | `M16-NewFeatures_Summary.md:303` | "고급 DynamoDB 명령" | 공지 원문 "high-level DynamoDB commands", en 309행 "High-level", M03 382행 "고수준 DynamoDB 명령" | 윤문 때 "고수준"으로 맞추면 세 곳이 같아진다 |
| 참고 | 판단 보류 | `M16-NewFeatures_Summary.md:551`, `en/…:559` | "저장 중 암호화는 두 경우 모두 제공됩니다" | [Data encryption at rest](https://docs.aws.amazon.com/lambda/latest/dg/security-encryption-at-rest.html): 자체 관리형 S3 코드 스토리지는 Lambda가 사본을 두지 않고 저장 중 암호화가 사용자 버킷 구성에 따른다고 적음 | M09 서술과 함께 볼 것. 틀렸다고 단정할 근거는 없음 |
| 참고 | — | `M16-NewFeatures_Summary.md` 3.5 | ML – Specialty 외 Specialty 종료 일정 | 다시 읽은 [AWS Certification](https://aws.amazon.com/certification/) 페이지에 "Advanced Networking - Specialty (retires December 31, 2026)". M15 245행은 이미 다룸 | M16 3.5는 교재 대비 변경 사항만 모으므로 넣지 않아도 된다. 2026-12-31 이후 M15 표현(현재 "종료 예정")을 다시 볼 것 |
| 참고 | 문체 | — | — | `.agents/reviews/humanize/`에 M16이 없어 윤문 전 모듈로 봄 | 5단계(문체 잔존)는 건너뜀. M16 윤문 뒤 다시 본다 |

## 5. 사람이 본 항목별 결과

### 5.1 집계·README (C2, C5)

- M16 2.1 표 15행과 합계 238(125·66·30·17)이 `deprecations/M01~M15.yaml`과 모두 같다(`--stats` 모듈별 값과 행마다 대조).
- README: 모듈 17개, 콘텐츠 43,000줄 이상(현재 `cat … | wc -l` 43,314), 출처 1,918(959×2), citations 946, 변경 사항 238, 게이트 34개 통과·경고 90건, 검증일 2026년 12월 22일. 모두 현재 값과 맞다. M17 행 제목은 H1과 같다.
- 검증일: 34개 콘텐츠 파일의 표기 설명, citations 17개 `verified_on`, deprecations 15개 `verified_on`, `rechecked_on` 최댓값이 모두 2026-12-22.

### 5.2 M16 본문 대 모듈 (C4)

- 3.4·3.5·4.x 행의 상태가 모듈 deprecations 상태와 맞다(Cloud9·CLI v1·Q Developer `discouraged`, Eclipse 툴킷 `changed`, Timestream `discouraged`, .NET V3·nodejs12.x·python3.8·go1.x·.NET Core `ended`).
- 8.6절 항목 가운데 deprecations에 같은 항목으로 등재된 것은 없다(관련 deprecation은 별개 항목). 8.6 머리말 "N.4로 두었다"는 서술과 맞다.
- 다른 점은 4.1 차단 1(재귀 루프 감지 범위)뿐이다.

### 5.3 시점어·대조 문구 (L5, R6)

- 날짜 없는 "최근·최신·새로운"은 ko·en 모두 없다("새 기능 개선 없음", "새 기능 개발이 없습니다" 같은 원문 번역만 있음).
- 산문 속 "슬라이드"·"강사 노트"·"책에는"은 없다(표기 설명의 "강사용 덱"은 형식 문구). 남은 문제는 4.1 차단 2의 잘린 교재 인용 한 줄이다.
- 표 안 슬라이드 번호(3.2 교재 위치 열 184~187행, 2.3 116행, 6.4 564행)는 사용자 결정대로 허용.
- 지난 날짜의 미래형 없음. CLI v1(2026-07-15 진입), .NET V3(2026-06-01 종료), X-Ray SDK(2026-02-25), DVA-C02 마지막 응시일(2026-11-30) 모두 과거형.

### 5.4 헤딩·앵커 변경 (C1, C7)

- H2 3 "지원이 끝났거나 줄어든 것", H2 8 "교재에 없던 것", 6.4 "API Gateway 와 Step Functions" 삭제, 6.5 IAM → 6.4, 새 H3 6.5 AWS SAM과 8.6: ko·en 목차·헤딩·번호가 맞고 `check_parity.py` 일치, `validate.py` 앵커 검사 통과.
- 저장소 전체에서 옛 앵커(`#3-지원이-끝난-것`, `#8-교재-이후-생긴-것`, `#65-iam`, en 대응 앵커)를 가리키는 링크는 없다.
- 지운 옛 6.4의 내용(패스스루·Canary·Step Functions 필드)은 8.6에 있다.

### 5.5 M01 5.4 (L1, L7)

- 제목 "이 자료에서 더한 점" / "What This Document Adds": 다른 모듈 N.4 이름과 같고 참조 앵커가 없어 깨지는 링크 없음.
- Application Signals GA 2024-06-10(CloudWatch 문서 이력), SAM 커넥터 GA 2022-10-06·임베디드 구문 2023-02-08(SAM 문서 이력)을 이번에 다시 읽어 맞음을 확인했다. Learning Assistant는 몰입형 학습 페이지에 날짜가 없어 "확인하지 못했다"가 맞다. `sam sync`·Terraform 날짜 미확인 서술도 사실과 어긋나지 않는다.
- 남은 것은 citations 기록 누락(권고 L7)뿐이다.

### 5.6 다시 읽은 출처에서 맞음을 확인한 주요 값

Lambda 지원 런타임 표 21행(nodejs26.x 2029-04-30, nodejs22.x 2027-05-30, python3.15 2029-06-30, dotnet10 2028-11-14)과 폐기 표 33행(python3.8·3.9·3.10, nodejs18.x·20.x, dotnet8·9, go1.x 2027-08-31 업데이트 차단, nodejs12.x·dotnetcore3.1), SDK 수명 주기 표 End-of-Support 14행과 CLI 1.x `Maintenance Announcement`, CLI v1 공지 날짜, X-Ray SDK·데몬 일정, 루트 MFA 14일·최대 8개, IAM 정책 10가지, Lambda 시간 제한 1,800초, Lambda 세 프리미티브(MicroVMs 세션당 8시간, Web Functions 요청당 15분), 비동기 페이로드 1MB·대상 5가지, `/tmp` 512~10,240MB, 동시 실행 1,000과 새 계정 축소, S3 멀티파트 48.8TiB, 배치 작업 11가지, DynamoDB 감소 27회·전환 4회, `ListTables` 100, `LastEvaluatedKey` 설명, 조건부 쓰기 소비량, API Gateway 제한 4종·best-effort, API 키 모범 사례, 패스스루 3가지, `PowerUserAccess` v12 예외 9개, Cognito Sync·Timestream·S3 Object Lambda·Cloud9 상태, Q Developer 2027-04-30, CloudWatch·DynamoDB·SAM·Polly·Lambda 문서 이력 날짜, DVA-C03 일정과 자격증 페이지 "Coming soon".

## 6. 검증 불가

| 출처 | 사유 |
|---|---|
| `https://aws.amazon.com/training/classroom/advanced-developing-on-aws/` | 301로 다른 origin(`skillbuilder.aws`)에 리디렉션되어 대상 페이지는 열지 않았다. M16 9.2의 주장은 "Skill Builder 과정 페이지로 리디렉션된다"뿐이라 301 응답으로 확인된 셈이다 |

## 7. 판단 보류

- 내비게이션 제목의 🆕 누락(참고 표 2행). 내비게이션 이모지 정책을 확인하지 못함.
- Lambda 코드 저장 위치 "두 경우 모두 암호화 제공"(참고 표 4행).
- "고급 DynamoDB 명령" 번역(참고 표 3행).
