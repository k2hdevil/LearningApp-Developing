# M12 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M12-Access_Summary.md`(ko), `webapp/public/content/en/M12-Access_Summary.md`(en) |
| 범위 | `바뀐 절만`(윤문 검증, `.agents/tasks/polish-verify-brief.md`) |
| 비교 구간 | `b355be4..6e0e355` (한국어 윤문 `2022b48`, 영어 윤문 `588517e`, 보정 `6e0e355` 모두 포함. `git merge-base --is-ancestor`로 확인) |
| 구간 밖 변경 | `cc368a9..b355be4`, `0213837..b355be4`, `6e0e355..HEAD`에서 두 M12 파일 변경 없음. 워킹 트리 깨끗함 |
| 기준 커밋(검증 시점 HEAD) | `bf04d48` |
| 다시 읽은 출처 수 | 0. 윤문 구간에서 URL·출처 줄 집합이 그대로라 외부 출처 재조회 대상이 없음 |
| builder 보고서 | `.agents/tasks/builder/20261222-1520-M12-polish.md` |

## 2. 판정

**PASS** (차단 0, 권고 4, 참고 7. 976행 반복은 ko·en을 각각 1건으로 셈)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M12-Access_Summary` (링크 검사 포함) | ko 통과, en 통과. `2개 대상 검사 완료 · 통과 2 · 실패 0` |
| `python3 pipeline/check_parity.py M12-Access_Summary` | `일치`. `1개 모듈 · 일치 1 · 불일치 0` |
| `python3 pipeline/check_consistency.py` | `집계 검사: 불일치 0건` |

### 사실 토큰 대조 (b355be4 → 6e0e355, 전체 문서)

| 토큰 | ko | en |
|---|---|---|
| 숫자 | 1024 동일 | 966 동일 |
| URL | 167 동일 | 167 동일 |
| 인라인 코드 | 872 동일 | 867 동일 |
| 그림 링크·alt | 1 동일 | 1 동일 |
| 출처 줄 | 93 동일 | 93 동일 |
| 헤딩 | 91 동일 | 91 동일 |
| 🆕 / 🔄 | 44 / 30 동일 | 44 / 30 동일 |
| 인라인 앵커 | 212 동일 | 212 동일 |
| 굵은 글씨 구간 | 7곳 문구 변경 | 5곳 문구 변경 |

굵은 글씨 구간의 변경은 모두 아래 diff 검토에서 하나씩 보았고, 주장의 대상·범위·조건이 그대로입니다(3.5 요금제 문장, 3.7 공동 책임, 5.4 🆕 도입, 6.7 🆕 도입, 6.9 🆕 도입, 7.5 "네 가지", 8.3 🆕 도입).

그림: `/diagrams/m12-user-pool-identity-pool-flow.ko.png`·`.en.png` 링크와 alt 문구가 ko·en 모두 윤문 전과 같습니다(246행). PNG와 그림 소스는 `b355be4` 이후 바뀌지 않았습니다.

### 절별 대조 요약

| 절 | 바뀐 곳 | 판단 |
|---|---|---|
| 1장 | "짚어 → 정리해", 요금제 표 칸 "갈립니다 → 쓸 수 있는지가 달라집니다" | 사실 동일 |
| 2.2 | "책임이자 당면 과제이고 … 해결하는 솔루션 → 책임이고 … 맡는 서비스"(en "challenges" 삭제, "solution → service") | ko·en 같은 방향. 사실 동일 |
| 3.2 | "가를 → 구분할", "갈리는 지점 → 다른 항목"(en "the check mark differs between the two") | 비교 표 8행이 모두 한쪽에만 ✅이므로 의미 유지 |
| 3.5, 3.7, 3.8 | 어휘 교체 | 사실 동일. 3.8은 권고 A2 |
| 4.1, 4.3(en), 4.9, 4.10 | "갈래 → 가지", 표의 em dash → 콜론, "함정 → 주의할 점" | 링크 대상·숫자 동일 |
| 5.4, 5.5(en) | "세 축 → 세 가지", "부딪히는 → 만나는", em dash → 괄호 | 권고 A1 |
| 6장 도입, 6.1 | "핵심입니다 → 이 장은 … 토큰을 다룹니다", "나머지 절반을 가릅니다 → 나머지는 이 두 경로를 따라 이어집니다", "갈래 → 경로" | 새 사실 없음. 참고 N7 |
| 6.3 | 중요도 문장 삭제, "분명합니다 → 다음과 같습니다" | 사실 동일 |
| 6.7, 6.9 | 도입 문구 교체, en "In other words" 삭제 | 권고 A3, 참고 N2 |
| 7.5 | 본문 "네 갈래 → 네 가지"(헤딩 유지) | 앵커 영향 없음 |
| 8.3 | "가장 중요한 한 줄입니다 → IAM 인증은 메서드에서 켭니다" | 바로 뒤 문장(`authorizationType`을 `AWS_IAM`으로 설정)의 요약이며 범위가 같음 |
| 10장 | "마지막 조각을 끼우는 자리 → 마지막 부분" | 사실 동일 |
| 11장 | 도입·설명 칸 어휘, 11.4 "함정과 → 동작과", 11.5 도입, en 11.4 em dash → 콜론 | "교재 기재" 열과 표기 설명 블록은 바뀌지 않음 |

### 교재 대조 문구·시점어

- 11장 앞(1~1900행) ko 본문에 "교재는", "슬라이드", "강사 노트", "책에는" 없음. en의 "courseware"는 목차와 `Section 11.1` 앵커 링크 텍스트뿐임.
- 날짜 없는 "최근·최신·새로운": ko 795행 "최신 버전"(Lambda 함수 버전 호출 동작)만 있고 시점어가 아니라 사실 서술이므로 해당 없음. en 795행 "latest version"도 같음.

### 문체 점수 (참고)

- 한국어: `protect_markup.py mask` → `prepare_monolith_input.py --genre essay`. 윤문 후 **risk_band medium(score 5), route_hint heavy**(88,127자 초장문). 윤문 전(`b355be4`)도 medium(5). S1 트리거는 `ending_comma_rate` z=+2.46, `comma_segment_length` z=+2.51, `lexical_diversity` z=-6.60. builder 보고서의 "low(점수 2)"와 다름(참고 N1).
- 영어: no-ai-slop detect. 금지어 없음, 줄임말은 표 셀의 콘솔 옵션 이름 `Don't remember`뿐(UI 문자열 인용). 본문 em dash 잔존은 참고 N5.

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | STYLE(반복) | ko·en `M12-Access_Summary.md:976` | ko "**여기에 실습에서 바로 만나는 제약이 있습니다.** … API Gateway 권한 부여자에 범위를 걸 때 바로 만나는 제약입니다" / en "**You meet this constraint in the lab.** … You meet this constraint directly when adding scopes" | 윤문이 "부딪히는 → 만나는"을 한 문단 두 곳에 똑같이 넣어 같은 구가 반복됨. en "meet a constraint"는 관용 표현이 아님 | ko 끝 문장: "API Gateway 권한 부여자에 범위를 걸 때 이 제약이 그대로 드러납니다([8장](…))." en 도입: "**This constraint shows up in the lab.**", 끝 문장: "You run into it when adding scopes to an API Gateway authorizer ([Section 8](…))." |
| 권고 | STYLE(반복) | ko `M12-Access_Summary.md:389` | "제약이 셋 있습니다. 실습에서 바로 만나게 되는 제약입니다." | 짧은 두 문장에 "제약"이 되풀이됨(윤문으로 생김) | "제약이 셋 있고, 모두 실습에서 바로 만나게 됩니다." en 389 "Three constraints. You run into them in the lab."은 그대로 두어도 됨 |
| 권고 | STYLE(지시어 선행) | ko·en `M12-Access_Summary.md:1323` | ko "🆕 **이 동작은 API 권한 부여 설계에 직접 영향을 줍니다.**" / en "🆕 **This behavior affects API authorization design directly.**" | 앞 문장은 폐기 방법 표이고 "이 동작"이 가리키는 내용(폐기된 토큰이 JWT 라이브러리에서는 유효하게 보임)은 뒤 문장에서야 나옴. 지시 대상이 모호함 | ko "🆕 **폐기된 토큰의 동작은 API 권한 부여 설계에 직접 영향을 줍니다.**" / en "🆕 **How revoked tokens behave affects API authorization design directly.**" |
| 참고 | SCORE | ko 전체 | risk_band medium(5) | `_workspace/2026-12-22-001-m12v/00_metrics.json`(윤문 후), `…-m12vpre`(윤문 전) | builder 보고서의 "low(점수 2)"와 측정값이 다름. 윤문 전후 점수가 같아 지점 수정 방식으로는 지표가 움직이지 않았음. 판정에는 영향 없음 |
| 참고 | PARITY(문장) | ko `:1325` / en `:1325` | ko "즉 "로그아웃하면 …"" / en ""Signing out means …"" | en만 "In other words"를 지움 | 의미 차이 없음. 맞추려면 ko "즉"도 지움 |
| 참고 | STYLE(요약 도입) | ko·en `:105` | ko "정리하면 …" / en "In short, …" | 윤문하지 않은 문장. 앞 두 문장을 되풀이하는 요약 꼬리 | 다음 윤문 때 "정리하면/In short" 문장을 지우거나 앞 문장과 합침 |
| 참고 | STYLE(정형구) | en `:266, 551, 572, 599, 789, 815, 1470, 1874` | "N things/constraints are worth knowing." | ko "알아 둘 …이 N개"와 1:1이라 builder가 유지 | 고치지 않아도 됨 |
| 참고 | STYLE(em dash) | en `:49, 50, 1891` | "Building a modern application — microservices …", "Explaining the Cognito UI — showing user pools …" | 과정 모듈 이름·데모 항목 이름을 인용한 표 칸. ko도 같은 기호 | 인용 형식이라 유지 가능 |
| 참고 | STYLE(어색함) | ko `:210` | "체크되는 쪽이 다른 항목이 곧 설계 판단 지점입니다." | 뜻은 통하지만 "쪽이 다른 항목"이 한 번에 읽히지 않음 | "한쪽에만 체크된 항목이 곧 설계 판단 지점입니다." |
| 참고 | 판단 보류 | ko·en `:1051` | "이 모듈의 나머지는 이 두 경로를 따라 이어집니다." / "the rest of this module follows these two paths." | 두 경로는 7장·8장에 대응하고, 9장(모범 사례)·10장(애플리케이션)은 경로별 구성이 아님. 윤문 전 "나머지 절반을 가릅니다"도 비슷하게 넓었음 | 좁히려면 "7장과 8장이 이 두 경로를 하나씩 다룹니다." |

## 5. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: 6.1 도입 문장의 범위(위 표 마지막 행). AWS 사실이 아니라 문서 구성 서술이라 차단·권고로 올리지 않았습니다.

## 6. builder 확인 요청 항목에 대한 답

| 요청 | 결과 |
|---|---|
| 6장 도입 문장(ko·en) | 문제 없음. 새 사실 없음 |
| 6.1 "나머지는 이 두 경로를 따라 이어집니다" | 사실 문제 없음. 범위는 판단 보류(참고) |
| 8.3 "IAM 인증은 메서드에서 켭니다" | 뒤 문장의 `authorizationType`=`AWS_IAM` 서술과 범위가 같음. 문제 없음 |
| 2.2 "보안 책임이고 … 맡는 서비스입니다" | ko·en 같은 방향. 문제 없음 |
| 3.2 "체크되는 쪽이 다른 항목이" | 의미 유지. 표현만 참고 |
| 11.5 도입 문장 | 문제 없음 |
