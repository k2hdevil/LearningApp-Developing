# M08 윤문 검증 보고 (바뀐 절만)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M08-Database2_Summary.md`(ko), `webapp/public/content/en/M08-Database2_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증). `git diff b355be4 7a461d5 -- <두 M08 파일>`의 변경 줄 전부와 그 주변 문맥 |
| 윤문 커밋 | ko `a7ec322`·`53c5c36`·`b5fa0c0`, en `7a461d5` |
| 기준 커밋 | 윤문 직전 `b355be4`. builder 보고서의 `bbf3f7f`와 `b355be4` 사이에 M08 파일 변경은 없습니다(`git log bbf3f7f..b355be4 -- <두 파일>` 결과 0건) |
| 검증 시점 HEAD | `0213837`. `7a461d5`와 HEAD 사이에 M08 파일 변경은 없습니다 |
| 다시 읽은 출처 | 0건. 윤문 검증 범위이고, 변경 전후 출처 URL 집합이 같으며 사실 문장 변경이 없어서 출처를 다시 조회할 대상이 없습니다 |
| 참고한 자료 | `.agents/tasks/polish-verify-brief.md`, `.agents/tasks/builder/20261222-1315-M08-polish.md`, `.agents/reviews/humanize/M08/` |

## 2. 판정

**PASS** (차단 0 · 권고 3 · 참고 4)

권고 3건은 지적 2개입니다. 726줄 반복 지적이 ko·en에 각각 1건씩 있고(`findings.json`에서 파일별로 나눔), en 1503줄이 1건입니다. 아래 표에서는 726줄 지적을 한 행으로 묶었습니다.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M08-Database2_Summary` | 통과 2 · 실패 0. 경고는 `AWS SDK for Java 1.x`(ko·en 각 5회), `AWS SDK for Java 1.x Document API`(ko·en 각 1회) 지원 종료 항목 등장 알림이며 윤문 전과 같습니다 |
| `python3 pipeline/check_parity.py M08-Database2_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사: 불일치 0건 |

## 4. 사실 보존 점검

`b355be4` → `7a461d5` 비교 결과입니다.

| 항목 | ko | en |
|---|---|---|
| 출처 URL 집합 | 같음 | 같음 |
| 헤딩 줄 | 같음(앵커 변화 없음) | 같음 |
| 🆕 / 🔄 개수 | 같음 | 같음 |
| 그림 링크·alt | 해당 없음(변화 없음) | 해당 없음 |
| 굵은 글씨 표시(`**`) 수 | 같음 | 같음 |
| 숫자 | `1`·`4`·`24` 각 1회 감소 | `1`·`24` 각 1회 감소 |
| 코드 블록, 인라인 코드 | 변경 없음 | 변경 없음 |

줄어든 숫자는 모두 교재 주장을 옮겨 적던 구절을 지운 데서 나왔습니다. ko 163(“1 RCU가 부과된다고 말할 때는”), ko 208(“24시간마다 한 번씩만”), ko 508(“언제든 하루 최대 4번이 아니라”)이고 en도 같은 자리입니다. 같은 수치(1 RCU, 24시간 롤링 윈도 최대 4번, 감소 4회)는 바로 아래 표와 N장(ko·en 1499~1500)에 그대로 남아 있습니다. 사실이 빠지거나 바뀐 곳은 없습니다.

변경 줄을 하나씩 대조한 결과입니다.

| 줄(ko·en 동일) | 변경 | 판정 |
|---|---|---|
| 42~43, 66~67, 409~410, 1387~1388, 1526 | 표 셀·링크 글자의 대시를 콜론·괄호·쉼표로 바꿈 | 의미 같음 |
| 163 | “1 RCU가 부과된다고 말할 때는 읽기 일관성 모델이 빠져 있습니다” → “읽을 때 부과되는 RCU는 읽기 일관성 모델에 따라 달라집니다” | 아래 표(1 / 0.5 / 2 RCU)와 맞음 |
| 178, 736, 857, 1421 | “따라서”·“정리하면”·“So”·“In short” 삭제 또는 “이 때문에”·“그래서”로 교체 | 인과 관계 유지 |
| 205~208 | 머리글 “흔한 오해” → “항목”, 첫 열을 의문형 항목명으로 바꿈 | “실제 동작” 열 그대로 |
| 254 | 3.1 머리글 “흔한 오해” → “잘못 쓰기 쉬운 형태”(en “Easy to get wrong”) | 3.5 표와 같은 형식 |
| 397 | “참고로 설계에 따라” → “설계상” | 의미 같음 |
| 508 | 교재 문구 대조 구절 삭제 | 아래 규칙 표 그대로 |
| 726 | “오해하기 쉽지만” 구조를 직접 서술로 바꿈 | 사실 같음. 권고 1 참조 |
| 778, 836, 859 | 연출 도입(“중요한 단서가 하나”, “이것입니다”, “주의 사항이 하나”) 정리 | 의미 같음 |
| 978 | “서술이 갈립니다” → “서술이 다릅니다” | 의미 같음 |
| 1091 | “필요한 이유가 있습니다. …하므로” → “필요한 이유는 …하기 때문입니다” | 인과 관계 유지 |
| 1503(en) | “Redis OSS** —” → “Redis OSS**:” | 사실 같음. 권고 2 참조 |
| 1518 | “함정을 짚어야 함” → “알려야 함”(N.4 “왜 더했는가” 열) | 의미 같음 |
| 1551 | N.5 도입 문장 교체 | 범위 표현 같음 |

## 5. 교재 대조 문구와 시점어

- 본문(N장·표기 설명·목차 밖)에 “교재는”, “슬라이드 N”, “강사 노트”, “책에는”이 없습니다. 2.5·3.1·5.2의 “흔한 오해” 구조는 이번 윤문으로 없어졌습니다(cross-module-notes 14의 M08 몫).
- N장에 남은 “교재는 클래식 API만 다뤄…”(ko 1515), “…오해하기 쉬움”(ko 1539)은 N.4 “왜 더했는가” 열이라 허용 범위입니다.
- 날짜 없는 “최근/최신/새로운”: ko 1171·1530 “최신 사본”은 낙관적 잠금 기능 설명이고, ko 1280 “더 새로운 서비스 기능”은 문서의 비교 표현을 옮긴 것입니다. 이번 윤문과 무관하며 시점어 위반으로 보지 않습니다.

## 6. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | R3 | ko `M08-Database2_Summary.md:726`, en `en/M08-Database2_Summary.md:726` | “필터 표현식은 읽는 양을 줄여 주지 않습니다. 확인된 내용은 다음과 같습니다.” / “A filter expression does not reduce how much you read. The verified details are as follows.” | 바로 위 H4 헤딩이 “필터 표현식은 읽는 양을 줄이지 않는다”(en “A Filter Expression Does Not Reduce What Is Read”)여서 첫 문장이 헤딩을 거의 그대로 되풀이합니다. 윤문 전에는 오해를 바로잡는 문장이라 헤딩과 역할이 달랐습니다 | 첫 문장을 빼고 “소비 용량을 정하는 규칙은 다음과 같습니다.” / “The rules that determine consumed capacity are as follows.”처럼 표를 소개하는 문장 하나만 둡니다. 또는 그대로 두되 이유를 보고서에 적습니다 |
| 권고 | STY | en `en/M08-Database2_Summary.md:1503` | “**Valkey, Memcached, and Redis OSS**: three engines.” | 대시를 콜론으로 바꾸면서 이름 목록 뒤에 “three engines”가 붙는 뒤집힌 꼴이 됐습니다. ko는 “**Valkey, Memcached, Redis OSS** 세 엔진.”입니다(no-ai-slop “Colon reveals”와 같은 모양) | “Three engines: **Valkey, Memcached, and Redis OSS**.” 또는 “The **Valkey, Memcached, and Redis OSS** engines.” 굵은 글씨 수는 그대로라 구조 대응에 영향이 없습니다 |
| 참고 | STY-ko | ko 전체 | `risk_band=medium risk_score=4`, `route_hint=heavy` | `protect_markup.py mask` → `prepare_monolith_input.py --genre essay`. 윤문 전(`b355be4`) 같은 방법으로 5였습니다. S1 트리거는 `ending_comma_rate` z=+1.98, `comma_segment_length` z=+1.59, `lexical_diversity` z=-5.10(기술 용어 반복 탓)입니다. builder 보고서는 2(low)라고 적었는데 같은 조건에서 재현되지 않았습니다 | 고치지 않아도 됩니다. builder가 점수를 낸 명령(장르, 입력 범위)을 보고서에 적어 두면 다음 비교가 쉬워집니다 |
| 참고 | STY-en | en `en/M08-Database2_Summary.md:522` | “It is easy to assume it iterates every table in one pass, but the output is actually paginated.” | no-ai-slop의 이항 대조와 “actually”. ko 522 “다만 … 여기기 쉬운데, 실제로는 출력이 페이지 매김됩니다”를 builder가 일반 서술로 판단해 유지했고 en도 같이 둔 것입니다 | 윤문 단계 전 모듈 기준(cross-module-notes 14)을 따를 때 “The output of `ListTables` is paginated.”처럼 직접 서술로 바꿀 수 있습니다 |
| 참고 | STY | ko·en `:836` | “핵심 지침은 다음과 같습니다.” / “The key guidance is as follows:” | 해석 메타 담화(“The key point is”)가 남아 있습니다. 바로 뒤가 문서 원문의 지침이라 의미 손실은 없습니다 | “지침:” 없이 굵은 문장으로 바로 시작하거나 그대로 둡니다 |
| 참고 | 기타 | `_workspace/2026-12-22-001-m08v`, `-m08b`, `-m08b2` | — | 점수 계산 도구가 저장소 루트 `_workspace/`에 실행 디렉터리를 만들었습니다. `.gitignore`(68행) 대상이라 커밋에는 섞이지 않습니다. 이 verifier는 `rm` 권한이 없어 지우지 못했습니다 | 메인 에이전트가 필요하면 지웁니다 |

## 7. 검증 불가, 판단 보류

- 검증 불가: 없음
- 판단 보류: 없음
