# M15 검증 보고서 (content-verifier)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M15 과정 마무리. ko `webapp/public/content/M15-WrapUp_Summary.md`(680줄), en `webapp/public/content/en/M15-WrapUp_Summary.md`(702줄), `pipeline/facts/citations/M15.json`(65건), `pipeline/facts/deprecations/M15.yaml`(9건) |
| 범위 | 전체 (절차 1~4. 5 문체 잔존은 윤문 전이라 생략) |
| 기준 커밋 | `84d3b37` (builder 재검증). 비교 `015ecc7..84d3b37` |
| builder 보고서 | `.agents/tasks/builder/20261222-1115-M15-revalidation.md` |
| 검증일 | 2026-12-22 |
| 다시 읽은 출처 | 본문에 나오는 AWS URL 24개 전부. `web_fetch` 21개(aws.amazon.com 자격증·Skill Builder·블로그·지원·램프업 등, 강의식 과정 두 경로는 301 대상만 확인), `curl -L` 16개(교재 URL 리디렉션, `www.aws.training`, `explore.skillbuilder.aws`, `workshops.aws`, 백서 PDF), PDF 본문 1개(`pdftotext`), tier1 MCP 5건(요금 백서는 읽기 실패, 추가로 찾은 DVA-C03 시험 가이드·비교 페이지·시험 가이드 목록·ANS-C01 가이드). 원본 덱 슬라이드 7 배지 그림 13개를 직접 열어 봄 |

모듈 범위: 과정 목표 세 줄과 14개 모듈 요약, 후속 학습 자원(백서·후속 과정·Skill Builder), AWS Certification 레벨과 이 과정에 맞는 자격증(Developer – Associate), 재인증, 시험 준비 4단계, 시험 등록·응시, 과정 피드백. 교재 슬라이드 15장 범위 안이고, 자격증 개정·종료는 시점에 따라 자주 바뀌는 내용입니다.

## 2. 판정

**FAIL (차단 1)** · 권고 11 · 참고 10(판단 보류 1 포함)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M15-WrapUp_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M15-WrapUp_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 32건. 전부 M16 2.1 표(M02~M15, ko·en)와 README 수치. M15 행은 문서 (24, 7, 12, 1, 4) / deprecations (9, 3, 5, 0, 1). 지시에 따라 `참고`로만 둡니다(cross-module-notes M15-1에 이미 있음) |

## 4. 발견

### 차단

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 차단 | L2 | ko:174, en:177 | "AWS Classroom Training (라이브) \| … \| 유료" / "\| Paid \|" | https://aws.amazon.com/training/digital/ (Learn from AWS experts 절에 요금 언급 없음), https://aws.amazon.com/training/classroom/ (요금 언급 없음). citations `sb-learning-modes` claim에도 유료가 없음. 015ecc7 이전부터 있던 서술 | "제공 조건" 칸에서 "유료"를 빼고 문서가 말하는 범위(대면 또는 가상, 공개 세션 또는 팀 전용 세션)만 두거나 "—"로 둡니다. 요금을 밝힌 허용 도메인 페이지를 찾으면 근거를 기록하고 출처 줄을 답니다. ko·en 함께 |

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L1(tier1 우선) | ko:419, en:433 | "블로그는 **도메인 구조는 그대로**이고 안에 들어가는 내용이 바뀐다고 안내합니다" | tier1 https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-comparison.html : DVA-C02 32/26/24/18% → DVA-C03 30/26/22/22%, Domain 3 이름 "Deployment" → "Testing and Deployment". 블로그 문장("The four domains remain unchanged")과 tier1이 다름 | 같은 사실이 tier1에 있으므로 시험 가이드 비교 페이지를 인용하고 "도메인 네 개는 유지되고, 비중과 3번 도메인 이름이 바뀌었다(C02→C03)"로 고칩니다. 6.4 통합 표·태스크 2.3도 같은 페이지로 대조됩니다(일치 확인함) |
| 권고 | L7 | ko:25·398·670, en:25·412·692 | "이 자료는 개정이 그 일정대로 진행되었는지 확인하지 못했습니다" | tier1 https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html : "Registration for the updated version of the exam (DVA-C03) opened on October 27, 2026. The last day to take the current version of the exam (DVA-C02) is November 30, 2026." 비교 페이지: "the DVA-C03 exam (in use beginning December 1, 2026)". 채점 50문항·비채점 15문항·합격 720점도 가이드에 있음. 시험 가이드 목록(https://docs.aws.amazon.com/aws-certification/latest/examguides/aws-certification-exam-guides.html)은 Developer – Associate 가이드를 DVA-C03 으로 싣고 있음 | builder가 찾지 못한 tier1 근거입니다. 표기 설명·6.3·9.5를 이 가이드 기준으로 고치고(시간 130분·응시료 150 USD는 가이드에 없어 블로그 기준으로 남김), citations `dva-c03-schedule`·`dva-c03-exam-details`에 tier1 항목을 더하거나 재판정합니다. 목록 페이지의 "Coming soon" 표시는 함께 적어도 됩니다 |
| 권고 | L7 | ko:667, en:689 | "현재 제공되는 AWS Certification **전체** 목록 \| … Professional 범주가 동적으로 로딩되어 읽지 못했습니다" | tier1 시험 가이드 목록: Business AIB-C01, Foundational AIF-C01·CLF-C02, Associate SOA-C03·DEA-C01·DVA-C03·MLA-C02·SAA-C03, Professional DOP-C02·AIP-C01·SAP-C03, Specialty ANS-C01·SCS-C03 | 9.5 사유를 갱신하거나, 필요한 범위(예: Professional 범주 확인)만 tier1로 확인해 행을 정리합니다. 본문에 전체 목록 표를 새로 넣을 필요는 없습니다(범위) |
| 권고 | L4(성격) | ko:103, en:105 | "Serverless Architectures with AWS Lambda (백서) \| [PDF](https://d1.awsstatic.com/whitepapers/serverless-architectures-with-aws-lambda.pdf)" | PDF 표지(2026-12-22 `curl` + `pdftotext`): "November 2017 / This paper has been archived / For the latest technical content, refer to the AWS Whitepapers & Guides page". citations `lambda-whitepaper-alive`는 `link_check`(내용 안 읽음)이고 본문은 이 PDF로 내용 주장을 하지 않음(확인함) | 읽을거리 표에서 현재 자료처럼 보이지 않게 "2017년 11월 판, AWS가 보관(archived) 처리" 표시를 붙입니다. deprecations 등재 여부와 `fetched_with` 값은 사용자 판단 표 1번 참조. deprecations에 등재되지 않은 항목이라 L4 차단 기준(`ended` 항목) 밖으로 보고 권고로 둡니다 |
| 권고 | L3 | ko:140, en:142 | "이 과정을 마친 개발자를 위한 후속 과정이 하나 더 있습니다" | https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/ : "For developers seeking to fill in deeper technical gaps … aligns with the role's focus on production-ready solutions." Developing on AWS 후속이라는 표현 없음 | "생성형 AI 개발 기술을 더 깊게 다루는 강의식 과정입니다"처럼 블로그 범위로 줄입니다. N.4 행(ko:653, en:675 "후속 강의식 과정")도 같이 |
| 권고 | C7 | ko:56~91, en:57~92 (2장 표의 모듈 이름) | "2. AWS에서 웹 애플리케이션 구축", "3. 개발 환경 시작하기", "6. 스토리지 애플리케이션 처리", "8. 데이터베이스 애플리케이션 처리", "9. 컴퓨팅 서비스 처리", "10. API Gateway로 리팩터링", "11. 마이크로서비스 아키텍처", "12. 사용자에게 액세스 권한 부여" | 각 모듈 H1·`navigationTree.js`: "AWS에 웹 애플리케이션 구축", "AWS에서 개발 시작하기", "스토리지 작업 처리", "데이터베이스 작업 처리", "애플리케이션 로직 처리", "API 관리", "모던 애플리케이션(Modern Application) 구축", "내 애플리케이션의 사용자에게 액세스 권한 부여하기". en도 같은 차이(예: "Refactoring with API Gateway" ↔ "Managing the APIs", "Microservice Architecture" ↔ "Building a Modern Application", "Processing Your Compute Service" ↔ "Processing Your Application Logic") | 모듈 이름을 각 모듈 H1과 같게 맞춥니다. 내용 칸은 각 모듈 H2와 맞는지 확인했고 큰 차이는 없습니다 |
| 권고 | C7 | ko:656, en:678 | N.4 "레벨 소개 슬라이드의 제목 \| … 그 문구를 절 제목으로 씀 \| 5.1절" | 5.1 실제 제목은 "5.1 네 레벨"(en "5.1 The Four Levels") | 행 내용을 실제 제목에 맞추거나("5.1절 제목은 '네 레벨'로 씀") 행을 정리합니다 |
| 권고 | L7 | ko:277, en:286 | 5.4 표 "Machine Learning Engineer – Associate \| … ML 워크로드를 프로덕션에 구현하고 운영화하는 기술을 검증합니다" | 근거 `mle-associate-description`의 URL은 https://aws.amazon.com/certification/certified-machine-learning-specialty/ 인데 5.4 출처 줄에 없음(5.3에만 있음). 목록 페이지 문구는 "Position yourself for in-demand technical ML roles" | 5.4 출처 줄에 ML Specialty 페이지를 더합니다. 게이트는 H2 단위라 통과하지만 소절 근거가 떨어져 있습니다 |
| 권고 | R7 | ko:40~43, en:40~44 | "### 이 세 줄로는 부족합니다 / 세 줄은 14개 모듈을 대표하기에 너무 짧습니다" | 교재 과정 목표를 평가하는 메타 서술. 정보는 "2장에 모듈별 지도가 있다"뿐 | 소절을 지우고 1장 끝에 "모듈별로 펼친 표는 2장에 있습니다" 한 줄만 둡니다(H3이라 목차 영향 없음) |
| 권고 | R3 | ko:218·339·366·455, en:222·353·380·470 | Developer – Associate 권장 경험 "1년 이상"이 5.1 표, 6.1 표, 6.4 목록에 세 번. DevOps Pro 자동 재인증이 6.1 표와 6.2 표에 두 번 | — | 5.1 자격증별 표의 Developer – Associate 행을 빼고 6.1을 가리키거나, 6.1 표의 DevOps Pro 행에서 재인증 문장을 빼고 6.2를 가리킵니다 |
| 권고 | R5 | ko:259, en:268 | "2024년에 은퇴한 세 자격증의 시험 준비 자료도 함께 종료되었습니다 … 마지막 이용일은 각각 4월 8일과 4월 29일이었습니다" | https://aws.amazon.com/blogs/training-and-certification/aws-certification-retirements-and-launches/ (내용은 일치) | 2024년에 끝난 전환 안내라 지금 수강생에게 쓸모가 적습니다. "준비 자료도 함께 종료되었습니다" 한 문장으로 줄입니다 |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고(판단 보류) | L2 | ko:25·335, en:25·349 | "이 과정에 대응하는 자격증 시험 AWS Certified Developer – Associate" / "이 과정에 대응하는 자격증입니다" | Developing on AWS ↔ Developer – Associate 대응을 밝힌 허용 도메인 페이지를 이번에 찾지 못함. 과정 페이지는 skillbuilder.aws(허용 목록 밖)로 리디렉션. 교재는 자격증을 특정하지 않음 | 널리 쓰이는 대응이고 사실 오류 근거도 없어 보류합니다. 단정을 줄이려면 "개발자 직무 자격증"으로 쓰거나 근거를 찾습니다 |
| 참고 | R5 | ko:291, en:302 | "베타 버전의 마지막 응시일이 2026년 3월 31일이라고 안내합니다" | 블로그 수정본(2026-03-17) | 지난 베타 일정이라 빼도 됩니다 |
| 참고 | R3 | ko:634, en:655 | "종료된 자격증에 대해 다시 강조합니다 …" | 5.3과 같은 내용 | N장이라 보존 대상입니다. 윤문 때 한 줄 참조로 줄일지 판단 |
| 참고 | L6 | ko:25, en:25 / ko:634, en:655 | ko "가장 중요한 사실 하나를 앞에 둡니다" ↔ en "One fact goes first." / ko "취득일로부터 3년간 유효" ↔ en "stays valid for three years" | 사실 차이는 아니고 en이 한정어를 뺌 | en에 "most important", "from the date you earned it"를 맞춥니다 |
| 참고 | L5(시점) | ko:251, en:259 | Advanced Networking – Specialty "2026년 12월 31일 종료 예정" | https://aws.amazon.com/certification/ "(retires December 31, 2026)". 개별 페이지·tier1 ANS-C01 가이드에는 종료 안내 없음 | 9일 뒤 지난 날짜가 됩니다. 교재 배지 그림에 있는 자격증이므로 종료가 반영되면 deprecations `ended` 등재와 N.3 행이 필요합니다(사용자 판단 표 3번) |
| 참고 | 표기 | ko:155, en:158 | "### 4.1 무엇인가"(🔄 없음) | 교재 600여 개 → 900개 이상(9.2에 등재) | 바뀐 값을 싣는 절이므로 🔄를 붙일지 판단(헤딩 앵커가 바뀌지는 않음: 끝 이모지는 슬러그에서 제거) |
| 참고 | L7 | ko:672, en:694 | 9.5 "'시험 목록을 게시하지 않는다'는 안내 … 찾지 못해 실지 않았습니다" | tier1 DVA-C03 가이드: "This guide does not provide a comprehensive list of the content on the exam", 가이드에 In-Scope/Out-of-Scope AWS Services 목록이 있음 | 교재 문장(서비스 목록을 게시하지 않음)은 지금 가이드 구성과 다릅니다. 다음 재검증 때 이 근거로 9.5 행을 정리할 수 있습니다 |
| 참고 | C2·C4 | README, M16 | check_consistency 32건, M16 875행 "Specialty 자격증 4건 종료" | cross-module-notes M15-1에 이미 있음 | M16 재집계 때 처리. 새 행 추가 안 함 |
| 참고 | C5 | README:39·367 | 검증일 2026년 8월 25일 | 모듈·citations·deprecations는 2026-12-22로 일치 | M16·README 재집계 때 처리 |
| 참고 | R7 | ko:330·360, en:344·374 | "수강생이 가장 먼저 묻는 질문이라 여기서 답합니다", "취득 후 가장 중요한 내용입니다. 모르면 만료됩니다." | — | 윤문 단계에서 처리 |

## 5. builder 주장 확인

### refuted · partial · time_sensitive (전 → 후)

| id | builder 판정 | 확인 결과 |
|---|---|---|
| `genai-dev-pro-prep-steps` | refuted | 맞음. 페이지 Exam Prep Plan 2단계가 Official Pretest, 4단계가 Official Practice Exam. 본문 7.2 표 일치 |
| `dva-c03-schedule` | partial | 블로그 내용은 일치. 다만 tier1 시험 가이드가 등록 시작을 과거형으로 쓰고 DVA-C03 을 2026-12-01부터 쓰는 시험으로 적음(권고 2번째 행) |
| `dva-c02-or-c03` | partial | 맞음. 선택 표 삭제는 L5 처리로 적절 |
| `dev-assoc-next-certs` | partial | 맞음. Developer 페이지는 SysOps 표기, CloudOps 페이지는 SOA-C03부터 새 이름·소급 없음 |
| `followup-courses-moved-to-skillbuilder` | partial | 맞음. 두 `aws.amazon.com/training/classroom/...` 경로는 skillbuilder.aws로 301, `www.aws.training/SessionSearch` 두 주소는 리디렉션 없이 200 |
| `dva-c03-exam-details` | time_sensitive | 블로그 값 일치. tier1 가이드로 채점 50·비채점 15·720점 확인 가능 |
| `cert-hub-advanced-networking-retirement` | time_sensitive | 목록 페이지 "(retires December 31, 2026)" 확인 |
| `cert-hub-developer-coming-soon` | time_sensitive | 목록 페이지 "Coming soon … Developer -- Associate exams are being updated" 확인 |

그 밖의 web_fetch 근거(Skill Builder 규모·학습 방식·구독·Skills Profile, 마이크로크리덴셜, 재인증 3년/1년·90일·구독, Cloud Quest 재인증 6개월, 온라인 감독 조건·언어별 시간·토글, 2024 은퇴 세 자격증 날짜·이유, ML Specialty 마지막 응시일·보유자 FAQ, GenAI Dev Pro 시험 정보·권장 경험, MLA-C02 일정, SCS-C03, Advanced Generative AI 과정, 6.4 표 전부)는 본문과 일치했습니다. 교재 URL 리디렉션 4건(`exams`·`aws-builder-labs`·`on-demand`·`welcome.html`)과 `explore.skillbuilder.aws/learn`→`skillbuilder.aws`, `workshops.aws`→`builder.aws.com/build/workshops`도 curl로 같은 결과였습니다.

### deprecations 24 → 9건 (빼거나 옮긴 15건)

원본 덱 슬라이드 7 배지 그림(`ppt/media/image26~38.png`)을 직접 열었습니다. Cloud Practitioner, AI Practitioner, Solutions Architect·Developer·CloudOps Engineer·Machine Learning Engineer·Data Engineer Associate, Machine Learning·Security·Advanced Networking Specialty, Solutions Architect·DevOps Engineer·Generative AI Developer Professional 13개입니다. builder 판독과 같습니다. Data Analytics·Database·SAP on AWS 는 그림에 없습니다.

| 뺀/바꾼 항목 | 판단 | 정보 보존 |
|---|---|---|
| `cert-list-outdated` (incorrect) | 적절. 배지 13개 중 ML Specialty만 종료(별도 ended), 나머지는 지금도 목록·시험 가이드에 있음 | ML Specialty ended로 대체, 2024 은퇴는 N.4 |
| `untitled-slide` (incorrect) | 적절(교재 오류가 아니라 서식) | N.4 행 있음. 다만 행 내용이 5.1 제목과 다름(권고 C7) |
| `followup-course-url-unlabeled` (incorrect) | 적절(추정에 기댄 등재) | N.5 행 있음 |
| `skillbuilder-course-count` incorrect→changed | 적절. 슬라이드 본문 "600여 개"는 지금 900개 이상과 다르고, 노트 "600개가 넘는"은 지금도 참 | N.2 행 있음 |
| `exam-prep-step4-name` (changed) | 적절. 4단계가 지금도 Official Practice Exam | 삭제가 맞음 |
| `exam-prep-tools-expanded`·`sb-classroom-structure`·`dev-associate-exam-revision`·`security-specialty-revision`·`followup-course-urls` (changed) | 적절. 교재가 틀린 것이 아니라 교재에 없는 내용 | 모두 N.4 행 있음 |
| `skillbuilder-url`·`workshops-url` (changed) | 자율 진행 방침("새 도메인 필요 → 등재하지 않고 N.5")과 맞음 | N.5 행 있음 |
| `aws-training-portal` (discouraged) | 적절. 비권장을 말하는 문서 없음, `www.aws.training`은 200 | N.5·3장·8.3에 남음 |
| `data-analytics`·`database`·`sap-on-aws-specialty-ended` | 적절. 교재 배지 그림에 없음 | 5.3 표와 N.4 행 |

지나친 삭제는 없습니다. N장 표 ↔ deprecations는 양방향 1:1이고 상태-절도 맞습니다(9.1 3행 = incorrect 3, 9.2 URL 4행 + 수치 1행 = changed 5, 9.3 1행 = ended 1, 9장 머리 "총 9건 … 3·5·0·1"). `ml-specialty-ended`는 5.3 표(마지막 응시일, 재인증 기한, 대체), 5.4 도입, 9.3에 지원 종료로 표시되어 있고 현재 자격증처럼 쓴 곳이 없습니다(L4 통과).

### `d1.awsstatic.com` 백서

본문은 이 PDF를 읽을거리 표의 링크로만 쓰고 내용 주장에 쓰지 않습니다(`link_check` 한계 안). 다만 PDF 자체가 2017년 11월 판이며 보관(archived) 처리되어 있어 권고로 올렸습니다.

## 6. 검증 불가 · 판단 보류

| 구분 | 항목 | 사유 |
|---|---|---|
| 검증 불가 | How AWS Pricing Works (`docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/`) 본문 | MCP `read_documentation`이 "Page failed to be simplified from HTML"로 실패. 근거 `pricing-whitepaper-url`은 URL 주장(`link_check`)이라 curl로 `welcome.html` → 디렉터리 경로 1회 리디렉션·200을 확인했고 판정에 영향 없음 |
| 검증 불가 | 강의식 두 과정의 리디렉션 도착 페이지(skillbuilder.aws) 내용 | 허용 목록 밖. 301 대상 주소만 확인 |
| 판단 보류 | "이 과정에 대응하는 자격증"(ko:25·335) | 위 참고 표 첫 행 |

## 7. 사용자 판단이 필요한 항목 (의견 포함)

| # | 항목 | 선택지 | 의견 |
|---|---|---|---|
| 1 | 보관 처리된 Lambda 백서(2017년 11월 판)를 교재 대비 변경으로 등재할지 | (a) deprecations `discouraged` 신규 등재 + N.3 행 + 3장 표시. M15 9→10건이 되어 M16·README 집계도 바뀜 (b) 본문 3장에 표시만 하고 등재하지 않음 | (a)가 규칙 3("교재를 조용히 고치지 않기")에 맞습니다. 근거는 허용 도메인(`d1.awsstatic.com`) PDF 표지입니다. 걸리는 점은 `fetched_with` 값입니다. PDF는 `web_fetch`가 읽지 못해 `curl`+`pdftotext`로 읽었고 허용 값(`mcp`/`web_fetch`/`link_check`)에 해당하는 것이 없습니다. 메인 에이전트가 정하지 못하면 (b)로 두고 9.5에 "보관 표기는 PDF 표지에서 확인했으나 근거 기록 방식이 없어 등재하지 않음"으로 적는 것을 권합니다 |
| 2 | tier1 시험 가이드(`docs.aws.amazon.com/aws-certification/`)를 M15 근거로 새로 쓸지 | 새 도메인이 아니라 tier1이라 등재 절차가 필요 없음 | 쓰는 것을 권합니다(tier1 우선 규칙). 6.3·6.4·9.5의 "확인하지 못함"과 도메인 비중 서술이 정리됩니다 |
| 3 | Advanced Networking – Specialty 종료(2026-12-31) 반영 시점 | 지금은 N.4 유지, 종료일 뒤 재검증 때 `ended` 등재 | 지금 상태 유지를 권합니다. 종료일 전이라 교재 배지 서술은 아직 참입니다. M16 재집계를 2027-01-01 뒤에 하면 그때 함께 반영합니다 |
