# M05 재검증 보고서 (content-verifier, 수정 1차 뒤)

## 1. 대상·범위·기준

| 항목 | 값 |
|---|---|
| 대상 | M05 스토리지 시작하기. `webapp/public/content/M05-Storage1_Summary.md`(ko), `webapp/public/content/en/M05-Storage1_Summary.md`(en), `pipeline/facts/citations/M05.json`, `pipeline/facts/deprecations/M05.yaml` |
| 범위 | `바뀐 절만`. `git diff 5666366..e9b60ea`에 나온 하위 절(2.1, 3.5 헤딩, 3.6 근거 기록, 5.1, 5.2, 5.3 헤딩, 7.1, 7.2, 7.3 Boto3, 7.5, 8.1~8.5)과 그 절이 인용한 출처. 같은 H2 안에서 바뀌지 않은 3.1도 내구성 정정과 맞물려 함께 봄. 문체 잔존(절차 5)은 윤문 전이라 생략 |
| 기준 커밋 | `e9b60ea`(builder 수정 1차). 검증 시점 HEAD는 `599c25a`(M07 커밋)이며 `e9b60ea..HEAD` 사이에 M05 파일 4개의 변경 없음, 작업 트리 변경도 없음 |
| 이전 산출물 | `.agents/reviews/verify/20261222-0459-M05/report.md`·`findings.json`(FAIL, 차단 3·권고 10), builder 보고서 `.agents/tasks/builder/20261222-0510-M05-fix-round1.md` |
| 다시 읽은 출처 | 13개. tier1 12개는 `@aws-docs` MCP(storage-class-intro 비교 표, net-dg-v4 "S3 encryption client"·첫 부분·"Collections", Java 2.x work-witih-clients 전체, Java 2.x best-practices, sdkref standardized-credentials 전체, boto3 resources Note, VirtualHosting, tagging-best-practices 백서, gpbucketnamespaces, IAM best-practices 두 절, Welcome), tier2 1개는 `web_fetch`(AWS 뉴스 블로그 경로 폐기 글 전문). 대조 자료로 원문 대장 `pipeline/extracted/M05.txt` 슬라이드 24·31과 M04 7.6절(ko·en)을 읽음 |
| 검증일 | 2026-12-22 |

## 2. 판정

**PASS (차단 0)**

## 3. 기계 검사 결과

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M05-Storage1_Summary` | ko·en 모두 `통과`(2개 대상 검사 완료 · 통과 2 · 실패 0). 경고는 9번 "지원 종료 항목 'AWS SDK for Java 1.x' 이 본문에 등장" 로케일당 4건으로 이전과 같음(7.3 주석 블록·출처 줄, 8.3 행에 지원 종료 날짜·대체 수단 유지) |
| `python3 pipeline/check_parity.py M05-Storage1_Summary` | `일치` (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 16건. M05 관련은 `M16(ko/en) 2.1 표 M05: 문서 (8, 2, 3, 2, 1) / deprecations (9, 2, 2, 4, 1)`. 나머지는 M02·M03·M04·M06·M07 행과 README 수치. 지시에 따라 `참고`(M16 재집계 때 맞춤, cross-module-notes M05-2·M05-4) |

## 4. 이전 지적 처리 확인

### 차단 3건

| 이전 지적 | 판정 | 직접 확인한 내용 |
|---|---|---|
| 차단 L1 내구성 "모든 클래스 동일" (ko·en 63, 8.4 행, `storage-class-comparison`) | **해소** | 비교 표를 `read_sections`로 다시 읽음. Reduced Redundancy Storage 행 Durability 99.99%, 나머지 8개 클래스 99.999999999%. ko 63 "Reduced Redundancy Storage(…)를 제외한 모든 클래스는 99.999999999% … (`REDUCED_REDUNDANCY`는 99.99%)", en 63 같은 범위. 8.4 ko 881·en 884 행, claim 모두 같은 범위. ko·en 일치. 판정 `partial`과 `recheck_note` 있음 |
| 차단 L1 .NET `Amazon.S3.Encryption` (ko 671, en 673) | **해소** | net-dg-v4 "S3 encryption client": "`Amazon.S3.Encryption` namespace, has been removed from the AWSSDK.S3 package. This client has been moved to its own package called Amazon.Extensions.S3.Encryption". 본문 표 행·출처 줄, N.2 행(ko·en), deprecations `dotnet-s3-encryption-namespace`(`changed`, 정해진 결정), citations `dotnet-v4-s3-encryption-client`가 문서와 일치. 원문 대장 슬라이드 24(669·707행)에 `Amazon.S3.Encryption - 암호화 클라이언트`가 있어 `courseware_location`도 맞음 |
| 차단 L2 7.5 `close()` 단정 (ko 838~842, en 841~845) | **해소** | "대부분 자동 정리" 문장 삭제됨. 남은 서술은 work-witih-clients "Close the service client"("Call the `close()` method when the service client is no longer needed to free up resources", AutoCloseable·try-with-resources)와 best-practices("We recommend sharing a single instance", "Close a service client to release resources, such as threads")의 범위 안. 다른 SDK는 확인하지 못했다고 쓰고 8.5로 보냄. 출처 줄 있음. N.5 행과 `unverified[sdk-client-close]` 갱신됨(정해진 결정: N.5 유지) |

### 권고 10건

| 이전 지적 | 판정 | 확인 |
|---|---|---|
| L3 5.2 블로그 문장 위치 | 해소 | 블로그 전문 확인. SDK 문장은 "Moving Ahead – Programmatic Access", 9월 23일 업데이트는 폐기 연기·마침표 이름 지원 후 1년 예고. 본문 ko 490·en 492와 claim·section이 맞음 |
| L3 7.3 Boto3 인용 블록 | 해소 | 인용 블록(ko 690·en 692)은 Note 원문 범위만 담음. 신규 코드 안내는 블록 밖(ko 694·en 696). 다만 새 반복이 생김(아래 권고 A3) |
| L7 3.6 태깅 백서 근거 | 해소 | `tagging-best-practices` 항목 신설(url = 백서, `mcp`). 백서 제목·2023-03-30 발행·내용이 claim과 일치. `url-replacements`에서 백서 서술 분리됨 |
| R2 7.1 공급자 체인 중복 | 해소 | 8행 표 삭제, 한 문단 + M04 7.6 참조. M04 ko 981 "### 7.6 보안 인증 정보 우선 순위와 자격 증명 공급자 체인 🔄", en 981 "### 7.6 Credential Precedence and the Credential Provider Chain 🔄"와 참조 문구가 정확히 일치하고, M04 7.6에 공급자 8행 표가 있음. 다만 축약하면서 범위 한정어가 빠짐(아래 권고 A2) |
| R3 7.1 우선순위 두 번 설명 | 해소 | 한 문단(ko 608·en 610)으로 합쳐짐 |
| R3 3.3↔5.1, 5.2↔7.1 반복 | 해소 | 5.1 주의는 3.3 참조 한 줄(앵커 `#33-amazon-s3-구성-요소`·`#33-amazon-s3-components` 게이트 통과), 7.1 🔄 메모는 5.2 참조 한 줄 |
| L3 헤딩 🆕 (2.1·3.5·5.3) | 해소 | ko·en 헤딩에서 제거. 절 안의 새 행·문단 🆕는 남음. 🆕 개수 ko 27·en 27 |
| ko·en 차이 en 표기 설명 | 해소 | en 22행에서 ko에 없는 절 삭제. ko 22와 문장 대응 |
| ko·en 차이 8.1 액세스 포인트 행 | 해소 | en "First paragraph of the instructor notes … (contradicts the later part of the same notes and the answer to knowledge check 6)"가 ko·`s3-access-point-attachment-wording`과 같은 수준 |
| L6 8.4 계정 리전 네임스페이스 ko | 해소 | ko 889 "내가 삭제한 버킷 이름을 다른 계정이 다시 만들 수 있는 문제". gpbucketnamespaces "Other accounts can also re-create bucket names that you previously deleted"와 일치 |

이전 `참고` 중 boto3 claim 표현, 7.1 메타 서술(R7)은 고쳐졌고, Python 예제 `LocationConstraint`(us-east-1)와 4.2·6장 🔄 표기 기준은 builder가 이유를 적고 두었습니다. 둘 다 `참고`로 남깁니다(아래 N7).

## 5. 발견

### 차단

없음.

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:93, en:93 (3.1 S3 개요 표 "내구성" 행) | "내구성 \| 99.999999999%를 제공하도록 설계" / "Durability \| Designed for 99.999999999%" | [storage-class-intro.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) 비교 표: RRS 99.99%. 같은 행의 이웃 "가용성" 행은 이미 "스토리지 클래스별로 다름(2.1절 참조)"으로 한정함. 이 절의 출처 [Welcome.html](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)에서는 이 수치를 찾지 못함 | 차단 1을 고친 범위와 맞춰 "99.999999999%를 제공하도록 설계(Reduced Redundancy Storage 제외, [2.1절](#21-amazon-s3-스토리지-클래스) 참조)"로 한정합니다(ko·en). 3.1 자체는 이번에 바뀌지 않은 절이라 차단으로 올리지 않았습니다 |
| 권고 | L3 | ko:608, en:610 (7.1 자격 증명 공급자 체인 문단) | "체인이 더 넓어서 웹 자격 증명, IAM Identity Center, 컨테이너(Amazon ECS·Amazon EKS), IMDS(Amazon EC2 인스턴스 프로파일) 같은 공급자를 포함하고" | [standardized-credentials.html](https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html): "Although the distinct chain used by each SDK varies, they most often include sources such as the following", "Important: Not all SDKs support all providers". 축약 전 문장에 있던 "체인은 SDK마다 다르지만 일반적으로"가 빠져 모든 SDK 체인이 이 공급자를 다 포함하는 것처럼 읽힘 | "체인은 SDK마다 다르지만 일반적으로 웹 자격 증명, … 같은 공급자를 포함하고"로 범위 한정어를 되살립니다(en: "The chain varies by SDK but most often includes providers such as …") |
| 권고 | R3 | ko:690·694, en:692·696 (7.3 Boto3) | 인용 블록 "새로 나오는 서비스 기능은 클라이언트 인터페이스로 제공됩니다." 바로 다음 문장 "새로 나오는 서비스 기능은 클라이언트 인터페이스로 제공되므로, 신규 코드는 …" | 수정 1차에서 인용 블록 밖으로 옮기며 같은 구절이 두 줄 사이에 두 번 나옴 | 694를 "따라서 신규 코드는 **클라이언트 인터페이스**를 쓰는 편이 낫습니다."로 줄입니다(en: "New code is therefore better written against the **client interface.**") |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 참고 | C2 | README, M16 2.1 표 | `M16(ko/en) 2.1 표 M05: 문서 (8, 2, 3, 2, 1) / deprecations (9, 2, 2, 4, 1)` 외 15건 | `check_consistency.py` | M16 재집계 때 맞춤(cross-module-notes M05-2·M05-4에 이미 있음) |
| 참고 | R3 | ko:486·490, en:488·492 (5.2) | 첫 문단 "2020년 9월 23일 업데이트로 폐기 시점이 연기되었고" / 셋째 문단 "이 글에는 폐기 시점 연기를 알리는 2020년 9월 23일 업데이트가 붙어 있습니다." | 같은 절에서 같은 업데이트를 두 번 말함. 이전 보고서 제안을 따른 결과라 권고로 올리지 않음 | 셋째 문단의 둘째 문장을 지워도 출처 위치는 첫 문장 "블로그 본문은"으로 이미 밝혀집니다 |
| 참고 | L3 | ko:838, en:841 (7.5 첫 문장) | "`close()`는 서비스 클라이언트를 닫아 그 클라이언트가 쓰던 리소스를 해제합니다." | 바로 뒤 문장이 Java 2.x 범위로 한정하고 둘째 문단이 다른 SDK 미확인을 밝혀서 오해 여지는 작음. 다만 첫 문장만 떼어 읽으면 모든 SDK에 대한 서술로 읽힘 | "AWS SDK for Java 2.x에서 `close()`는 …"처럼 첫 문장부터 범위를 밝힐지 검토 |
| 참고 | — | ko:779, en:782 (7.3 .NET 예제) | `Console.WriteLine($"Number of buckets: {response.Buckets.Count}");` | [net-dg-v4.html](https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-v4.html) "Collections": V4에서 요청·응답 클래스의 컬렉션 속성 기본값이 `null`이 되어 "your code needs to verify that a collection isn't null before trying to use it". 버킷이 없는 계정이면 V4에서 `response.Buckets`가 `null`일 수 있음. 이번에 바뀐 줄은 아님 | `response.Buckets?.Count ?? 0`처럼 null 검사를 넣을지 검토. 7.2가 이제 V4를 기준으로 말하므로 예제도 V4에서 안전하게 맞추는 편이 일관됨 |
| 참고 | L7 | `citations/M05.json` `java-sdk-close-client` | `corrects_courseware`: "교재 슬라이드 31 강사 노트는 '…명시적으로 필요하지 않다'고 한다. 이 문서는 그 내용을 말하지 않으며 오히려 필요 없을 때 닫도록 안내한다." | 교재 정정 필드를 채웠지만 deprecations 항목은 없음. 정해진 결정(N.5 유지)과 맞고 게이트·집계에는 영향 없음 | 그대로 두어도 됩니다. 나중에 M16 집계가 `corrects_courseware`를 세게 되면 이 항목을 `recheck_note`로 옮길지 정합니다 |
| 참고 | 형식 | ko:842~843, en:845~846 | `> — 출처: …best-practices.html)` 바로 다음 줄이 `---` | 다른 절은 출처 줄과 `---` 사이에 빈 줄을 둠. CommonMark에서 `---`는 인용문의 지연 연속 줄이 되지 않으므로 렌더 결과는 같을 것으로 봄. 메인 에이전트의 `check:render`로 확인 | 빈 줄 한 줄을 넣어 다른 절과 형식을 맞춥니다 |
| 참고 | — | ko:725~735 (7.3 Python 예제 `LocationConstraint`), ko:342·579 (4.2·6장 🔄 표기) | 이전 보고서 참고 항목 | 이전 보고서 4장 참고 | builder가 범위 밖·규칙 변경 필요로 두었음. 동의하며 그대로 둡니다 |

### 그 밖에 확인한 것 (문제 없음)

- C3: deprecations 9건과 N장 행이 1:1. `incorrect` 2 = 8.1 2행, `changed` 2(`s3-docs-dev-path`, `dotnet-s3-encryption-namespace`) = 8.2 2행, `discouraged` 4 + `ended` 1 = 8.3 5행. ko·en 행 수 같음(8.1 2, 8.2 2, 8.3 5, 8.4 15, 8.5 2). 집계 (9, 2, 2, 4, 1)은 builder 보고서·cross-module-notes M05-4와 같음.
- L7: ko·en 출처 줄 URL 39개가 모두 citations `url`에 있고, citations `url` 중 본문에 없는 것도 없음. 새 4건(`tagging-best-practices`, `dotnet-v4-s3-encryption-client`, `java-sdk-close-client`, `java-sdk-best-practices-close`)은 `fetched_with: mcp`, `rechecked_on: 2026-12-22`, 판정 `confirmed`이며 claim이 문서와 맞음. citations 43건(판정 confirmed 35, partial 8), `verified_on` 2026-12-22.
- C5: 표기 설명 검증일 2026년 12월 22일 = citations·deprecations `verified_on` = `rechecked_on` 최댓값.
- C7: 상호 참조 [3.3절]·[5.2절]·[8.5절], "모듈 4의 7.6절 …"이 가리키는 내용과 제목이 맞음(ko·en).
- 5.1 "마침표(.)가 든 버킷 이름은 SSL 와일드카드 인증서와 맞지 않습니다": VirtualHosting.html Important "the SSL wildcard certificate matches only buckets that do not contain dots"와 일치.
- 7.1 나머지 문장: "SDK는 정해진 순서로 소스를 확인하다가 유효한 자격 증명을 찾으면 멈춥니다", "표준화된 공급자를 쓰면 SDK가 만료 시 자격 증명을 자동으로 갱신합니다"는 sdkref "After valid credentials are found, the search is stopped", "always attempt to renew credentials automatically when they expire"와 맞음. IAM 인용 블록은 best-practices 두 절과 맞음.
- R6: 목차·표기 설명·N장 밖 본문(ko 1~844, en 1~847)에 "교재/슬라이드/강사/책에는", "courseware/slide/instructor" 없음. 7.5·8.5에 새로 들어간 "강사 노트"는 N장 안이라 허용.
- L4·L5: Java 1.x 지원 종료 표시 유지. 7.2 .NET 행은 V4 이동을 과거형 사실로 씀. 지난 날짜를 미래형으로 쓴 곳 없음. 날짜 없는 "최근/최신"은 없고, "새로 나오는"(ko 690·694)은 원문 "newer service features"를 옮긴 표현.
- R1·R5: 바뀐 절에 범위 밖 확장이나 다른 모듈 세부 반복 없음. 7.1 축약 뒤에도 M05 학습 목표("Amazon S3 서비스에 연결하는 방법")에 필요한 한 문단만 남음.

## 6. 검증 불가 목록

없음. 13개 출처를 모두 읽었습니다.

## 7. 판단 보류 목록

| 코드 | 파일:줄 | 내용 | 보류 이유 |
|---|---|---|---|
| C8 후보 | ko:577, en:579 (6장) | 이전 보고서의 "리전 지정 없으면 기본 리전" ↔ "`LocationConstraint` 없으면 us-east-1" 두 층 문제 | 이번에 바뀌지 않은 절이고 CLI `mb` 리전 동작 문서를 읽지 않았습니다. 이전 보고서와 같은 이유로 보류를 유지합니다 |

## 8. 사용자 판단이 필요한 것

없음. 이번 지시의 정해진 결정(.NET 암호화 클라이언트 `changed`, 7.5 `close()` N.5 유지, 자격 증명 공급자 N.4 유지, README·M16 집계는 참고)에 맞춰 판정했습니다. 남은 권고 3건은 run-log의 "남은 권고"로 기록하면 됩니다(자율 진행 표: PASS면 더 고치지 않음).
