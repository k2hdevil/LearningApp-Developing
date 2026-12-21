# M05 검증 보고서 (content-verifier)

## 1. 대상·범위·기준

| 항목 | 값 |
|---|---|
| 대상 | M05 스토리지 시작하기. `webapp/public/content/M05-Storage1_Summary.md`(ko), `webapp/public/content/en/M05-Storage1_Summary.md`(en), `pipeline/facts/citations/M05.json`, `pipeline/facts/deprecations/M05.yaml` |
| 범위 | `전체` (절차 1~4. 5 문체 잔존은 윤문 전이라 생략) |
| 기준 커밋 | `5666366` (builder 재검증 커밋. 검증 시점 HEAD는 `b25cd51`이지만 `5666366..HEAD` 사이에 M05 파일 4개의 변경 없음, 작업 트리 변경도 없음) |
| builder 보고서 | `.agents/tasks/builder/20261222-0447-M05-revalidation.md` |
| 다시 읽은 출처 | 본문·citations에 있는 URL 37개 전부(tier1 36개는 `@aws-docs` MCP, tier2 블로그 1개는 `web_fetch`). 이 밖에 판정 근거로 5개를 더 읽음(Java 2.x 클라이언트 종료 2쪽, .NET V4 마이그레이션 1쪽, .NET V3 개정 이력 배너 1쪽, .NET V3 지원 종료 공지 블로그 1쪽). 링크 생존은 `curl`로 3건 확인 |
| 검증일 | 2026-12-22 |

모듈 범위(content-relevance-review 1단계): 학습 목표는 S3 기본 개념, S3 데이터 보호 옵션, 코드의 SDK 종속성, S3 연결 방법, 요청·응답 객체입니다. 스토리지 유형 개요(2장)는 S3의 자리를 잡는 데까지만 범위이고, 프로그래밍 방식 사용과 정적 웹 사이트는 모듈 6 몫입니다. 원문 대장(`pipeline/extracted/M05.txt`, 슬라이드 1~36)을 대조 자료로 썼습니다.

## 2. 판정

**FAIL (차단 3)**

## 3. 기계 검사 결과

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M05-Storage1_Summary` | ko·en 모두 `통과`(2개 대상, 통과 2, 실패 0). 경고는 9번 "지원 종료 항목 'AWS SDK for Java 1.x' 이 본문에 등장" 로케일당 4건(ko 752·754·878행, en 754·756·881행). 네 곳 모두 지원 종료 사실·날짜·대체 수단이 같은 자리에 있음(L4 통과) |
| `python3 pipeline/check_parity.py M05-Storage1_Summary` | `일치` (1개 모듈, 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 16건. M05 관련은 `M16(ko/en) 2.1 표 M05: 문서 (8, 2, 3, 2, 1) / deprecations (8, 2, 1, 4, 1)`. 나머지는 M02·M03·M04·M06·M07 행과 README 수치. 지시에 따라 `참고`로만 둠(M16 재집계 때 맞춤) |

## 4. 발견

### 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 | ko:63, en:63 (같은 내용 ko:892, en:895의 8.4 "스토리지 클래스별 가용성" 행, `citations/M05.json` `storage-class-comparison` claim) | "모든 클래스가 동일한 내구성(99.999999999%)을 목표로 설계되었지만" / 8.4 "내구성만 전 클래스 공통 99.999999999%" | [storage-class-intro.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) "Comparing the Amazon S3 storage classes" 표: Reduced Redundancy Storage 행의 Durability가 **99.99%**. 같은 절 63행 아래 불릿이 RRS를 클래스로 소개하므로 "모든 클래스"와 모순 | "RRS(사용 비권장)를 제외한 모든 클래스가 99.999999999% 내구성으로 설계되었습니다(RRS는 99.99%)."로 고칩니다. 8.4 행과 `storage-class-comparison` claim도 같은 범위로 고칩니다(ko·en 동시) |
| 차단 | L1 | ko:688, en:690 (7.2 .NET 네임스페이스 표) | "`Amazon.S3.Encryption` \| 암호화 클라이언트" | [AWS SDK for .NET V4 마이그레이션 – S3 encryption client](https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-v4.html): "`Amazon.S3.Encryption` namespace, has been removed from the AWSSDK.S3 package. This client has been moved to its own package called Amazon.Extensions.S3.Encryption". 이 네임스페이스가 있던 V3는 [V3 개정 이력 배너](https://docs.aws.amazon.com/sdk-for-net/v3/developer-guide/revision-history.html) "has reached end-of-support", [지원 종료 공지](https://aws.amazon.com/blogs/developer/aws-sdk-for-net-v3-end-of-support-announcement/) "end-of-support as of June 1, 2026". M03은 이미 `dotnet-sdk-v3`를 `ended`로 등재함 | 표의 그 행에 "SDK for .NET V4에서는 AWSSDK.S3에서 빠져 별도 패키지 `Amazon.Extensions.S3.Encryption`으로 옮겨졌습니다"를 적고 net-dg-v4 출처를 7장 출처 줄에 답니다. citations에 근거를 더하고 deprecations·N장에 행을 추가합니다(상태는 아래 6장 사용자 판단 D1) |
| 차단 | L2 | ko:851·853, en:854·856 (7.5) | "`close()`는 클라이언트 객체를 닫고 연결 풀 리소스를 해제합니다. 모범 사례로 따르는 것이 좋습니다." / "대부분의 경우 SDK가 연결 풀에서 클라이언트를 자동으로 정리·종료·제거하므로 명시적인 `close()` 호출이 반드시 필요하지는 않습니다." | 7.5에 출처 줄이 없고 citations에 대응 항목이 없음. builder 스스로 `unverified[sdk-client-close]`·N.5에 "확인하지 못함"으로 적고도 본문은 단정을 유지함(fact-check 모드 2의 3단계 "본문에서 단정을 거두고 N.5로" 위반). 또 [Java 2.x 모범 사례](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/best-practices.html) "Prevent resource leaks by closing unused service clients", [Java 2.x 서비스 클라이언트 종료](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/work-witih-clients.html) "Call the close() method when the service client is no longer needed to free up resources"는 둘째 문장과 상충 | 첫 문장은 Java 2.x 문서로 근거를 만들어 "Java 2.x 문서는 클라이언트를 여러 호출에 재사용하고, 더 이상 필요 없거나 한 번만 쓸 때 `close()`(또는 try-with-resources)로 스레드 같은 리소스를 해제하도록 권장합니다"처럼 범위를 문서대로 씁니다. 둘째 문장(자동 정리, 명시적 호출 불필요)은 지우거나 "SDK마다 다르며 공식 문서로 확인하지 못했다"로 거두고 N.5에 남깁니다(사용자 판단 D2) |

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:490, en:492 (5.2), `citations/M05.json` `path-deprecation-blog` claim | "AWS 뉴스 블로그(2020년 9월 23일 업데이트)는 AWS SDK가 버킷 이름에 마침표(`.`)가 없으면 이미 가상 호스팅 스타일 참조를 쓴다고 설명합니다." | [블로그](https://aws.amazon.com/blogs/aws/amazon-s3-path-deprecation-plan-the-rest-of-the-story/): 2020-09-23 Update 문단은 "폐기 연기"와 "마침표 이름 지원 후 새 버킷 대상 폐기 전 최소 1년 예고"만 담고, SDK 문장은 원문 본문 "Programmatic Access" 항목에 있음 | "AWS 뉴스 블로그 본문은 … 설명합니다(이 글은 2020년 9월 23일 폐기 연기 업데이트가 붙어 있음)"처럼 출처 위치를 바로잡고 claim도 같게 고칩니다 |
| 권고 | L3 | ko:705, en:707 (7.3 Boto3 인용 블록) | "신규 코드는 **클라이언트 인터페이스**를 기준으로 작성하세요." (출처 줄이 달린 "중요" 인용 블록 안) | [Boto3 Resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html) Note는 "does not intend to add new features … newer service features through the client interface"까지만 말함. 신규 코드 지침은 원문에 없음 | 그 문장을 인용 블록 밖으로 빼 이 자료의 안내로 쓰거나 "새 기능은 클라이언트 인터페이스로 제공되므로 신규 코드는 클라이언트를 쓰는 편이 낫습니다"로 근거와 이어 씁니다 |
| 권고 | L7 | ko:278, en:278 (3.6 출처 줄) | "[AWS 태깅 모범 사례](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html)" | `citations/M05.json`에 이 URL을 `url`로 가진 항목이 없음. `url-replacements`가 section에서만 언급하고 `url`은 using-prefixes 페이지임. 페이지는 MCP로 읽힘(제목 "Best Practices for Tagging AWS Resources", 2023-03-30 발행) | 백서 URL을 `url`로 가진 근거 항목을 따로 만들고 `url-replacements`는 using-prefixes만 다루게 나눕니다 |
| 권고 | R2 | ko:606~634, en:608~636 (7.1 자격 증명 공급자 체인) | 공급자 8행 표와 우선순위 설명 | M04 `M04-Permissions_Summary.md` 7.6 "보안 인증 정보 우선 순위와 자격 증명 공급자 체인 🔄"(981~1027행)가 같은 출처로 같은 내용을 더 자세히 다룸 | M05는 "체인은 우선순위와 다른 개념이며 IAM Identity Center·컨테이너·IMDS 등을 포함한다" 한두 줄과 M04 7.6 상호 참조로 줄입니다. 분류 문제는 판단 보류 H2·사용자 판단 D3 |
| 권고 | R3 | ko:608·623, en:610·625 | 608행 "설정 값을 지정하는 방법의 우선순위(작업별 파라미터 → …)" / 623행 "설정 값을 지정하는 방법의 우선순위: 코드에서 지정한 값이 항상 우선하고…" | 같은 절 안에서 같은 개념을 두 번 설명 | 623행을 지우거나 608행에 합칩니다 |
| 권고 | R3 | ko:186·476, en:186·478; ko:490·663, en:492·665 | 3.3 "SSL 와일드카드 인증서가 마침표를 포함한 버킷 이름과 매칭되지 않아…" ↔ 5.1 "**주의**: … 마침표(.)를 포함하지 않는 버킷 이름만 매칭" / 5.2 "`addressing_style = path` 같은 설정으로 경로 스타일을 강제하지 말고…" ↔ 7.1 "🔄 `addressing_style = path` … 넣지 않았습니다" | 같은 사실을 두 절에서 반복 | 한 곳에 두고 다른 곳은 상호 참조 한 줄로 줄입니다(예: 5.1 주의는 3.3 참조로) |
| 권고 | L3 | ko:61·230·494, en:61·230·496 (헤딩 `### 2.1 … 🆕`, `### 3.5 … 🆕`, `### 5.3 … 🆕`) | "### 2.1 Amazon S3 스토리지 클래스 🆕", "### 3.5 Amazon S3 이벤트 알림 🆕", "### 5.3 웹 사이트 엔드포인트 🆕" | 표기 설명은 🆕를 "강의에서 다루지 않은 내용"으로 정의. 원문 대장에 스토리지 클래스(슬라이드 5), 이벤트 알림(슬라이드 9), 웹 사이트 엔드포인트 하이픈 형식(슬라이드 17)이 있음. 세 절 안에는 새 행에 이미 🆕가 따로 붙어 있음 | 헤딩의 🆕를 빼고 새로 더한 행·문단의 🆕만 남깁니다. 앵커는 이모지가 슬러그에서 빠지므로 바뀌지 않습니다. 출처 줄은 그대로 있으므로 게이트 5번에 영향 없음 |
| 권고 | ko·en 차이 | en:22 (Notation) | en만 "…; the original example values in the AWS documentation have alphanumeric characters in those positions." | ko:22에는 이 절이 없음(M01 지적 패턴 "ko·en 차이") | en에서 그 절을 지우거나 ko에 같은 문장을 더해 맞춥니다 |
| 권고 | ko·en 차이 | ko:866, en:869 (8.1 액세스 포인트 연결 행, 교재 기재 열) | ko "강사 노트 첫 문단 '버킷에 연결되지 않습니다' (같은 노트 뒷부분 및 지식 확인 6번 정답과 모순)" / en "The courseware states in one place that access points are 'not attached to a bucket,' contradicting itself elsewhere" | 두 로케일의 대조 기록 정밀도가 다름. `deprecations/M05.yaml` `s3-access-point-attachment-wording`은 ko 쪽 서술과 같음 | en을 ko와 같은 수준으로 맞춥니다(instructor notes 첫 문단, 같은 노트 뒷부분과 knowledge check 6번 정답과 모순) |
| 권고 | L6 | ko:900, en:903 (8.4 계정 리전 네임스페이스 행) | ko "다른 계정이 삭제한 버킷 이름을 다시 만들 수 있는 문제" / en "another account re-creating a bucket name you deleted" | ko는 "다른 계정이 삭제한 이름"으로 읽혀 en·[bucketnamingrules.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html)("another AWS account … can use the same bucket name … after you delete a bucket")과 뜻이 갈림 | ko를 "내가 삭제한 버킷 이름을 다른 계정이 다시 만들 수 있는 문제"로 고칩니다 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README, M16 2.1 표 | `M16(ko/en) 2.1 표 M05: 문서 (8, 2, 3, 2, 1) / deprecations (8, 2, 1, 4, 1)` 외 15건 | `check_consistency.py` | M16 재집계 때 맞춤(cross-module-notes M05-2에 이미 있음) |
| 참고 | L7 | `citations/M05.json` `boto3-resource-interface` claim | "최신 서비스 기능은 클라이언트(client) 인터페이스를 통해…" | 본문(ko:705)은 "새로 나오는 서비스 기능"으로 바뀜. 원문 "newer service features" | claim 표현을 본문과 맞춥니다 |
| 참고 | — | ko:745, en:747 (7.3 Python 예제) | `CreateBucketConfiguration={'LocationConstraint': current_region}` | [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html) LocationConstraint 유효 값 목록에 `us-east-1`이 없음. 프로파일 리전이 `us-east-1`이면 이 코드가 그대로는 맞지 않음 | 주석에 "us-east-1이면 CreateBucketConfiguration을 빼야 한다"를 더할지 검토 |
| 참고 | R7 | ko:663, en:665 | "🔄 `addressing_style = path` 같은 경로 스타일 설정은 … 넣지 않았습니다." | "교재" 같은 단어는 없지만 원본과의 차이를 본문에서 말하는 메타 서술 | 5.2 참조 한 줄로 바꾸거나 N.3에만 둠(R3 권고와 같이 처리 가능) |
| 참고 | 표기 | ko:342·en:342(4.2 SigV2 참고), ko:579·en:581(6장 GetBucketLocation 참고) | N.3 항목에 대응하는 위치인데 🔄 표기가 없음 | 다른 N.3 대응 위치(5.2, 7.3, 7.1 주)에는 🔄가 있음 | 표기 기준을 한 가지로 맞출지 검토 |
| 참고 | — | `.agents/tasks/cross-module-notes.md` M05-1~3 | builder가 더한 3행 | `curl` 확인: `boto3.amazonaws.com/…/resources.html` 301 → `docs.aws.amazon.com/boto3/latest/guide/resources.html`, `AmazonS3/latest/API/RESTCommonRequestHeaders.html` 302 → `/API/`, `ListingKeysUsingAPIs.html` 200 | 세 행 모두 타당 |

### 그 밖에 확인한 것 (문제 없음)

- 버킷 명명 규칙(3~63자, 허용 문자, 금지 접두사 3개, 예약 접미사 6개, Transfer Acceleration 마침표 금지, 이름·리전 변경 불가, 마침표 이름은 "정적 웹 사이트 호스팅 외 용도에는 권장하지 않음"): bucketnamingrules.html과 일치.
- 파티션 4개, 계정 리전 네임스페이스(`-an`, `x-amz-bucket-namespace: account-regional`, 중동(바레인)·중동(UAE) 제외, 권장 표현 "security best practice"·"We recommend creating buckets in your account regional namespace"): gpbucketnamespaces.html·bucketnamingrules.html·CreateBucket과 일치.
- 기본 암호화(2023-01-05, SSE-S3, AES-256, 기존 SSE-S3/SSE-KMS 버킷 변경 없음, 기존 객체 미암호화, 확인 수단 5가지): default-encryption-faq.html과 일치.
- 일관성 모델, 15분 권장, Object Ownership 3설정·400 `AccessControlListNotSupported`·ACL 재활성화 복원, 퍼블릭 액세스 차단 재정의, 버킷 정책 적용 범위, Version 요소, 액세스 포인트 연결 대상 4종·객체 작업 한정·가상 호스팅 형식, 이중 스택 형식, 웹 사이트 엔드포인트 두 형식·HTTPS 미지원·Amplify 권장·Requester Pays 403·PSL·`__Host-`, 이벤트 유형 14종과 `ObjectRemoved` 예외, 조건부 요청, 태그 한도, 버전 관리, 삭제 마커, SigV2 형식·종료 절차(날짜 미공지), 공통 요청·응답 헤더(ETag MD5 조건 포함), CompleteMultipartUpload 파트 번호·ETag, 공급자 체인 8종·자동 갱신, IAM 임시 자격 증명 권장, CLI 두 층·"virtually unlimited", EBS 볼륨 유형, 스토리지 개요: 모두 출처와 일치.
- 경로 스타일 5.2·8.3·deprecations: "현재 모든 리전에서 지원, 2020-09-23 업데이트로 폐기 연기, 새 일정 미공지"는 VirtualHosting.html·블로그와 일치. 지난 날짜를 미래형으로 쓴 곳 없음(L5).
- AWS SDK for Java 1.x(`ended`): 본문 등장 4곳(7.3 주석 블록과 그 출처 줄, 8.3 행)에 "2025년 12월 31일 지원 종료"·"새 코드는 2.x"·출처가 있음. getting-started.html 배너 "reached end-of-support on December 31, 2025"와 일치. 예제 코드는 2.x 문법(L4 통과).
- 8.2 `/AmazonS3/latest/dev/BucketRestrictions.html`: `curl`로 301 → `/userguide/BucketRestrictions.html` 최종 200. "301 뒤 200" 표현 맞음.
- 액세스 키 예시: ko·en 22·337행 모두 `AKIA####ODNN7EXAMPLE`로 5~8번째 문자 `#` 마스킹 유지.
- R6(본문 교재 대조 문구): N장(857행~)·표기 설명·목차 밖 본문에 "교재/슬라이드/강사/책에는" 없음. en도 "courseware/slide/instructor" 없음. 날짜 없는 "최근/최신/새로운" 없음. "교재 이후" 단정 없음(8.4 제목은 "이 자료에서 더한 점").
- C3: deprecations 8건 ↔ N장 8행 1:1. `incorrect` 2 → 8.1 2행, `changed` 1 → 8.2 1행, `discouraged` 4 + `ended` 1 → 8.3 5행. 상태와 절 대응 맞음.
- C5: 표기 설명 검증일 2026-12-22 = citations `verified_on` = deprecations `verified_on` = `rechecked_on` 최댓값.
- C6: `navigationTree.js` `title.ko` "모듈 5: 스토리지 시작하기", `title.en` "Module 5: Getting Started with Storage"가 H1·README 모듈 표와 같음.
- C7: 상호 참조 [2.1절]·[3.2절]·[3.8절]·[5.2절]·[5.3절]·[7.1절]·[8장]이 가리키는 내용 맞음. "모듈 6이 이어서 다룸"은 M06 제목 "스토리지 작업 처리"와 맞음.
- R1: 범위 밖 확장 없음. builder가 범위 밖으로 제외한 EBS Adaptive Volumes·이벤트 대상 제약 등의 판단에 동의.

분량: ko 913행. 권고(R2·R3)를 모두 받아들이면 약 20행 줄어듭니다. 표 5개·출처 5개·h2 3개 기준 밑으로 떨어지지 않습니다.

## 5. 검증 불가 목록

없음. 37개 출처를 모두 읽었습니다.

## 판단 보류 목록

| 코드 | 파일:줄 | 내용 | 보류 이유 |
|---|---|---|---|
| C8 후보 | ko:577, en:579 (6장) | "버킷을 만들 때 리전을 지정하지 않으면 기본 리전에 생성됩니다." 바로 뒤 "`LocationConstraint`를 지정하지 않으면 버킷은 US East(N. Virginia) 리전(`us-east-1`)에 생성됩니다." | 앞 문장은 CLI의 구성 리전, 뒤 문장은 API 기본값으로 층이 다르면 모순이 아닙니다. CLI `mb`의 리전 동작 문서를 이번에 읽지 않아 모순인지 정하지 못했습니다. 두 층을 문장에 밝히면("AWS CLI는 구성된 기본 리전을 쓰고, API는 `LocationConstraint`가 없으면 us-east-1") 오해가 줄어듭니다 |
| C3·분류 | ko:898·897, en:901·900 (8.4 "자격 증명 공급자 체인", "버킷 이름의 파티션 단위 고유성") | builder가 `changed`에서 빼고 N.4("지금도 참인 교재 서술")로 옮김 | 원문 대장 슬라이드 23 제목은 "자격 증명 또는 구성 설정 공급자의 순서", 강사 노트는 이 4단계를 "보안 인증 공급자"라고 부르고, 슬라이드 7 강사 노트는 "버킷 이름은 Amazon S3 전체에서 고유"라고 씁니다. 지금 문서 기준으로는 둘 다 부정확하다고 볼 여지가 있습니다. 또 M04는 같은 내용(7.6)을 🔄·변경 항목으로 다룹니다(M04 1175행). cross-module-notes에 이 불일치 행은 없습니다 |

## 6. 사용자 판단이 필요한 것 (메인 에이전트가 "자율 진행" 표로 정함)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| D1 | 차단 2(.NET `Amazon.S3.Encryption`)의 deprecations 상태 | (a) `changed`(N.2): "V4에서 별도 패키지 `Amazon.Extensions.S3.Encryption`으로 이동" (b) `ended`(N.3): .NET V3 지원 종료(2026-06-01)에 묶음 | (a)를 권합니다. 네임스페이스 이동은 net-dg-v4 문서로 직접 확인되고, .NET V3 지원 종료 자체는 M03 `dotnet-sdk-v3`가 이미 맡고 있어 중복 등재를 피할 수 있습니다. 대체 수단은 `Amazon.Extensions.S3.Encryption` 패키지 |
| D2 | 차단 3(7.5 `close()`) 처리 범위 | (a) 본문을 Java 2.x 문서 범위로 다시 쓰고 "대부분 자동 정리" 문장은 지운 뒤 N.5 유지 (b) 교재 서술을 `incorrect`(N.1)로 등재 | (a)를 권합니다. 상충 근거가 Java 2.x 문서뿐이라 모든 SDK에 대해 "교재가 틀렸다"고 단정할 근거가 부족합니다(자율 진행 표 "근거가 약하면 낮춘다"와 같은 취지) |
| D3 | 자격 증명 공급자 체인 분류의 M04·M05 불일치 | (a) M05를 M04에 맞춰 `changed`로 등재하고 🔄 (b) M05는 N.4 유지, 본문은 M04 7.6 상호 참조로 축약 | (b)를 권합니다. 권고 R2(중복 축약)와 함께 처리하면 M05에서 분류 논점 자체가 작아집니다. M04 쪽 분류를 다시 볼지는 M16 재집계 전에 메인 에이전트가 정할 일입니다 |
