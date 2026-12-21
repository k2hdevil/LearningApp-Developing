# 모듈 간 전달 메모

앞선 모듈을 재검증하다 발견한, **다른 모듈에서 처리할 것**입니다. 해당 모듈의 builder는 작업 전에 이 파일을 읽고, 처리하면 "처리함"으로 바꿉니다. 처리하지 않으면 보고서에 이유를 적습니다.

| # | 대상 모듈 | 발견한 곳 | 내용 | 상태 |
|---|---|---|---|---|
| 1 | M09 | M02 재검증 | 본문이 Lambda 호출당 시간 제한을 "15분(900초)"로 적고 있음(M09 ko·en 129·539·1732행 근처). Lambda 구성 문서(`configuration-timeout.html`)와 개요 비교 표는 Event Functions 최대 1,800초(30분). 서버리스 선택 안내서와 일부 문제 해결 문서는 15분으로 남아 있어 문서끼리 차이가 있음. 두 문서를 다시 읽고 어느 쪽을 쓸지, 차이를 어떻게 밝힐지 정할 것 | 대기 |
| 2 | M09, M02 | M01 재검증 | Lambda 세부(API 이름 `CreateFunction`·`Invoke`, `AWS::Lambda::Function`이 계속 function을 씀, MicroVMs "실행·일시 중지를 합쳐 최대 8시간", Event Functions·Web Functions 설명)는 M01 3.4에서 뺐음. M02·M09에 없으면 소관 모듈에 둘 것. 출처: `.agents/tasks/builder/20261222-0317-M01-fix-round1.md`의 이동 메모 | M02 처리 대상(M02 보고서 확인), M09 대기 |
| 3 | M11 | M02 재검증 | `https://docs.aws.amazon.com/serverless/latest/devguide/serverless-transition.html` 등 같은 가이드 전체가 HTTP 301로 서버리스 서비스 선택 안내서로 이동. 게이트 링크 검사는 리다이렉트를 따라가 통과하지만 인용한 내용은 옮겨 간 페이지에 없을 수 있음. M11의 citations와 본문 `serverless/latest/devguide` 링크를 다시 읽고 같은 처리가 필요한지 확인 | 대기 |
| 4 | M14 | M02 재검증 | X-Ray SDK·데몬이 2026-02-25부터 유지 관리 모드이고 OpenTelemetry 전환을 권장한다는 문서 이력 항목이 있음. `discouraged` 등재 여부를 M14에서 판단 | 대기 |
| 5 | M16 | M01 재검증 | M16 ko 668·716·861, en 675·723·870의 Lambda "두 가지", "8시간 상태 유지", "교재 이후 추가"를 M01 서술(세 프리미티브, 합산 8시간, 날짜만)에 맞출 것 | 대기(M16 재집계 때) |
| 6 | README | M01 재검증 | 검증일(39·366행), 근거·출처 수치(36–37행)를 `check_consistency.py`로 맞출 것. 검증일은 모듈마다 다르므로 범위 또는 최신 검증일로 표기 | 대기(M16 재집계 때) |
| 7 | M01 | M01 검증 | 5.4의 날짜 없는 행 3개(Application Signals, SAM 커넥터·`sam sync`, Learning Assistant)와 en 헤딩 `3.4 … Since the Class`는 "교재 이후" 선후를 확인하지 못했거나 앵커가 걸려 있음. 3.4 영어 헤딩은 영어 윤문 때 앵커·참조 4곳과 함께 바꿀 것 | 대기(M16 재집계 때 5.4 재확인, 헤딩은 영어 윤문 때) |
