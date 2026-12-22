# M13 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M13-DevOps_Summary.md`, `webapp/public/content/en/M13-DevOps_Summary.md` |
| 범위 | 바뀐 절만 (윤문 검증, `.agents/tasks/polish-verify-brief.md` 기준) |
| 비교 | `git diff b355be4 68bb474 -- <두 M13 파일>` (ko 윤문 `ed7601e`, en 윤문 `68bb474`). `bf04d48`(builder 보고서의 기준)과 `b355be4` 사이에 M13 파일 변경은 없음 |
| 기준 커밋 | `0153da9` (`git log -1 --format=%h`, 검증 시점 HEAD. `68bb474..HEAD` 사이 M13 파일 변경 없음) |
| 다시 읽은 출처 | 0건. 윤문 검증이라 출처 내용 재조회는 범위 밖이고, 두 파일의 URL 집합은 윤문 전후가 같음(절별 토큰 대조). `validate.py`를 링크 검사 포함으로 돌려 통과 |
| builder 보고서 | `.agents/tasks/builder/20261222-1425-M13-polish.md` |

## 2. 판정

**PASS** (차단 0, 권고 2, 참고 5)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M13-DevOps_Summary` (링크 검사 포함) | ko 통과, en 통과 (`2개 대상 검사 완료 · 통과 2 · 실패 0`) |
| `python3 pipeline/check_parity.py M13-DevOps_Summary` | 일치 (`1개 모듈 · 일치 1 · 불일치 0`) |
| `python3 pipeline/check_consistency.py` | `집계 검사: 불일치 0건` |

## 4. 사실 보존 확인 (brief 1번)

윤문 전(`b355be4`)과 뒤(`68bb474`)를 `##` 절 14개 단위로 나눠 다음 토큰을 셌습니다. ko·en 모두 절 목록이 같고, 아래 토큰은 모든 절에서 차이가 0입니다.

| 토큰 | 결과 |
|---|---|
| 숫자 | 차이 0 |
| URL | 차이 0 |
| 인라인 앵커 `](#…)` | 차이 0 |
| 그림 링크와 alt (`m13-sam-workflow`, `m13-template-to-cloud`, ko 1581·1585행, en 1586·1590행) | 차이 0. PNG 4개 존재, 마지막 변경 커밋 `94ebca1`(윤문 전) |
| 출처 줄 `> — 출처:` / `> — Source:` | 차이 0 |
| 🆕 🔄 ⚠ | 차이 0 |
| 코드 펜스, 굵은 글씨 표지 `**`, 표 행 수 | 차이 0 |
| 헤딩 | diff에 헤딩 줄 없음 |

부정·한정 표현의 증감은 diff에서 하나씩 봤습니다.

| 위치 | 변화 | 판단 |
|---|---|---|
| ko 733 | "핵심만 미리 말하면," 삭제 | 메타 서술 삭제. 사실 그대로 |
| ko 1093 / en 1098 | "드러나지 않는" → "없는", "does not spell out" → "does not define" | 권고 1·2 (아래) |
| ko 2122 / en 2132 | "놓으면 … 드러나지 않습니다" → "놓아도 … 드러나지 않습니다", "never reveals" → "does not reveal" | 사실 그대로. 바로 뒤 문장이 두 개념을 정의하므로 "배포 구성과 배포 유형"이라는 명시가 맞음 |
| ko 2502 / en 2513 | "정직하게 남겨 둡니다." → "아래는 확인하지 못한 항목입니다." | 11.5 제목(검증하지 못한 항목)과 같은 범위 |
| en 2439 | "are therefore not something external documentation can verify" → "so external documentation cannot verify them" | 같은 뜻 |

builder가 확인을 부탁한 문장(4.3, 8.1, 8.7, 10.1, 11.5)은 모두 뒤 문장의 사실과 같은 내용이고 새 주장을 더하지 않습니다. ko "흉내내는 → 흉내 내는"은 띄어쓰기 교정입니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | P5 | `webapp/public/content/M13-DevOps_Summary.md:1093` | "표에 정의가 없는 메커니즘은 아래에 정의를 적습니다." | 같은 파일 1078~1085행(지원 여부 표, 메커니즘 6개 모두 정의 칸 없음)과 1094~1099행(정의 표는 Lambda 권한 부여자·IAM 권한·리소스 정책 3개만) | 윤문 전 문장은 "표만으로는 정의가 드러나지 않는 메커니즘"이라 고른 일부를 뜻했지만, 새 문장은 "정의가 없는 메커니즘은 (모두) 아래에 적는다"로 읽혀 Cognito 사용자 풀·API 키·OAuth 2.0/JWT 권한 부여자도 아래에 있을 것처럼 보입니다. 예: "위 표만으로는 뜻을 알기 어려운 세 메커니즘의 정의를 아래에 적습니다." |
| 권고 | P5 | `webapp/public/content/en/M13-DevOps_Summary.md:1098` | "Definitions for the mechanisms that the table does not define:" | 같은 파일 1083~1090행, 1099~1104행 | ko와 같은 범위 문제이고, 동사 없는 문장 조각입니다. 예: "The table above does not explain three of the mechanisms. Their documented definitions are below." ko를 고친 뒤 같은 뜻으로 맞춥니다 |
| 참고 | P2 | `webapp/public/content/en/M13-DevOps_Summary.md:1208` | "**Docker becomes necessary at a different point.** … In other words Docker is not on the prerequisites list" | ko 1203행 "도커가 필요한 시점은 따로 있습니다." | "at a different point"는 무엇과 다른 시점인지 바로 읽히지 않습니다. 예: "**Docker is needed at a later step.**" 또는 "**Docker is needed for local testing.**"로 쓰고 뒤 문장의 중복을 줄일 수 있습니다. "In other words" 뒤 쉼표가 빠져 있습니다(윤문 전부터 있던 것) |
| 참고 | P2 | `webapp/public/content/en/M13-DevOps_Summary.md:275, 341, 2517` | "Note that …" (3곳) | no-ai-slop 군더더기 도입 | 윤문에서 두 곳(1096, 2109)은 정리했고 세 곳이 남았습니다. 83·2459행의 "states in a Note that"은 문서의 Note 상자를 가리키므로 해당하지 않고, 2061행은 코드 주석입니다. 고치지 않아도 됩니다 |
| 참고 | P2 | `.agents/tasks/builder/20261222-1425-M13-polish.md` 3장 | "진단 결과 위험도 low(점수 2)" | `protect_markup.py mask` → `prepare_monolith_input.py` 재실행 결과: 윤문 전(`b355be4`) `risk_score=5`, `risk_band=medium`, 윤문 뒤 `risk_score=5`, `risk_band=medium`, `route_hint=heavy`(83,300자 초장문 사유) | 보고서 기록의 수치가 재현되지 않습니다. 윤문 판단(지점 수정)에는 영향이 없지만 다음 보고서에는 실행한 명령과 함께 수치를 적어 주세요. 남은 표지: 결론 전환어 "따라서" 2(574, 2130행, 모두 인과 연결로 적절), "신중하게" 1(156행, 원문 정의 번역) |
| 참고 | 보류 | `webapp/public/content/M13-DevOps_Summary.md:1627` / `en:1632` | "다음과 같이 설명하는 자료도 있습니다." 뒤에 인용문 "> 참고: 일부 언어(예: .NET 또는 Python)에서는 `-use-container` 옵션을 사용할 수 없습니다." | `.agents/tasks/polish-brief.md` 21행, `cross-module-notes.md` 14 | 판단 보류. 교재 문장을 인용해 부정하는 "흔한 오해" 구조가 남아 있습니다. polish-brief는 "교재를 이름으로 부르지 않는 일반 서술로 바꾸되 사실은 그대로 둡니다"라고 하므로 현재 문장은 그 기준을 지킵니다. 다만 메모 14의 원래 방향("교재 문장을 인용하지 않고 현재 사실만 서술")까지 적용할지는 전 모듈 기준으로 정할 일이라 등급을 올리지 않습니다 |
| 참고 | 보류 | `webapp/public/content/M13-DevOps_Summary.md:2482` / `en:2493` | ko "두 가지로만 보면 ECS가 빠지고", en "Seeing only two types omits ECS" | 같은 행의 "컴퓨팅 플랫폼 세 개", 10.1절 "배포 유형 두 가지" | 판단 보류. "두 가지"가 컴퓨팅 플랫폼 두 개인지 배포 유형 두 개인지 윤문 전("두 갈래", "branches")부터 모호했습니다. en의 "types"는 이 모듈에서 정의한 용어 "deployment types"(현재 위치·블루/그린)로 읽힐 수 있어 "ECS가 빠진다"와 맞지 않을 수 있습니다. 의도가 플랫폼이면 "two platforms"/"플랫폼을 두 개로만"으로 씁니다 |

## 6. 그 밖의 확인 (brief 2~5번)

| 항목 | 결과 |
|---|---|
| 헤딩·앵커 변경 | 없음. ko·en 목차와 본문 참조는 게이트 2번과 `check_parity.py` 통과 |
| 본문의 교재 대조 문구 (11장·표기 설명·목차 밖) | ko 1~2421행에서 "교재는", "슬라이드", "강사 노트", "책에는" 없음(19·23·24·27·76행은 목차·표기 설명·11장 링크). en 1~2432행도 같음 |
| 날짜 없는 시점어 | ko "최신(latest)" 3곳(2119, 2145, 2239행)과 en "latest" 4곳은 CodeDeploy·SAM 문서의 `latest` 수정 버전·코드 용어라 시점어가 아님. "최근", "새로운"은 없음 |
| en 본문 em dash | 출처 줄, 헤딩, 빈 칸 `—` 표기 말고는 932행(빈 칸 표기 `—` 설명), 2439행(근거 칸 `—` 설명), 2443행(11.1 교재 기재 열 원문)뿐. 모두 남겨야 하는 것 |
| ko 문체 | 윤문 변경률이 낮아(문장 1.5%) 위험도 수치는 전후 같음. 번역투·피동 남용 지표(T1~T8)는 낮음. 추가 지적 없음 |

## 7. 검증 불가 목록

없음.

## 8. 판단 보류 목록

| 위치 | 이유 |
|---|---|
| ko 1627 / en 1632 (9.2 "흔한 오해" 인용 구조) | polish-brief 기준은 충족. 메모 14의 "교재 문장 인용 자체를 없앤다"를 적용할지는 전 모듈 공통 결정 사항 |
| ko 2482 / en 2493 ("두 가지", "two types") | 윤문 전부터 지시 대상이 모호. 의도를 원작성자가 정해야 함 |
