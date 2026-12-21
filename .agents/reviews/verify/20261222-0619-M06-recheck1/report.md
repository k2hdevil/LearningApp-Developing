# M06 재검증 보고서 (수정 1차 뒤, content-verifier)

## 1. 대상

| 항목 | 값 |
|---|---|
| 대상 | M06 스토리지 작업 처리 (`webapp/public/content/M06-Storage2_Summary.md`, `webapp/public/content/en/M06-Storage2_Summary.md`) |
| 대장 | `pipeline/facts/citations/M06.json`(51건: confirmed 41, partial 10), `pipeline/facts/deprecations/M06.yaml`(24건) |
| 범위 | 바뀐 절만. `git diff b25cd51..b68a76e`에 나온 2.1, 2.5, 2.6, 2.7, 2.8, 2.9, 3.2, 3.3, 3.9, 5.1, 5.2, 5.6, 6.1, 6.3, 6.4, 6.5, 7.1, 7.2, 7.4와 그 절이 인용한 출처, citations·deprecations의 바뀐 항목. 5단계 문체는 윤문 전이라 생략 |
| 기준 커밋 | `b68a76e` (`git log -1 --format=%h`). 비교 기준 `b25cd51` |
| 이전 보고서 | `.agents/reviews/verify/20261222-0504-M06/report.md` (FAIL: 차단 2, 권고 12, 참고 9) |
| builder 보고서 | `.agents/tasks/builder/20261222-0520-M06-fix-round1.md` (처리표는 참고만 하고 항목마다 파일과 문서를 직접 확인함) |
| 다시 읽은 출처 | 바뀐 절이 인용한 문서 URL 46개 전부를 포함해 본문의 URL 52개를 모두 다시 받아 읽음(curl 원문). 그중 수정과 직접 닿는 13개 페이지는 MCP로 다시 읽음: `WhatsNew.html`(`search_table` 4회: "bucket limit", "CloudTrail integration", "quota", "buckets"), `cli/latest/reference/s3api/get-bucket-versioning.html`, `API_PutBucketVersioning.html`, `HeadBucketResponse.html`, `API_GetBucketLocation.html`, `API_HeadBucket.html`, `about-object-ownership.html`, `net-dg-v4.html`(Changes specific to S3), `boto3/latest/guide/resources.html`(Waiters, Multithreading), `upload-objects.html`, `sdk-for-java/v1/developer-guide/getting-started.html` |

## 2. 판정

**PASS (차단 0)** · 권고 1 · 참고 6

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M06-Storage2_Summary` | 통과(ko·en, 2개 대상 실패 0). 9번 경고 8건: `AWS SDK for Java 1.x` 본문 등장(ko 4, en 4). 등장 위치마다 지원 종료 표시가 있는지 아래 L4에서 확인함 |
| `python3 pipeline/check_parity.py M06-Storage2_Summary` | 일치(1개 모듈, 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 16건. 모두 README·M16 집계라 지시대로 `참고`. M06 몫은 M16 2.1 표 M06 행 문서 (26, 10, 11, 4, 1) / deprecations (24, 9, 9, 5, 1), ko·en 각 1건 |

## 4. 이전 지적의 해소 여부

### 4.1 차단 2건

| # | 지적 | 판정 | 확인한 것 |
|---|---|---|---|
| B1 | L1 2.9·7.1·YAML·citations의 `MFADelete`→`MfaDelete` 잘못된 교정 | **해소** | ko·en 356행: "AWS CLI 출력의 필드 이름은 `MFADelete`, 값은 `Enabled`·`Disabled`, 구성한 적이 없으면 반환되지 않음, 요청 XML 요소 이름은 `MfaDelete`". CLI 참조 Output 절 "MFADelete -> (string) … This element is only returned if the bucket has been configured with MFA delete", 값 `Enabled`·`Disabled`와 일치. `PutBucketVersioning` Request Syntax의 `<MfaDelete>`, Request Body 요소 이름 `MFADelete`도 일치. 7.1(1289행), YAML `versioning-status-disabled` detail·replacement, citations `versioning-status` `corrects_courseware`에서 필드 이름 교정이 빠졌고, 교재 오류는 `"Status": "Disabled"`만 남음. 2.9 출처 줄과 7.1 근거 열에 CLI 참조가 붙었고 citations `cli-get-bucket-versioning`(mcp)이 추가됨 |
| B2 | L4 3.2 표 "Java v1/v2" Transfer Manager에 지원 종료 미표시 | **해소** | ko·en 411행: "Java 2.x(Java 1.x는 2025년 12월 31일 지원 종료)". 지원 종료 문서 첫머리 "The AWS SDK for Java 1.x reached end-of-support on December 31, 2025"와 일치. 원문 "Java v1/v2, Python, or AWS CLI SDKs"(upload-objects)는 citations claim에 그대로 두고 `recheck_note`에 본문 처리를 적음. 본문의 다른 1.x 등장(253, 582, 897, 1315행)도 모두 "1.x 문법"·지원 종료 표시가 있음 |

### 4.2 권고 12건

| # | 지적 | 판정 | 확인한 것 |
|---|---|---|---|
| 1 | L7 버킷 한도 `incorrect`→`changed`, 7.1→7.2 | 해소 | YAML `state: changed`. 7.1에서 행이 빠지고 7.2 첫 행(1301행)으로 옮겨짐. 근거 열에 문서 이력 추가, citations `bucket-quota-history` 추가. 날짜는 아래 5.1 참조 |
| 2 | L3 "빈 템플릿" | 해소 | 2.9 표(357행), 7.1, YAML, citations `generate-cli-skeleton.supports_courseware`가 "출력 형식을 보여 주는 샘플 JSON". CLI 참조 "returns a sample output JSON for that command"와 일치 |
| 3 | L4(비권장) 2.7 `getBucketLocation` | 해소 | 263-265행이 `s3Client.headBucket(...).bucketRegion()`. 아래 5.3 참조 |
| 4 | L3 2.5 403 주석 | 해소 | "버킷은 있지만 이 자격 증명에 접근 권한이 없다(다른 AWS 계정 소유일 수 있다)". HeadBucket 문서 "If the bucket doesn't exist or you don't have permission to access it … 400 … 403 … 404"와 어긋나지 않음 |
| 5 | L3 boto3 스레드 "만들어야" | 해소 | 2.8(333행)과 7.4 행, citations claim이 "권장". 문서 "It's recommended to create a new Resource for each thread or process"와 일치 |
| 6 | L7 YAML "최신 서비스 기능" | 해소 | "더 새로운 서비스 기능" |
| 7 | L2 3.2 일관성 문장 근거 없음 | 해소 | 402행이 "모듈 5 3.2절에서 다룹니다" 한 줄. M05 ko·en 104행 `3.2 데이터 일관성 모델 🆕` / `3.2 Data Consistency Model 🆕`이 있음 |
| 8 | R2 2.1 Object Ownership 표 중복 | 해소 | 3행 표와 기본값 설명이 빠지고 72행 한 단락(모듈 5 4.4절 참조 + 400 `AccessControlListNotSupported`)만 남음. M05 362행 `4.4 S3 Object Ownership과 ACL 기본 비활성화`가 있음. 단락 내용은 about-object-ownership 문서와 일치. 2.7 아래의 `GetBucketLocation` 단락은 예제가 대체한 호출의 이유라 남긴 것이 타당함 |
| 9 | R3 반복 4문장 | 해소 | 6.1 표 뒤 HTTPS 문장, 6.3 끝 HTTPS 문장, 6.4 스켈레톤 문장, 3.3 최소 5MiB 문장이 ko·en에서 모두 빠짐. 3.3 표의 "5MiB~5GiB, 마지막 파트 최소 크기 제한 없음"은 qfacts와 일치 |
| 10 | R7 "아래 페이지로 통합" 두 문장 | 해소 | 5.1·6.5에서 빠짐 |
| 11 | R8 메서드 나열·.NET 불릿 | 해소 | 3.9는 `responseCacheControl`·`responseContentDisposition` 등 + API 문서 안내, 5.2는 `listBucketsPaginator`·`listObjectsV2Paginator` 예시, 2.6 .NET 불릿 2개(`S3Region`, `us-east-1`). 두 불릿 모두 net-dg-v4 "Changes specific to S3"와 일치. 7.4 .NET 행도 같은 범위로 줄어듦 |
| 12 | R6(간접) "7가지", "대표 활용" | 해소 | 5.6 표가 한 열(🆕 유지), 5.1 첫 문장 교체. 다만 교체한 5.1 문장이 바로 뒤 문장과 겹침(새 권고 A1) |

## 5. 수정으로 새로 확인한 것

### 5.1 버킷 한도 문서 이력 날짜

S3 사용자 안내서 문서 이력을 `search_table`로 다시 읽었습니다. "Earlier updates" 표의 열 순서는 `Change | Description | Date`입니다.

| 행 | 날짜 |
|---|---|
| Bucket limit increase ("By default, customers can create up to 100 buckets in their AWS account. Customers who need additional buckets can increase that limit by submitting a service limit increase.") | **August 4, 2015** |
| AWS CloudTrail integration | September 1, 2015 |

**실제 날짜는 2015년 8월 4일입니다.** 이전 보고서의 2015-09-01은 인접 행(CloudTrail) 날짜를 잘못 읽은 것이고, builder의 정정이 맞습니다. 본문 7.2(ko·en 1301행), YAML `bucket-quota-100-1000` detail, citations `bucket-quota-history`의 claim·section·recheck_note가 모두 8월 4일로 적혀 있어 문서와 맞습니다.

재분류 결론(`changed`)도 그대로 유효합니다. 같은 표에는 "Amazon S3 now automatically approves bucket quota increases up to 1,000 buckets"(2024년 9월 30일) 행도 있습니다. 교재의 "최대 1,000개" 서술과 닿는 기록이지만 본문은 1,000개를 확인했다고 쓰지 않으므로 고칠 필요는 없습니다(참고 N3).

### 5.2 N장 ↔ deprecations 양방향 1:1, 상태-절 대응

| 절 | 행 수(ko·en) | deprecations | 대응 |
|---|---|---|---|
| 7.1 | 9 | `incorrect` 9: headbucket-400-other-region, dotnet-bucket-name-underscore, versioning-status-disabled, waiter-translation-error, website-endpoint-https-scheme, aws-s3-website-command-tier, java-switch-fallthrough, python-get-object-var-mismatch, object-lambda-var-mismatch | 1:1 |
| 7.2 | 9 | `changed` 9: bucket-quota-100-1000, multipart-max-object-5tb, dotnet-s3region-eu, dotnet-canned-acl-publicread, dotnet-sync-methods, cors-xml-only, batch-ops-seven-operations, presign-sigv2-query-params, docs-dev-path-links | 1:1 |
| 7.3 | 6 | `discouraged` 5(object lambda, boto3 resource, list_objects paginator, RRS, GetBucketLocation) + `ended` 1(Java 1.x) | 1:1 |

C3 통과. 버킷 한도는 `changed`로 바뀌어 7.2에 있으므로 상태-절 대응이 맞습니다. 합계 (24, 9, 9, 5, 1)은 builder 보고서·cross-module-notes M06-1의 수치와 같습니다.

### 5.3 `headBucket().bucketRegion()` 교체

- Java 2.x `HeadBucketResponse` 클래스에 `final String bucketRegion()`("The Region that the bucket is located")이 있습니다. 범용 버킷에서도 쓰는 메서드입니다(디렉터리 버킷 전용 표시는 `bucketArn`·`bucketLocationType`·`bucketLocationName`에만 있음).
- `S3Client.headBucket(HeadBucketRequest)`는 2.4절 시그니처(146행)와 같습니다.
- `GetBucketLocation` 문서: "Using the GetBucketLocation operation is no longer a best practice. To return the Region that a bucket resides in, we recommend that you use the HeadBucket operation instead. For backward compatibility, Amazon S3 continues to support the GetBucketLocation operation." 본문 단락과 일치합니다. "`us-east-1` 버킷의 `LocationConstraint`는 `null`"도 문서 "Buckets in Region us-east-1 have a LocationConstraint of null"과 일치합니다.
- 7.3 `GetBucketLocation` 행의 대체 "`HeadBucket` 응답의 `x-amz-bucket-region` 헤더"는 HeadBucket Response Syntax와 일치합니다.
- import 문을 쓰지 않은 것은 같은 모듈의 다른 2.x 예제와 같은 방식이라 문제로 보지 않습니다.

### 5.4 MFADelete 필드명과 "AWS CLI 출력" 한정

builder가 "SDK 출력은 조회하지 않아 CLI로 한정했다"고 적었습니다. 2.9 예제가 `aws s3api … --generate-cli-skeleton output`이므로 CLI로 한정한 서술이 문서 범위와 맞고 과장이 아닙니다(L3 없음).

### 5.5 Java 1.x 지원 종료 표시(L4)

본문의 1.x 등장 다섯 곳(ko·en 253, 268 출처, 411, 582, 897행)과 7.3 행(1315행) 모두 지원 종료나 "1.x 문법"을 밝히고 2.x 코드나 대체 수단을 둡니다. 첫 등장(2.7)에 날짜·대체·출처가 있습니다. L4 통과.

### 5.6 그 밖의 바뀐 절

- 2.8 boto3 리소스 waiter `bucket.wait_until_exists()`는 문서의 Waiters 절과 일치합니다.
- 5.2 `S3Client`에 `listBucketsPaginator`·`listObjectsV2Paginator`·`headBucket`이 있습니다.
- 5.6 지원 작업 11가지는 batch-ops-operations 목차(Copy objects, Compute checksums, Delete all object tags, Invoke AWS Lambda function, Replace all object tags, Replace ACL, Restore objects, Update object encryption, Replicating existing objects with Batch Replication, Object Lock retention, Object Lock legal hold)와 일치합니다.
- 5.1 RRS 서술("We recommend not using this storage class. The S3 Standard storage class is more cost-effective.")과 6.1·6.3·6.4·6.5 남은 서술은 문서와 일치합니다. MFA Delete를 콘솔에서 켤 수 없다는 2.9 서술은 MultiFactorAuthenticationDelete 문서 "you cannot enable MFA Delete using the AWS Management Console"과 일치합니다.
- ko·en: 바뀐 줄을 한 줄씩 대조했고 사실·수치·URL 차이가 없습니다(L6 없음). 날짜 없는 "최신·최근·새로운·이제"는 바뀐 절에 없습니다(859행 "최신"은 `sync` 문서의 비교 서술). 목차·표기 설명·7장 밖에 "교재·슬라이드·강사 노트·책에는"이 없습니다(R6 없음).

## 6. 발견

### 6.1 차단

없음.

### 6.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | R3 | ko:868, en:868 (5.1 "스토리지 클래스 전환 예시"). 같은 절 873행 | "스토리지 클래스 전환에 Reduced Redundancy Storage(RRS)를 대상으로 쓰는 것은 권장되지 않습니다. **현재 AWS는 RRS 사용을 권장하지 않습니다.**" / 표 "AWS 입장 \| 사용하지 않도록 권장" | 수정 1차에서 첫 문장을 바꾸면서 같은 사실이 연속 두 문장과 바로 아래 표 행에 세 번 나옵니다. 문서 원문은 "We recommend not using this storage class"(https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) | 868행을 한 문장으로 합칩니다. 예: ko "문서는 Reduced Redundancy Storage(RRS)를 쓰지 않도록 권장하므로 스토리지 클래스 전환 대상으로도 쓰지 않습니다." en "The documentation recommends not using Reduced Redundancy Storage (RRS), so do not use it as a storage class transition target either." 표 행은 그대로 둡니다 |

### 6.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | L3(판단 보류) | ko:353·356, en:353·356 (2.9 표) | 머리글 "흔한 오해 \| 실제 동작" 아래 `"MFADelete": "Disabled"` 행 | 수정 후 이 행의 설명은 "필드 이름과 값은 유효하고, 구성한 적이 없으면 반환되지 않음"입니다. "흔한 오해" 머리글 아래 있어 필드 자체가 틀렸다고 읽힐 여지가 조금 남습니다. "미설정 버킷에서도 이 값이 나온다"는 오해로 읽으면 맞는 배치라 보류 | 머리글을 "스켈레톤 출력 항목 \| 실제 동작"으로 바꾸는 것을 고려(헤딩이 아니라 표 머리글이라 앵커 영향 없음, ko·en 함께) |
| 참고 | L7 | ko:411, en:411 (3.2 표) | "Java 2.x(Java 1.x는 2025년 12월 31일 지원 종료)" | 이 절의 출처 줄은 upload-objects만 답니다. 지원 종료 근거는 첫 등장인 2.7 출처 줄(268행)에 있어 규칙(3-1 "처음 등장하는 곳에 출처")은 지킵니다 | 원하면 3.2 출처 줄에 Java 1.x 지원 종료 문서를 덧붙입니다(선택) |
| 참고 | L7 | `citations/M06.json` `bucket-quota-history` `corrects_courseware` | "교재가 말하는 '최대 1,000개'는 이 항목에 나오지 않는다" | 2015-08-04 항목에 대해서는 맞습니다. 같은 문서 이력의 2024-09-30 항목 "Amazon S3 now automatically approves bucket quota increases up to 1,000 buckets"가 1,000개 수치를 기록합니다(https://docs.aws.amazon.com/AmazonS3/latest/userguide/WhatsNew.html) | 다음 재검증 때 이 항목을 `recheck_note`에 적어 두면 교재의 1,000개 서술의 배경을 추적하기 쉽습니다. 본문 수정은 필요 없음 |
| 참고 | L7 | `deprecations/M06.yaml` `versioning-status-disabled` `evidence` | `evidence: …API_PutBucketVersioning.html` | detail은 CLI 출력의 `MFADelete` 필드를 근거로 삼는데 evidence에는 API 참조만 있습니다. citations `cli-get-bucket-versioning`과 7.1 근거 열에는 CLI 참조가 있어 추적은 됩니다 | evidence가 URL 하나만 받는 형식이면 그대로 둡니다 |
| 참고 | C2 | README, M16 2.1 표 M06 행 | 문서 (26, 10, 11, 4, 1) / deprecations (24, 9, 9, 5, 1) | `check_consistency.py` | M16 재집계 때 맞춥니다. cross-module-notes M06-1에 수치가 갱신되어 있음 |
| 참고 | L6(형식) | en:1292 (7.1), en:1181 (6.4) | "The first sentence of the instructor notes" / `website` 문장에 굵게 표시 없음 | ko 1292행은 "강사 노트의 서술", ko 1181행은 굵게 표시. 이번 수정 전부터 있던 차이이고 사실 차이는 없음 | 윤문 단계에서 ko 표현에 맞춰도 됩니다 |

## 7. 검증 불가

없음. 6.1과 3.x의 지식 센터 링크 2개(`aws.amazon.com/premiumsupport/knowledge-center/…`)는 이번 curl에서 301 뒤 `repost.aws`가 403을 돌려줬지만, 본문이 "URL 생존만 확인"이라고 밝힌 참고 링크이고 `validate.py` 링크 검사(3번)는 통과했습니다. 내용 대조 대상이 아니라 검증 불가로 올리지 않았습니다.

## 8. 판단 보류

| 항목 | 이유 | 의견 |
|---|---|---|
| 2.9 표 머리글 "흔한 오해"와 `MFADelete` 행 (참고 L3) | 오해의 대상을 "필드가 틀렸다"로 읽을지 "미설정 버킷에서도 나온다"로 읽을지에 따라 판단이 갈림 | 머리글 교체를 권하지만 사실 오류는 아님 |
| 이전 보고서의 판단 보류(2.3 "HTTP GET이 반환하는 헤더", `dotnet-sync-methods` 상태) | 바뀐 절 밖이고 `dotnet-sync-methods`는 상태 유지로 결정됨 | 이번 범위에서 다시 판단하지 않음 |

## 9. 사용자 판단이 필요한 항목

| 항목 | 선택지 | 의견 |
|---|---|---|
| 남은 권고 A1(5.1 RRS 중복 문장) | 지금 고침 / 윤문 단계로 넘김 | 판정이 PASS라 자율 진행 방침상 더 고치지 않고 "남은 권고"로 기록하면 됩니다. 윤문(묶음 7~12) 때 같이 처리하는 편이 자연스럽습니다 |
