# M15 재검증 보고서 1회차 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M15 과정 마무리. ko `webapp/public/content/M15-WrapUp_Summary.md`, en `webapp/public/content/en/M15-WrapUp_Summary.md`, `pipeline/facts/citations/M15.json`, `pipeline/facts/deprecations/M15.yaml` |
| 범위 | 바뀐 절만 (1차 FAIL 뒤 수정 재검증). `git diff 3f78d82 d92d236`의 M15 파일 변경분과, 바뀐 절이 인용한 출처 |
| 기준 커밋 | 수정 전 `3f78d82`, builder 수정 `d92d236`, 검증 시점 HEAD `43b193b`(builder 보고서 해시 기록 커밋. d92d236 뒤로 M15 콘텐츠·facts 변경 없음) |
| 이전 산출물 | `.agents/reviews/verify/20261222-1125-M15/report.md`·`findings.json`, `.agents/tasks/builder/20261222-1134-M15-fix1.md` |
| 검증일 | 2026-12-22 |
| 다시 읽은 출처 | 12개 전부. tier1 MCP 4개(DVA-C03 시험 가이드, DVA-C02↔C03 비교, In-Scope AWS Services, 시험 가이드 목록), `web_fetch` 7개(`/training/digital/`, `/training/classroom/`, 2026년 9월 블로그, `/certification/`, ML Specialty, Developer – Associate, AI 포트폴리오 확장 블로그), `curl`+`pdftotext` 1개(Lambda 백서 PDF 표지) |

## 2. 판정

**PASS (차단 0)** · 권고 2 · 참고 3(판단 보류 1 포함)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M15-WrapUp_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M15-WrapUp_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 32건. 1차와 같고 전부 M16 2.1 표와 README 수치(M15 행: 문서 24·7·12·1·4 / deprecations 9·3·5·0·1). 지시에 따라 지적 대상에서 뺌 |

## 4. 확인 결과

### 4.1 1차 차단 해소

| 1차 지적 | 확인 |
|---|---|
| L2 ko:174·en:177 AWS Classroom Training "유료" | **해소.** ko:171·en:173의 "제공 조건" 칸이 "대면 또는 가상, 공개 세션 또는 팀 전용 세션"/"In person or virtual, public or private sessions"로 바뀌었습니다. `/training/digital/` 원문 "Available in-person or virtually through public sessions or private sessions for your team"과 일치합니다. `/training/classroom/`에도 요금 표기는 없습니다. 9.5에 요금 미확인 행이 있고 `sb-learning-modes` recheck_note에 기록되어 있습니다 |

### 4.2 권고 11건 반영

| # | 1차 지적 | 반영 | 원문 대조 |
|---|---|---|---|
| 1 | L1 도메인 구조 | 정확 | 비교 페이지: C02 32/26/24/18%, C03 30/26/22/22%, Domain 3 "Deployment" → "Testing and Deployment". 6.4 표(ko:422~427)와 일치 |
| 2 | L7 DVA-C03 일정·시험 정보 | 정확 | 시험 가이드: "Registration … (DVA-C03) opened on October 27, 2026. The last day to take … (DVA-C02) is November 30, 2026", 채점 50·비채점 15, "scaled score of 100–1,000. The minimum passing score is 720". 비교 페이지: "in use beginning December 1, 2026". 가이드에 시간·응시료·언어·응시 방식이 없다는 서술도 맞음. 블로그: 130분, $150 USD, "All currently supported languages", Pearson VUE. 6.3 표의 (블로그)/(시험 가이드) 구분이 두 문서와 맞습니다. "사용 시작"은 "in use beginning"의 범위 안입니다 |
| 3 | L7 9.5 전체 목록 | 정확 | 시험 가이드 목록: Business AIB-C01 / Foundational AIF-C01·CLF-C02 / Associate SOA-C03·DEA-C01·DVA-C03·MLA-C02·SAA-C03 / Professional DOP-C02·AIP-C01·SAP-C03 / Specialty ANS-C01·SCS-C03 = 1·2·5·3·2 |
| 4 | L4(성격) Lambda 백서 | 정확, 결정대로 | PDF 표지 "November 2017 / This paper has been archived". 읽을거리 표(ko:100·en:101)에 표시, 9.5 행(ko:673·en:693), `lambda-whitepaper-alive`는 `link_check` 유지. `M15.yaml`은 3f78d82 이후 변경 없음(등재하지 않음) |
| 5 | L3 후속 과정 | 정확 | 블로그 "For developers seeking to fill in deeper technical gaps … hands-on, three-day format". "심화 과정"·"더 깊게 다루는" 표현이 범위 안. N.4 행에서 "후속" 삭제 확인 |
| 6 | C7 2장 모듈 이름 | 정확 | ko·en 14행 모두 각 모듈 H1과 글자 단위로 일치 |
| 7 | C7 N.4 5.1 행 | 정확 | 5.1 제목 "네 레벨"/"The Four Levels"와 일치 |
| 8 | L7 5.4 출처 줄 | 정확 | ML Specialty 페이지 "validates technical ability in implementing ML workloads in production and operationalizing them" |
| 9 | R7 소절 | 정확 | H3 삭제, 1장 끝 한 줄 |
| 10 | R3 중복 | 정확 | 5.1 표에서 Developer – Associate 행·출처 줄 삭제, 6.1로 안내. 6.1 DevOps Pro 행은 6.2 참조. 6.2 표에 자동 재인증이 남아 있고 Developer – Associate 페이지 원문("by earning the AWS Certified DevOps Engineer - Professional, which will automatically recertify")과 일치 |
| 11 | R5 | 정확 | 5.3 셋째 항목 한 문장 |

참고 중 en 한정어(L6) 두 곳도 ko와 맞게 고쳐졌습니다(en:25 "The most important fact", 9.3 "from the date you earned it").

### 4.3 절 제목·앵커와 새 차단 여부

| 항목 | 결과 |
|---|---|
| 제목 변경 | H3 두 개만 바뀜(삭제 1, 이름 변경 1). 목차는 H2만 담으므로 영향 없음. 옛 앵커(`이-세-줄로는…`, `생성형-ai-후속-과정`, `three-lines-are-not-enough`, `a-generative-ai-follow-on-course`)를 가리키는 링크가 `webapp/public/content`·`webapp/src` 어디에도 없음 |
| 교재 대조 문구(R6) | 추가된 줄 중 "슬라이드"·"courseware"·"slide"는 모두 9장(N장) 안. 3장의 "instructor-led"는 과정 형식 설명이라 해당 없음 |
| 출처 누락 | 새 사실(시험 가이드 일정·문항·점수·도메인 비중·범위 서비스)이 든 6.3·6.4에 tier1 출처 줄 3개가 붙음. 게이트 5·6번 통과 |
| deprecations ↔ N장 | `M15.yaml` 변경 없음, 9.1~9.3 표 행 변경 없음(en 9.3 끝 문단 문구만 바뀜). 1차에서 확인한 양방향 1:1이 유지됨 |
| citations | 신규 5건 `fetched_with: mcp`, URL 모두 tier1. `dva-c03-domains`·`dva-c03-new-services`의 partial 판정과 recheck_note가 원문과 맞음 |

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko:435, en:448 | "블로그는 Amazon Q 로 적고, 시험 가이드의 범위 서비스 목록은 **같은 자리에** Amazon Quick 을 올려 둡니다" / "puts Amazon Quick in the same place" | https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-in-scope-services.html (Machine Learning and Artificial Intelligence 범주: Amazon Bedrock, Amazon Bedrock AgentCore, Amazon Quick, Kiro. Amazon Q 없음). 블로그는 "New in-scope services: … Amazon Q, Kiro …" | "같은 자리"는 두 이름이 같은 항목이라는 대응을 암시하지만 어느 문서도 그 대응을 밝히지 않습니다(builder 보고서도 "같은 서비스인지 문서가 밝히지 않는다"고 적음). tier1 우선이므로 예: "Amazon Bedrock, Amazon Bedrock AgentCore, Kiro, Amazon Data Firehose, AWS PrivateLink. 블로그는 여기에 Amazon Q 를 더 적지만, 시험 가이드의 범위 서비스 목록에는 Amazon Q 가 없고 Amazon Quick 이 있습니다. 두 이름의 관계는 문서가 밝히지 않습니다." ko·en 함께 |
| 권고 | L7 | `pipeline/facts/citations/M15.json`:634 (`dva-c03-schedule-guide`) | claim "비교 페이지는 DVA-C03 을 2026년 12월 1일부터 쓰는 시험으로 적는다", url `…/developer-associate-03.html` | 12월 1일은 시험 가이드 본 페이지에 없고 https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-comparison.html 에만 있음 | 12월 1일 문장을 `dva-c03-domains-guide`(비교 페이지 URL) claim으로 옮기거나 비교 페이지 URL로 별도 항목을 만듭니다. 본문 출처 줄에는 두 페이지가 모두 있어 본문은 고칠 필요 없음 |
| 참고(판단 보류) | L2·C | ko:25, en:25 ↔ ko:676, en:696 | 표기 설명 "**DVA-C03 으로 개정되었습니다.**" ↔ 9.5 "어느 쪽이 최신인지 확인하지 못했습니다" | tier1 시험 가이드(등록 과거형, C02 마지막 응시일 11-30 경과)는 "개정되었다"를 뒷받침함. `/certification/`의 "Coming soon … Developer -- Associate exams are being updated"는 2026-12-22에도 그대로 | tier1 근거가 있어 단정 자체는 틀리지 않았다고 보고 보류합니다. 두 문장의 수위를 맞추려면 "시험 가이드 기준으로 DVA-C03 으로 개정되었습니다"처럼 출처를 앞에 둡니다 |
| 참고 | R3 | ko:673, en:693 | "PDF 표지에서 … 확인했습니다. 보관 표기는 PDF 표지에서 확인했으나 …" | — | 한 칸 안에서 같은 말이 두 번 나옵니다. 윤문 단계에서 한 번으로 줄입니다 |
| 참고 | C2 | README, M16 | check_consistency 32건 | cross-module-notes M15-1·M15-2 | M16 재집계 때 처리. 이번 지적 대상 아님 |

## 6. 검증 불가 · 판단 보류

| 구분 | 항목 | 사유 |
|---|---|---|
| 검증 불가 | 없음 | 이번 범위의 출처 12개를 모두 읽음 |
| 판단 보류 | 표기 설명 "개정되었습니다"의 수위 | 위 참고 표 첫 행 |
