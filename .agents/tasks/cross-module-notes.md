# 모듈 간 전달 메모

앞선 모듈을 재검증하다 발견한, **다른 모듈에서 처리할 것**입니다. 해당 모듈의 builder는 작업 전에 이 파일을 읽고, 처리하면 "처리함"으로 바꿉니다. 처리하지 않으면 보고서에 이유를 적습니다.

| # | 대상 모듈 | 발견한 곳 | 내용 | 상태 |
|---|---|---|---|---|
| 1 | M09 | M02 재검증 | 본문이 Lambda 호출당 시간 제한을 "15분(900초)"로 적고 있음(M09 ko·en 129·539·1732행 근처). Lambda 구성 문서(`configuration-timeout.html`)와 개요 비교 표는 Event Functions 최대 1,800초(30분). 서버리스 선택 안내서와 일부 문제 해결 문서는 15분으로 남아 있어 문서끼리 차이가 있음. 두 문서를 다시 읽고 어느 쪽을 쓸지, 차이를 어떻게 밝힐지 정할 것 | 대기 |
| 2 | M09, M02 | M01 재검증 | Lambda 세부(API 이름 `CreateFunction`·`Invoke`, `AWS::Lambda::Function`이 계속 function을 씀, MicroVMs "실행·일시 중지를 합쳐 최대 8시간", Event Functions·Web Functions 설명)는 M01 3.4에서 뺐음. M02·M09에 없으면 소관 모듈에 둘 것. 출처: `.agents/tasks/builder/20261222-0317-M01-fix-round1.md`의 이동 메모 | M02 처리함(6.3·9.2, 2026-12-22 verifier 확인), M09 대기 |
| 3 | M11 | M02 재검증 | `https://docs.aws.amazon.com/serverless/latest/devguide/serverless-transition.html` 등 같은 가이드 전체가 HTTP 301로 서버리스 서비스 선택 안내서로 이동. 게이트 링크 검사는 리다이렉트를 따라가 통과하지만 인용한 내용은 옮겨 간 페이지에 없을 수 있음. M11의 citations와 본문 `serverless/latest/devguide` 링크를 다시 읽고 같은 처리가 필요한지 확인 | 대기 |
| 4 | M14 | M02 재검증 | X-Ray SDK·데몬이 2026-02-25부터 유지 관리 모드이고 OpenTelemetry 전환을 권장한다는 문서 이력 항목이 있음. `discouraged` 등재 여부를 M14에서 판단 | 대기 |
| 5 | M16 | M01 재검증 | M16 ko 668·716·861, en 675·723·870의 Lambda "두 가지", "8시간 상태 유지", "교재 이후 추가"를 M01 서술(세 프리미티브, 합산 8시간, 날짜만)에 맞출 것 | 대기(M16 재집계 때) |
| 6 | README | M01 재검증 | 검증일(39·366행), 근거·출처 수치(36–37행)를 `check_consistency.py`로 맞출 것. 검증일은 모듈마다 다르므로 범위 또는 최신 검증일로 표기 | 대기(M16 재집계 때) |
| 7 | M01 | M01 검증 | 5.4의 날짜 없는 행 3개(Application Signals, SAM 커넥터·`sam sync`, Learning Assistant)와 en 헤딩 `3.4 … Since the Class`는 "교재 이후" 선후를 확인하지 못했거나 앵커가 걸려 있음. 3.4 영어 헤딩은 영어 윤문 때 앵커·참조 4곳과 함께 바꿀 것 | 대기(M16 재집계 때 5.4 재확인, 헤딩은 영어 윤문 때) |
| 8 | M03, M04 | M03 검증 | AWS Cloud9 상태가 M03(`discouraged`)과 M04(`ended`)에서 다름. 문서는 "신규 고객 불가, 기존 고객은 계속 사용"이므로 **두 모듈 모두 `discouraged`로 맞춘다**(메인 에이전트 결정). M04 builder는 수정 때 Cloud9를 `ended`→`discouraged`로 바꾸고 본문 표시를 "신규 고객 불가, 기존 고객은 계속 사용" 범위로 쓴다. M03은 현재 상태 유지 | M04 처리함(수정 라운드 1, deprecations `aws-cloud9-new-customers` ended→discouraged, 본문 7.9·8.3 "신규 고객 불가, 기존 고객 계속 사용") |
| 9 | M10 | M02 검증 | M10 ko:121–122가 REST를 "JWT 권한 부여자 미지원(Lambda 권한 부여자로)", "Amazon Cognito 직접 지원"으로 적음. 현재 비교 표는 JWT 권한 부여자를 REST·HTTP 모두 지원, Cognito는 두 유형 모두 "JWT 권한 부여자와 함께"(문서 이력 2026-11-17) | 대기 |
| 10 | M12 | M02 검증 | M12 ko:80, 278이 managed login을 "최신", classic을 "더 얇고 덜 사용자 지정 가능한 선행 버전"이라 씀. M02는 기능 요금제 페이지 Lite 설명의 인용으로 바로잡고 "1세대 버전"으로 씀. 같은 기준으로 맞출 것. M12 ko:520의 "생성 단계에 요금제를 고르는 지점이 없음"과 M02 서술 일치 확인 | 대기 |
| 11 | M16 | M02 검증 | M16 ko:505(managed login "권장 브랜딩 버전"), ko:531(DynamoDB 정의 `[M02] [M07]`)과 M16 2.1 표 M02 행. M02에서 `changed` 3건(DynamoDB 정의, Cognito 로그인 화면, Cognito 요금제)을 deprecations에서 뺐으므로 집계가 달라짐 | 대기(M16 재집계 때) |
| 12 | M16 | M03 검증 수정 | M03 N장을 deprecations와 1:1로 맞춰 M03 건수가 (총 18, 교재 오류 5, 변경 3, 비권장 5, 지원 종료 5)가 됨(수정 전 문서 표 (16, 4, 2, 5, 5)). M16 2.1 표 M03 행과 README 수치를 이 값으로 재집계. AWS SDK for .NET 3.x 지원 종료일 2026-06-01(공지 블로그)도 M16에 .NET 3.x가 나오면 맞출 것 | 대기(M16 재집계 때) |
| 13 | M09 | M04 검증 | M09 `deprecations/M09.yaml`의 `aws-toolkit-eclipse-doc`가 Eclipse 툴킷을 `ended`로 등재. M04는 지원 종료 공지를 찾지 못해 `changed`(문서 근거는 `toolkit-for-eclipse/v1/user-guide/`가 301 뒤 200으로 JetBrains 문서에 도착하는 것뿐)로 낮춤. M09도 같은 기준으로 `ended` 등재와 본문 지원 종료 표현을 낮출 것 | 대기 |
| 14 | M16 | M04 수정 라운드 1 | M04 deprecations가 23→19건(교재 오류 7, 변경 7, 비권장 4, 지원 종료 1)이 됨. Eclipse 툴킷은 지원 종료 표(M16 234행 근처)에서 빼거나 "변경"으로 옮길 것. Cloud9은 M04에서 지원 종료가 아니라 비권장. 864행 근처 "정책 유형 9가지"는 10가지, "CLI 출력 6가지"는 M04에서 N.4(더한 점) 행임. 집계는 `check_consistency.py`로 맞출 것 | 대기(M16 재집계 때) |
