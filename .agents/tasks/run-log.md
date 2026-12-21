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
