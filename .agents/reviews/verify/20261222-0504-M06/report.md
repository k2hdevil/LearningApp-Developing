# M06 검증 보고서 (content-verifier)

## 1. 대상

| 항목 | 값 |
|---|---|
| 대상 | M06 스토리지 작업 처리 (`webapp/public/content/M06-Storage2_Summary.md`, `webapp/public/content/en/M06-Storage2_Summary.md`) |
| 대장 | `pipeline/facts/citations/M06.json`(48건), `pipeline/facts/deprecations/M06.yaml`(24건) |
| 범위 | 전체 (ko·en 전체, 절차 1~4. 5단계 문체는 윤문 전이라 생략) |
| 기준 커밋 | `b25cd51` (builder 재검증 커밋, `git log -1 --format=%h`). 비교 기준 `b85e5e6` |
| builder 보고서 | `.agents/tasks/builder/20261222-0450-M06-revalidation.md` (읽었으나 판정은 직접 조회로 함) |
| 다시 읽은 출처 | 본문·대장의 문서 URL 47개 전부(내용을 읽음: MCP 또는 같은 페이지 curl 원문). tier2 링크 3개(지식 센터 2, 블로그 1)와 교재 `dev/` 경로 3개는 리다이렉트·생존만 확인. 판정 근거로 문서 3개를 더 읽음(`cli/latest/reference/s3api/get-bucket-versioning.html`, `java/api/.../HeadBucketResponse.html`, `AmazonS3/latest/API/API_Owner.html`) |

모듈 범위(학습 목표 기준): 프로그래밍 방식의 버킷·객체 CRUD, 대용량·대량 파일 처리(멀티파트, `aws s3` 복사·동기화, 배치 작업, 페이지 매김), 미리 서명된 URL로 임시 액세스 부여, 정적 웹 사이트 호스팅과 CORS, 이벤트 알림. 모듈 5(S3 기본 개념, SDK·CLI 구성)와 경계가 맞닿아 있습니다.

## 2. 판정

**FAIL (차단 2)** · 권고 12 · 참고 9

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M06-Storage2_Summary` | 통과(ko·en). 9번 경고 8건: `AWS SDK for Java 1.x` 본문 등장(ko 4, en 4). 표시 여부는 아래 L4에서 확인 |
| `python3 pipeline/check_parity.py M06-Storage2_Summary` | 일치(불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 16건, 모두 README·M16 집계(지시에 따라 `참고`). M06 몫은 M16 2.1 표 M06 행 문서 (26, 10, 11, 4, 1) / deprecations (24, 10, 8, 5, 1), ko·en 각 1건 |

게이트 9번은 `AWS SDK for Java 1.x` 문자열만 찾으므로 3.2 표의 "Java v1/v2"는 잡지 못했습니다(차단 B2).

## 4. 발견

### 4.1 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L1 | ko:367, en:367 (2.9 표). ko:1309, en:1309 (7.1 행). `deprecations/M06.yaml`:172-177 (`versioning-status-disabled`). `citations/M06.json` `versioning-status`의 `corrects_courseware` | "`"MFADelete"` → 필드 이름은 **`MfaDelete`** 입니다" / "필드 이름은 **`MfaDelete`**" / "필드 이름도 MFADelete 가 아니라 MfaDelete 입니다" | AWS CLI `get-bucket-versioning` 참조의 Output 절은 필드를 `MFADelete -> (string)`(값 `Enabled`·`Disabled`, MFA Delete를 구성한 적이 있을 때만 반환)로 적습니다: https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-versioning.html . `PutBucketVersioning` API 참조도 Request Body 요소 이름을 `MFADelete`로, XML 구문만 `<MfaDelete>`로 적습니다: https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html | 2.9 예제는 `aws s3api ... --generate-cli-skeleton output`의 JSON 출력이므로 그 맥락에서 `MFADelete`가 맞고 값 `Disabled`도 유효합니다. 표 행을 "`"MFADelete"` → CLI·SDK 출력 필드 이름은 `MFADelete`이고 값은 `Enabled`·`Disabled`. MFA Delete를 구성한 적이 없으면 이 필드는 반환되지 않음. REST API XML 요소 이름은 `MfaDelete`"로 고칩니다. 7.1 행과 YAML `detail`·`replacement`, citations `corrects_courseware`에서 "필드 이름이 틀렸다"는 교정을 빼고, 교재 오류는 `"Status": "Disabled"`(유효값은 `Enabled`·`Suspended`)만 남깁니다. 새 근거(CLI 참조 페이지, tier1)를 citations에 추가하고 2.9 출처 줄에 답니다. 상태 `incorrect`는 유지 가능 |
| 차단 | L4 | ko:422, en:422 (3.2 업로드 경로 표) | "5TB보다 큰 파일 \| Java v1/v2, Python 또는 AWS CLI SDK의 **S3 Transfer Manager** 사용 🆕" | AWS SDK for Java 1.x는 2025-12-31 지원 종료(`deprecations` `java-sdk-v1-examples`, `ended`): https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/getting-started.html . 원문은 "use the S3 Transfer Manager in the Java v1/v2, Python, or AWS CLI SDKs"(https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html) | 지원 종료 SDK를 현재 선택지처럼 나열합니다. "Java 2.x(1.x는 2025년 12월 31일 지원 종료), Python, AWS CLI의 S3 Transfer Manager 사용"처럼 그 자리에 표시하거나 v1을 뺍니다. en도 같은 방식. citations `single-put-and-object-size`의 claim은 문서 원문 요약이므로 그대로 두고 `recheck_note`에 본문 처리를 적습니다 |

### 4.2 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L7 | `deprecations/M06.yaml`:19 (`bucket-quota-100-1000`, `state: incorrect`), ko·en:1306 (7.1 행) | "교재는 '기본값으로 최대 100개 … 최대 1,000개'라고 기재합니다" → `incorrect` | S3 문서 이력 2015-09-01 "Bucket limit increase … By default, customers can create up to 100 buckets in their AWS account. Customers who need additional buckets can increase that limit by submitting a service limit increase": https://docs.aws.amazon.com/AmazonS3/latest/userguide/WhatsNew.html . 교재 서술은 당시 사실이었고 기본값이 10,000으로 바뀐 것 | `state`를 `changed`로 바꾸고 행을 7.1에서 7.2로 옮깁니다(근거 열에 문서 이력 추가). 집계가 incorrect 10→9, changed 8→9로 바뀌므로 cross-module-notes M06-1의 수치도 함께 고칩니다 |
| 권고 | L3 | ko:368, en:368 (2.9 표). ko·en:1309. `deprecations/M06.yaml`:175-177 | "`--generate-cli-skeleton`은 … **빈 템플릿**을 생성해 표시합니다" / "스켈레톤은 빈 템플릿" | CLI 참조: "If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command"(https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-versioning.html). 사용자 안내서: "generates and displays a parameter template"(https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-skeleton.html). 두 문서 모두 "빈(empty)"이라고 하지 않음 | "실제 버킷 상태가 아니라 명령의 출력 형식을 보여 주는 샘플 JSON(파라미터 템플릿)"으로 바꿉니다 |
| 권고 | L4(비권장) | ko:266-277, en:266-277 (2.7 Java 2.x 예제) | `s3Client.getBucketLocation(locationRequest).locationConstraintAsString()` | `GetBucketLocation`은 이 모듈에서 `discouraged`(`get-bucket-location-best-practice`)이고 문서는 `HeadBucket`을 권장: https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLocation.html . 2.x `HeadBucketResponse`에 `bucketRegion()`이 있음: https://docs.aws.amazon.com/java/api/latest/software/amazon/awssdk/services/s3/model/HeadBucketResponse.html | `content-rules` 3-1의 비권장 규칙(본문 주 경로에서 빼고 주의로 남김)에 따라, 2.x 예제의 리전 확인을 `s3Client.headBucket(...).bucketRegion()`으로 바꾸고 `GetBucketLocation`은 281행 주의 문단에만 남깁니다 |
| 권고 | L3 | ko:216-219, en:216-219 (2.5 Python 주석) | "403 오류 코드를 받으면 해당 이름의 버킷이 다른 AWS 계정에 존재한다" | `HeadBucket`은 버킷이 없거나 권한이 없을 때 400·403·404를 일반 코드로 반환: https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html . 같은 문서 2.3(ko:137-139)과도 어긋남 | 주석을 "버킷은 있지만 이 자격 증명에 접근 권한이 없다(다른 계정 소유일 수 있다)"로 바꿉니다 |
| 권고 | L3 | ko:345, ko:1363, en:345, en:1363 | "각 스레드마다 새로 만들어야 합니다" / "스레드마다 새로 생성해야 함" | "Resource instances are not thread safe and should not be shared across threads or processes. … It's recommended to create a new Resource for each thread or process": https://docs.aws.amazon.com/boto3/latest/guide/resources.html | "스레드·프로세스마다 새로 만들도록 권장합니다"로 맞춥니다 |
| 권고 | L7 | `deprecations/M06.yaml`:95 (`boto3-resource-interface-m06`) | "최신 서비스 기능은 클라이언트 인터페이스로 제공됩니다" | 문서 표현은 "newer service features"이고 본문 3.8과 citations는 이미 "더 새로운 서비스 기능"으로 고침(https://docs.aws.amazon.com/boto3/latest/guide/resources.html) | YAML `detail`도 "더 새로운 서비스 기능"으로 바꿉니다(M16 재집계 때 옮겨 적히는 문구) |
| 권고 | L2 | ko:413, en:413 (3.2) | "Amazon S3는 **강력한 쓰기 후 읽기 일관성**을 제공합니다 … 나열 작업에도 강력한 일관성을 제공합니다." | 3.2 출처 줄(upload-objects, mpuoverview, mpu-abort)과 citations 어디에도 일관성 근거가 없음. 서술 자체는 M05가 근거를 갖고 다룸(`M05-Storage1_Summary.md`에 6곳) | 교재 원문 서술이고 사실은 맞으므로 차단으로 올리지 않았습니다. M05 해당 절로 상호 참조 한 줄로 줄이거나, S3 일관성 모델 문서를 조회해 citations와 출처 줄을 답니다 |
| 권고 | R2 | ko:72-78, en:72-78 (2.1 Object Ownership 설명과 3행 표). ko:281 | Object Ownership 기본값·3가지 설정 표, `GetBucketLocation` 비권장 설명 | `M05-Storage1_Summary.md` 4.4(362행 근처)가 같은 표를 자세히 다루고, 579행 참고가 `GetBucketLocation` 비권장을 설명 | 2.1은 "ACL은 신규 버킷에서 기본 비활성화(모듈 5 4.4절)" 한 줄과 상호 참조로 줄이고 400 `AccessControlListNotSupported` 문장만 남깁니다(약 10줄 감소) |
| 권고 | R3 | ko:1138 (6.1 표 바로 뒤), ko:1188 (6.3 끝), ko:1198 (6.4), ko:475 (3.3). en 같은 줄 | "HTTPS가 필요하면 Amplify Hosting 또는 CloudFront를 씁니다 …" / "정리하면, … HTTPS가 필요하면 6.1절의 …" / "참고로 `aws s3` 같은 사용자 지정 명령은 `--generate-cli-skeleton`을 지원하지 않는데 …" / "파트로 분할할 때 각 파트는 … 최소 5MiB …" | 바로 앞 표(6.1), 6.1절, 2.9의 스켈레톤 소절, 3.3 표의 "파트 크기" 행이 같은 사실을 이미 적음 | 네 문장을 지웁니다. 6.3 끝 문장은 "정리하면" 앞부분(퍼블릭 읽기는 차단 해제가 필요)만 남겨도 됩니다(약 4줄 감소) |
| 권고 | R7 | ko:892, ko:1258 (en:892, en:1258) | "스토리지 클래스 관련 내용은 아래 사용자 안내서 페이지로 통합되어 있습니다." / "CORS 관련 내용은 아래 사용자 안내서 페이지에 있습니다." | 교재의 옛 `dev/` 링크를 대조하던 문장의 흔적. 대조는 7.2 "문서 링크 경로" 행에 이미 있음 | 두 문장을 지웁니다 |
| 권고 | R8 | ko:595, ko:912, ko:244-249 (en 같은 줄) | 2.x `GetObjectRequest.Builder` 메서드 14개 나열 / `S3Client` 메서드 12개 나열 / SDK for .NET V4의 S3 변경 4개 불릿(`S3Region` 정리, SigV4, `us-east-1` 클라이언트, `GetACL`·`PutACL`) | 예제가 쓰는 것은 `responseCacheControl`·`responseContentDisposition`, `listBucketsPaginator`·`listObjectsV2Paginator` 정도. .NET 불릿 중 예제와 닿는 것은 `S3Region` 하나 | 메서드 나열은 예제에 쓰는 것과 "등"으로 줄이고 API 문서 링크로 대신합니다. .NET 불릿은 `S3Region`·`us-east-1` 두 개만 남깁니다(약 5줄 감소) |
| 권고 | R6(간접) | ko:1086, ko:881 (en:1086 "Among the seven commonly listed", en:881 "often cited as the representative use") | "\| 작업 \| 자주 소개되는 7가지에 포함 \|" / "복사 작업의 대표 활용으로 스토리지 클래스 전환을 꼽지만" | "7가지"와 "대표 활용"은 교재 서술을 가리키는 대조입니다. 교재가 없는 독자에게는 무엇이 7가지인지 알 수 없음. 대조는 7.2 "배치 작업 지원 작업"·7.3 RRS 행에 이미 있음(`pipeline/HANDOFF-tone-rewrite.md` 1장) | "교재"라는 단어가 없어 차단으로 올리지 않았습니다. 5.6 표는 두 번째 열을 빼고 11가지를 한 열로 나열(🆕 표시는 그대로)합니다. 5.1 첫 문장은 "스토리지 클래스 전환에 RRS를 대상으로 쓰는 것은 권장되지 않습니다"로 바꿉니다 |

### 4.3 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README, M16 2.1 표 | M06 행 문서 (26, 10, 11, 4, 1) / deprecations (24, 10, 8, 5, 1) | `check_consistency.py` | M16 재집계 때 맞춤. cross-module-notes M06-1에 이미 있음. 권고 L7(버킷 한도 재분류)을 반영하면 수치가 (24, 9, 9, 5, 1)로 바뀜 |
| 참고 | L1(판단 보류) | ko:132, en:132 (2.3) | "HTTP GET이 반환하는 헤더를 반환합니다" | 현재 HeadBucket API 문서에 이 문장이 없음(https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html). `HeadObject`에는 맞는 설명 | 교재 원문으로 보이며 틀렸다고 판정할 근거도 없어 보류. 문장을 빼거나 "HEAD 요청이므로 본문이 없다"로 줄이는 것을 고려 |
| 참고 | L3 | ko:139, en:139, citations `headbucket` claim | "버킷 정책과 무관하게" / "regardless of the bucket policy" | 원문은 "regardless of the permissions on the bucket" | "버킷 권한과 관계없이"가 원문에 더 가깝습니다 |
| 참고 | 판단 보류 | `deprecations/M06.yaml`:152 (`dotnet-sync-methods`, `changed`), ko·en:1324 | ".NET 동기 메서드 … 변경" | 지원 플랫폼 문서는 .NET Framework 4.7.2 빌드에서 동기 호출을 지원(https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-supported-platforms.html). 교재 예제가 어느 대상 프레임워크를 전제했는지 알 수 없어 `changed`·`incorrect`·미등재 중 무엇이 맞는지 정하지 못함 | 현 상태 유지. 교재가 .NET Core·.NET 계열을 전제했다면 당시에도 비동기만 지원했으므로 `incorrect`가 맞을 수 있음 |
| 참고 | — | ko:465-477, ko:1380 | 48.8TiB와 50TB를 판별하지 못했다는 N.5 | qfacts: 업로드당 최대 10,000파트, 파트 최대 5GiB(https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html) | 10,000 × 5GiB = 50,000GiB ≈ 48.83TiB라는 계산은 표의 두 값에서 바로 나옵니다. 문서 해석이 아니라 계산으로만 덧붙일 수 있음(선택) |
| 참고 | L7 | `deprecations/M06.yaml`:285 (`java-switch-fallthrough`) | `evidence: …API_HeadBucket.html` | 7.1 행은 근거를 "—"로 두고 7.5로 보냄 | YAML 형식상 evidence가 필요하면 그대로 두어도 됨 |
| 참고 | R6(간접) | ko:362, ko:285 (en 같은 줄) | "… 로 오해하기 쉽지만" / "버킷 생성 코드에서 흔히 마주치는 네 가지 문제" | 교재 코드·출력을 가리키는 재구성 문장. 2026-09 톤 재작성 때 의도한 형태로 보임 | 고치지 않아도 됩니다 |
| 참고 | — | `.agents/tasks/cross-module-notes.md` M06-1, M06-2 | builder가 추가한 행 | M06-2의 `using-presigned-url.html` 제목 변경(Download and upload objects with presigned URLs)과 지식 센터 301 → repost.aws를 직접 확인함 | 두 행 모두 타당. M06-1은 위 L7 반영 시 수치 갱신 필요 |
| 참고 | — | ko·en 전체 | 액세스 키 예시 5~8번째 문자 `#` 마스킹 | `AKIA`·`ASIA`·`aws_access_key_id` 검색 0건 | M06에는 액세스 키 예시가 없어 해당 없음 |

## 5. 그 밖에 확인한 것 (문제 없음)

- **partial 10건 전·후**: 모두 문서와 일치합니다. HeadBucket 헤더(범용: region·access-point-alias, 디렉터리 전용 3개), .NET 비동기(.NET 8 이상·.NET Standard 2.0·폴백 경고·Framework 4.7.2·Xamarin/MAUI·`TransferUtility`), Object Lambda 디렉터리 버킷 미지원(GetObject API 문서), 미리 서명된 URL(bearer 토큰 권장, `s3:signatureAge`의 SigV4 범위, 제목 변경), 정적 호스팅(클라이언트 측 스크립트 포함 가능, Amplify Hosting 권장 한 가지), CORS(JSON·XML 예제 모두 제공), RRS 미지정 업로드 조건, 이벤트 유형 5종, 지식 센터 301 뒤 200, boto3 "newer service features".
- **새 🆕 7건**: 계정 리전 네임스페이스(권장 표현 "We recommend creating buckets in your account regional namespace" 확인, 날짜 없이 씀), MFA Delete 범위, 문서 이력 2025-12-02(5TB→50TB), `aws s3` 멀티파트 자동 처리, 버킷 기본 스토리지 클래스(문서 이력 2026-11-29), 이벤트 유형 5종, `GetBucketLocation` 비권장. 모두 조회한 문서와 일치하고 "교재 이후" 단정이 없습니다.
- **deprecations 26→24**: `changed`에서 뺀 3건(정적 호스팅 + 퍼블릭 읽기, `ListBuckets` 전체 반환, 이벤트 트리거 범위)은 모두 지금도 참인 교재 서술이라 자율 진행 표 방침에 맞고 7.4로 옮겨졌습니다. `discouraged` 신규 1건(`get-bucket-location-best-practice`)은 문서 "no longer a best practice … we recommend that you use the HeadBucket"로 뒷받침됩니다.
- **N장 ↔ deprecations**: 7.1 10행 = `incorrect` 10, 7.2 8행 = `changed` 8, 7.3 6행 = `discouraged` 5 + `ended` 1. 양방향 1:1이고 상태-절 대응도 맞습니다(C3 통과). 단 버킷 한도 항목의 상태 분류는 위 권고 L7 참조.
- **`ended` 1건(Java SDK 1.x)**: 근거 강함(문서 첫머리 "reached end-of-support on December 31, 2025"). 첫 등장 2.7에 날짜·대체·출처, 3.9·5.2는 "1.x 문법" 표시 후 2.x 코드, 7.3 행 있음. 3.2 표 한 곳만 빠짐(차단 B2).
- **수치·기본값**: 버킷 한도 10,000·조회 리전, 단일 PUT 5GB·콘솔 160GB·멀티파트 50TB/48.8TiB·파트 5MiB~5GiB·10,000파트·목록 1,000, 100MB 권장 기준, `AbortIncompleteMultipartUpload` 범위·조기 삭제 요금 없음, waiter 5초·20회, 미리 서명된 URL 콘솔 1분~12시간·CLI·SDK 7일·AssumeRole 기본 1시간·EC2 약 6시간, `--expires-in` 3600·604800초, `DeleteObjects` 1,000키·quiet 모드·MFA, `ListBuckets` 1~10000·기본 페이지 10,000, CORS 규칙 100개·와일드카드 1개, 이벤트 메시지 64KB, 버전 관리 15분 대기, 퍼블릭 액세스 차단 4설정·S3.8, 배치 작업 11가지·매니페스트 4가지·완료 보고서 SSE-S3, SSE-S3 기본 암호화. 모두 일치합니다.
- **ko·en**: 줄 단위 숫자 대조에서 차이는 월 이름 표기뿐이고, 표·문장 구조도 1:1입니다(L6 없음).
- **시점어·응답 코드**: 날짜 없는 "최신·최근·새로운"은 본문에 없고("더 새로운 서비스 기능", "새 콘솔"은 문서 원문 표현), 리다이렉트는 "301 뒤 200"·"이동합니다"로 씁니다. 지난 날짜를 미래형으로 쓴 곳 없음(L5 없음).
- **본문 교재 대조 문구(R6 명시형)**: 목차·표기 설명·7장 밖에 "교재", "슬라이드", "강사 노트", "책에는"이 없습니다.
- **제목·상호 참조**: `navigationTree.js` `title`과 두 H1, README 모듈 표 일치(C6). 본문 상호 참조 2.3·4.2·6.1·6.2·7.5 앵커와 내용 일치(C7). 검증일 2026-12-22로 표기 설명·citations `verified_on`·`rechecked_on`·deprecations `verified_on`이 같음(C5).

## 6. 검증 불가

없음. 지식 센터 링크 2개와 Object Lambda 발표 블로그는 본문이 "URL 생존만 확인"이라고 밝힌 참고 링크라 내용 대조 대상이 아닙니다(301 뒤 200, 200 확인).

## 7. 판단 보류

| 항목 | 이유 |
|---|---|
| 2.3 "HTTP GET이 반환하는 헤더를 반환" (ko:132) | 현재 문서에 없고 반박하는 문장도 없음 |
| `dotnet-sync-methods`의 상태 | 교재 예제의 대상 프레임워크를 알 수 없음 |
| 3.2 강력한 일관성 문장의 L2 등급 | 교재 원문이고 사실은 맞아 권고로 둠 |

## 8. 사용자 판단이 필요한 항목 (메인 에이전트가 "자율 진행" 표로 정할 것)

| 항목 | 선택지 | 의견 |
|---|---|---|
| 버킷 한도 `incorrect` → `changed` 재분류 | 재분류 / 유지 | 재분류. 문서 이력 2015-09-01이 교재의 100개 서술을 당시 사실로 확인합니다. 차단 수정 때 권고를 같이 반영하는 방침에 해당하며 M16 집계가 (24, 9, 9, 5, 1)로 바뀝니다 |
| `versioning-status-disabled` 범위 축소 | `incorrect` 유지하고 내용만 고침 / 항목 삭제 | 유지하고 내용만 고침. `"Status": "Disabled"`는 여전히 유효값이 아니라 교재 오류가 남습니다 |
| 2.7 Java 예제의 `getBucketLocation` 교체 | `headBucket().bucketRegion()`으로 교체 / 그대로 두고 주의만 | 교체. `discouraged` 항목을 주 경로에서 빼는 기존 규칙에 맞습니다 |
| `dotnet-sync-methods` 상태 | 유지 / `incorrect` | 유지(판단 보류). 근거가 생기기 전에는 바꾸지 않는 편이 안전합니다 |
