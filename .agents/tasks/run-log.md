# 실행 기록 (자율 진행, 2026-12-22~)

사용자 지시: 개입 없이 builder·verifier가 주고받으며 재검증·최신화·M17 신설·윤문까지 진행하고, 끝나면 변경 내역을 한꺼번에 보고. 메인 에이전트가 사용자 대신 내린 판단과 단위별 결과를 여기에 쌓습니다.

## 단위 결과

| 묶음 | 모듈 | builder 커밋 | verifier 판정(최종) | 수정 횟수 | 남은 차단 |
|---|---|---|---|---|---|
| 0 | M01 | cd1f48e, df5d0c1, d98971b | PASS (차단 0, 권고 1→반영) | 1 | 없음 |
| 1 | M02 | 3cb6692, 3c80ea2 | PASS (차단 0, 남은 권고 4) | 1 | 없음 |
| 1 | M03 | 0070833, f256432 | PASS (차단 0, 남은 권고 3) | 1 | 없음 |
| 1 | M04 | d402b5e, 339d765 | PASS (차단 0, 남은 권고 3) | 1 | 없음 |
| 2 | M05 | 5666366, e9b60ea | PASS (차단 0, 남은 권고 3) | 1 | 없음 |
| 2 | M06 | b25cd51, b68a76e | PASS (차단 0, 남은 권고 1) | 1 | 없음 |
| 2 | M07 | dff8d1d, 599c25a | PASS (차단 0, 남은 권고 2) | 1 | 없음 |
| 3 | M08 | 02dc72c, 1c3ec68 | PASS (차단 0, 남은 권고 3) | 1 | 없음 |
| 3 | M09 | a7f3f39 | PASS (차단 0, 남은 권고 18) | 0 | 없음 |
| 3 | M10 | 66faf69, 55e9fbd | PASS (차단 0, 남은 권고 6) | 1 | 없음 |

## 메인 에이전트가 사용자 대신 내린 판단

| # | 모듈 | 항목 | 판단 | 근거 |
|---|---|---|---|---|
| 1 | M01 | CloudFormation 표기 행 | deprecations에 등재하지 않고 5.2 행 삭제 유지 | AWS 문서·제품 페이지가 두 표기를 함께 씀(verifier 동의) |
| 2 | M01 | 5.4 Polly 행 | 행 삭제, Newscaster 문장은 5.2로 이동(사용자 승인) | 절 제목과 어긋남 |
| 3 | M03·M04 | Cloud9 상태 | 두 모듈 모두 `discouraged`로 통일(M04 `ended`→`discouraged`) | 문서가 "신규 고객 불가, 기존 고객은 계속 사용"이라고 함. 지원 종료 공지 아님 |
| 4 | M02 | `changed` 3건(DynamoDB 정의, Cognito 로그인 화면, Cognito 요금제) | deprecations에서 빼고 N장은 더한 점으로 이동(verifier 제안) | 교재 서술이 지금도 참이거나 변경 시점 근거 없음 |
| 5 | M04 | AWS Toolkit for Eclipse `ended` 분류 | 지원 종료 공지를 못 찾아 `changed`로 낮춤(verifier 의견). 본문은 "지원 종료 공지는 확인하지 못했습니다" 범위로만 서술 | 문서 근거는 설명서 경로 리다이렉트뿐 |
| 6 | M05 | .NET `Amazon.S3.Encryption` 이동 | `changed`(N.2)로 등재, 대체는 `Amazon.Extensions.S3.Encryption` 패키지 (verifier 권고 D1-a) | net-dg-v4 문서로 직접 확인됨. .NET V3 종료 자체는 M03이 맡음 |
| 7 | M05 | 7.5 `close()` 서술 | 본문을 Java 2.x 문서 범위로 다시 쓰고 근거 없는 "대부분 자동 정리"는 지움, N.5 유지 (D2-a) | 모든 SDK에 대해 교재가 틀렸다고 단정할 근거 부족 |
| 8 | M05 | 자격 증명 공급자 체인 분류 | M05는 N.4 유지, 본문은 M04 7.6 참조로 축약 (D3-b) | M04·M05 분류 차이는 M16 재집계 전에 확인 |
| 9 | M07 | `aws-database-service-table`(changed) | Aurora 근거를 빼고 Db2 포함 목록 차이로 `changed` 유지. "교재 이후 추가"는 쓰지 않고 "현재 목록에 Db2가 있다"만 서술 (verifier 1-a) | 교재 RDS 엔진 목록에 Db2 없음 |
| 10 | M07 | 5.2 "SDK for JavaScript in the Browser"→"JavaScript SDK" | 9.2 행과 `changed` 항목 추가, `ended`로는 올리지 않음 (2-a) | 문서 표기·링크 대상 변경은 확인, v2와 동일시할 근거 없음 |
| 11 | M07 | 3.5·3.10 인덱스 자동 생성 서술 | 문서가 말하는 "인덱스를 자동으로 유지·갱신"만 남기고 9.5에 기록 (3-a) | 같은 근거 수준의 교재 서술을 한쪽만 지우면 기준이 갈림 |
| 12 | M07·M08 | 트랜잭션·인덱스 할당량·boto3 리소스 중복 | M07을 개념 한 줄 + "모듈 8 참조"로 줄임, M08은 해당 절 유지 (4-a) | M08이 설계·트랜잭션·상위 수준 인터페이스 절을 따로 둠 |
| 13 | M06 | 버킷 한도(100개) `incorrect`→`changed` 재분류 | 재분류 (문서 이력 2015-09-01이 교재의 100개 서술을 당시 사실로 확인) | 교재 서술이 당시에는 맞았으므로 오류가 아님 |
| 14 | M06 | `versioning-status-disabled` | `incorrect` 유지, 내용만 범위 축소 | `"Status": "Disabled"`는 지금도 유효값이 아님 |
| 15 | M06 | 2.7 Java 예제 `getBucketLocation` | `headBucket().bucketRegion()`으로 교체 | `discouraged` 항목은 주 경로에서 뺌 |
| 16 | M06 | `dotnet-sync-methods` | 상태 유지(판단 보류) | 근거가 생기기 전에는 바꾸지 않음 |
| 17 | M10 | 통합 패스스루 `changed`, API 키 액세스 통제 `discouraged`, `$elem` 템플릿 `incorrect`, Stage Editor `changed` | 모두 deprecations에서 빼고 N.4(더한 점) 또는 9.5로 이동 (verifier 의견 H1~H3, B4) | 교재 서술이 지금도 참이거나 교재가 권하지 않은 항목이라 등재 근거 없음. M10 deprecations (14, 교재 오류 10, 변경 3, 비권장 1, 지원 종료 0) |
| 18 | M08 | Java 확장 클라이언트 `NoteId` 유형 | 데이터 클래스 `noteId`를 숫자 타입으로 바꿔 테이블 `N`과 맞춤, N.1 행·deprecations replacement 함께 수정 (verifier 1-가) | 문서가 "N으로 통일"을 선언했고 교재 원문 setter도 `Integer` |
| 19 | M08 | 7.4 교재 코드의 `note["Favorite"] = null;` | 줄을 되살리고 "문서로 동작을 확인하지 못함" 주석, `REMOVE` 대안 유지 (2-나) | 근거 없이 교재 코드를 지운 상태라 대조 불가 |
| 20 | M08 | "흔한 오해" 표 구조(교재 문장을 인용해 부정) | 이번 수정에서는 두고, 윤문 단계에서 전 모듈 기준으로 처리 (3-나) | 사실 문제 아님 |
| 21 | M08 | `dotnet-sync-dynamodb-methods`·`elasticache-memcached-redis-only` | `changed` 유지 (4-가) | 교재 서술의 적용 범위가 실제로 좁아짐, M07 ElastiCache 분류와 일치 |
| 22 | 전체 | ASCII → AWS 다이어그램 변환 | 이번 진행에서는 하지 않음. 사용자가 다른 프로젝트에서 만든 도구를 가져온 뒤 그때 적용(사용자 결정). 윤문은 ASCII 코드 블록을 그대로 보호한 채 진행 | 도구 미정 |
| 23 | M09 | verifier 1차 PASS(차단 0, 권고 18) | 추가 수정 없음, 남은 권고 18건은 최종 보고에 기록 | 차단 없는 모듈은 권고만으로 수정 라운드를 돌리지 않는 방침 |
| 24 | M11 | 7.7 Lambda 핸들러 예제(콜백 방식) | async 핸들러로 바꾸고 표시·출처를 달며 튜토리얼 원문과 다르다는 점을 표시 문장에 밝힘 (verifier 1-가) | Node.js 24부터 콜백 핸들러 미지원, 문서가 async 권장 |
| 25 | M11 | `slide16-strikethrough-lost`, `slide27-smart-quotes` `incorrect` 등재 | 추출본(pipeline/extracted)으로 확인되지 않으면 deprecations에서 빼고 N.5/더한 점으로 이동. slide16은 이동 (2-나) | 추출 과정의 표기 손실일 수 있어 교재 오류 근거가 약함 |
| 26 | M11 | 4.5·4.6과 모듈 9 중복 | 4.6은 참조로 줄이고 4.5는 두 문장으로 축약 (3-가) | 모듈 9 2.4와 표·문단이 사실상 같음 |
| 27 | M11 | 2.1 "AWS의 정의" | 출처 없는 단정을 거두고 10.5로 안내 (4-가) | content-rules 2장 |
| 28 | 전체 | ASCII 다이어그램 변환 | 사용자가 가져온 aws-diagram-kit을 pipeline/diagrams/에 복사해 적용(원본 폴더는 .gitignore). 변환 후 ASCII 원본은 지움(alt와 번호 목록이 접근성 담당). 12개 모듈·약 20개 그림을 D1~D4 묶음으로, 윤문 전에 진행. 시범은 M06 | 사용자 지시("도구를 가져오면 그때 적용") |
| 29 | 전체 | AWS 아이콘 이용 조건 | 키트는 `diagrams` 패키지의 아이콘을 렌더 때 불러오고 저장소에 아이콘 파일을 넣지 않음. 이용 조건은 확인하지 않았음(LICENSE-NOTES.md). 외부 배포 전 사용자 확인 필요로 최종 보고에 기록 | 키트 문서의 안내 |
| 30 | M06 | 다이어그램 시범 | 시범 검증 PASS(차단 0, 권고 0). 시범에서 나온 개선(T1~T7 중 T1·T3·T4·T5·T6·T7)을 스킬·verifier·렌더 검사에 반영. T2(간선 목록 기계 출력)는 키트 코드 변경이라 하지 않음 | 키트는 읽기 전용 |
| 31 | M12 | Amazon Cognito Sync deprecations 등재 | deprecations에서 빼고 11.4(더한 점)로 이동. 본문 3.10의 신규 고객 불가 표시는 유지 (verifier 1-b) | 교재에 없는 항목은 N.4로 옮기는 기준을 M08·M11과 맞춤. M12 deprecations (23, 교재 오류 20, 변경 1, 비권장 2, 지원 종료 0) |
| 32 | M12 | 간접 대조 문구(R6 권고) | 이번 수정 라운드에서 처리 (2-a) | 차단 수정 때 권고를 함께 반영하는 방침 |
| 33 | M02 | 다이어그램 폭 | D1의 M02 그림(3,055px)이 본문에서 33%로 표시되어 글자가 작음. 클릭 확대로 볼 수 있고 verifier는 PASS. 스킬에 폭 2,200px 이하 권장을 추가. M02 그림 재작업은 최종 보고의 남은 개선 사항으로 기록 | 시범 이후 규칙 |
| 34 | M13 | `Globals` "전역 변수" 서술 | 삭제를 유지하고 본문의 교정 틀을 중립 문장으로 바꿈 (U1-A) | 문서 Globals 페이지도 "globally declared variables"라고 써서 교재 오류 근거가 약함 |
| 35 | M13 | 남은 내부 `incorrect` 4건 | `slide6-label-mismatch`·`slide3-slide32-objective-wording`·`slide19-step-count-mismatch`는 N.5로, `objective4-sam-deployment-strategy-gap`은 N.4로 이동. M13 deprecations 18→14 (U2-A) | 표기·셈법 차이는 이미 옮긴 `slide2`·`slide7-slide9`와 같은 부류 |
| 36 | 전체 | 교재 이름 없는 우회 대조 문구("자주 쓰이는 설명" 열 등) | 허용(현행 유지)하고 위임 규칙 패턴 표에 명시 (U3-B). 따옴표 인용형 "흔한 오해"는 윤문 단계 | 모듈마다 판정이 갈리지 않게 규칙화 |
| 37 | M05 | 다이어그램 변환 | 바꿀 그림 없음(ASCII 후보 1개는 URL 구조 주석이라 서비스 흐름이 아님). 변경·커밋 없음 | builder 판단, 스킬 기준에 부합 |
| 38 | M17 전체 검증 PASS(차단 0, 권고 10, 참고 13). 사용자 판단 5항목은 verifier 의견대로 처리: H1 🆕 유지, 내비게이션 제목 🆕 없음, 7장 관련 모듈 열 유지, 분량 유지, 채팅 입력 코드 블록 `bash` 유지(권고는 PASS 뒤 추가 수정 없음 방침) | 메인 에이전트 |
| 39 | M15 | 1차 검증 FAIL(차단 1: AWS Classroom Training "유료" 근거 없음, 권고 11). 차단과 권고 모두 builder가 수정 | 자율 진행 방침 |
| 40 | M15 | 보관 처리된 Lambda 백서(2017년 11월 판): deprecations에 등재하지 않고 본문 읽을거리 표에 "2017년 11월 판, AWS 보관(archived)" 표시만 하며 9.5에 근거 기록 방식이 없어 등재하지 않았다고 적음 (verifier 의견 (b)) | PDF를 읽은 도구(curl+pdftotext)가 `fetched_with` 허용 값에 없음 |
| 41 | M15 | tier1 시험 가이드(docs.aws.amazon.com/aws-certification/)를 근거로 새로 채택 | tier1 우선 규칙, 새 도메인 등재 필요 없음 |
| 42 | M15 | Advanced Networking – Specialty 종료(2026-12-31)는 N.4 유지. `ended` 등재는 하지 않음. 최종 보고의 후속 항목 | 종료일 전이라 교재 배지 서술이 아직 참 |
| 43 | M14 | 1차 검증 FAIL(차단 1: 6.5절 DynamoDB 경보 누락 데이터 설명 L1, 권고 12). 차단과 권고 모두 builder가 수정. 참고 중 차단과 같은 근거인 "DynamoDB 기본 ignore" 판단 보류(두 tier1 문서가 다름)는 함께 맞추고, 참고 2(레이어 권장 범위)도 같이 반영 | 자율 진행 방침 |
| 44 | M14 | 12.1절 HTTP API X-Ray 미지원은 근거를 새로 조회해 한 줄로 쓰고 13.5 행을 뺌(M10 2.3절과 서술 맞춤). 9.3절 무한 루프 설명은 M09 6.7절 참조로 줄임 | 모듈 간 중복·불일치 해소(권고 8·9) |
| 45 | M14 | 1차 수정 후 재검증 PASS, 다이어그램 2개(m14-three-pillars, m14-trace-structure) 변환·검증 PASS(권고 1: trace 그림에서 List 세그먼트 포함 관계가 alt "거쳐"로만 표현됨, 남은 권고로 기록) | 자율 진행 방침 |
| 46 | M16 | builder가 올린 확인 사항: (1) M16 대조 표의 슬라이드 번호는 유지(M16은 N장이 없는 대조 문서, 표의 `교재`·`교재 위치` 열은 대조 표로 허용), (2) 모듈 제목 "교재 이후 신규 기능"은 그대로 둠(내비게이션·README·H1을 함께 바꿔야 하고 사용자가 정한 모듈 구성이라 최종 보고의 후속 항목) | 자율 진행 방침 |
| 47 | 전체 | 사용자 결정(권장안대로, 2026-12-22): M16 제목을 '교재에 없던 것과 바뀐 것'(en 'What Is Not in the Courseware or Has Changed')으로 변경, 내비게이션 🆕는 현행 유지, M14 '월 클럭 창'을 '벽시계 창(wall clock window)'으로 통일, Advanced Networking 종료 반영은 종료일(2026-12-31) 이후 재검증으로 미룸, M02 그림 재작업(폭 3,055→1,720px, 본문 최소 축소 33%→59%), M10 2.3절에 API 키 문장 추가. 모두 verifier PASS | 사용자 |
| 48 | M17 | 사용자 요청(2026-12-28): reference/aidlc-v2-overview.html(O-RAN 과정용)을 본 과정에 맞춰 M17 교체. 구성을 AI-DLC 개념 → 구조 → 프로필 → 에이전트 → 설치 → 예시 2개(PollyNote 기능 추가는 express, 3티어 신규 개발은 mvp) → 승인 전 확인 순으로 쉽게 다시 씀. O-RAN 장(로드맵·인터페이스·프로젝트 아이디어)은 제외. 바이브 코딩 비교는 AWS 공식 근거가 없지만 사용자가 본문에 싣기로 결정(2026-12-28): 1.5절에 출처 줄 없이 싣고 표기 설명과 9.5절에 근거 없음을 밝힘(블로그의 AI 지원·AI 자율 개발 비교는 1.2절에 유지). 참고 HTML의 infra 스코프 스테이지 수(13)는 v2.12.0 문서(15/33)와 달라 문서 값을 씀. 이 대화에서는 워크플로 없이 메인 에이전트가 직접 작성, 별도 verifier 검증은 하지 않음 | 사용자 지시 |
