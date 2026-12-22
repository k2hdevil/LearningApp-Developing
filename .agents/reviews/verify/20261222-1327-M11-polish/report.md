# M11 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M11-Microservices_Summary.md`(ko), `webapp/public/content/en/M11-Microservices_Summary.md`(en) |
| 작업 종류 | 바뀐 절만 (윤문 검증, `.agents/tasks/polish-verify-brief.md`) |
| 비교 범위 | `git diff b355be4 bc49980 -- <두 M11 파일>` (ko 윤문 `06e8a73`, en 윤문 `bc49980`). 이 구간에서 두 파일을 바꾼 커밋은 이 두 개뿐이고, `bc49980` 이후 HEAD까지 두 파일의 변경은 없습니다 |
| 기준 커밋(HEAD) | `97af2a8` |
| builder 보고서 | `.agents/tasks/builder/20261222-1325-M11-polish.md` (보고서는 기준을 `0213837`로 적었으나 `0213837..bc49980`과 `b355be4..bc49980`의 M11 커밋은 같습니다) |
| 다시 읽은 출처 수 | 0. 윤문 검증이라 사실 변경 여부를 diff로 대조했고, 바뀐 사실이 없어 출처를 다시 조회할 대상이 없었습니다 |

## 2. 판정

**PASS** (차단 0 · 권고 5 · 참고 3)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M11-Microservices_Summary` | ko 통과, en 통과 (2개 대상, 실패 0) |
| `python3 pipeline/check_parity.py M11-Microservices_Summary` | 일치 (불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사 불일치 0건 |

윤문 전후 대조(두 파일 각각, `b355be4` ↔ `bc49980`):

| 항목 | ko 전/후 | en 전/후 |
|---|---|---|
| 그림 줄(`![…]`) | 1 / 1, 링크·alt 동일(`m11-notes-publish-workflow.ko.png`) | 1 / 1, 링크·alt 동일(`.en.png`) |
| 헤딩 줄 | 77 / 77 | 77 / 77 |
| 출처 줄(`> — `) | 60 / 60 | 60 / 60 |
| 코드 펜스 | 12 / 12 | 12 / 12 |
| 🆕·🔄 줄 | 34 / 34 | 34 / 34 |
| 숫자 토큰 전체(정렬 비교) | 동일 | 동일 |

바뀐 줄을 하나씩 본 결과, 서비스·API 이름, 날짜, 부정·긍정, 한정어, 표 셀의 사실, 코드, URL은 바뀌지 않았습니다. 삭제된 문장은 도입·결론 꼬리와 메타 서술이고 사실을 담은 문장은 없습니다.

- 6.5에서 지운 `("State Function Workflow Studio"가 아닙니다)`의 대조는 10.1 첫 행(ko·en 1348줄)에 남아 있습니다.
- 7.2에서 지운 `"모든 작업을 Lambda 함수로 수행한다"가 아닙니다`의 긍정 사실("모든 작업은 태스크가 수행하며 … Lambda 함수를 호출할 수도 있고 다른 서비스를 호출할 수도 있습니다")은 762줄에 출처와 함께 남아 있습니다.
- 6.6 "권했으므로 → 쓸 수 있다고 했으므로"(672줄)는 6.2 본문(578줄) "Step Functions를 쓸 수 있습니다"와 맞습니다. 주장 범위가 좁아진 쪽이므로 과장이 아닙니다.
- en 본문 em dash 15곳을 괄호·콜론·쉼표로 바꾼 것 중 4.3 인용 보충(447줄)은 의미가 같습니다. 남은 em dash는 표의 빈 칸 `| — |`, 10장 "Courseware states" 열, 출처 줄뿐입니다.

교재 대조 문구: N장·표기 설명·목차 밖 본문에 "교재는/슬라이드 N/강사 노트/책에는" 없음. 날짜 없는 "최근·최신·새로운": 본문에 없음(1300줄 "가장 최근 개정(revision)", 1317줄 "최근 14일"은 문서 용어·기간). 헤딩과 앵커는 바뀌지 않았습니다.

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | 문체(ko·en 불일치) | ko `M11-Microservices_Summary.md`:303 | "마이크로서비스 사이에 큐를 둘 때는 두 유형 중 하나를 골라야 합니다. 이것이 실제 결정 지점입니다." | en 303줄은 같은 꼬리 문장("This is the real decision point.")을 지웠고 ko에는 남았습니다. 꼬리 강조 문장(결론 꼬리)은 builder가 다른 곳에서 지운 유형과 같습니다 | ko에서 "이것이 실제 결정 지점입니다."를 지워 en과 맞춥니다 |
| 권고 | 문체(ko·en 불일치) | ko `M11-Microservices_Summary.md`:258 | "고려 사항 네 가지는 그대로 옮길 가치가 있습니다." | en 258줄은 "There are four considerations."로 바뀌었고 ko는 윤문 전 문장이 그대로입니다. "옮길 가치가 있다"는 중요도 메타 서술입니다 | ko를 "고려 사항은 네 가지입니다."로 바꿔 en과 맞춥니다 |
| 권고 | 문체(모호) | ko `M11-Microservices_Summary.md`:199 | "이 표와 관련해 계층 구성에 대한 설명이 있습니다." | 윤문으로 "놓치기 쉬운 점"을 지우면서 누가 어디서 설명하는지 흐려졌습니다. en 199줄("The following passage explains how the layers are organized.")은 다음 인용을 가리킨다는 점이 분명합니다 | "다음 설명은 이 표의 계층 구성을 보충합니다." 또는 en과 같이 "계층 구성은 다음 설명에 나옵니다." |
| 권고 | 문체(주어 어긋남) | ko `M11-Microservices_Summary.md`:203 | "즉 계층은 사라지지 않고, 계층을 가로로 자르는 대신 **비즈니스 기능 단위로 세로로 자르며 각 조각이 자기 데이터 저장소를 갖습니다.**" | 대구 "~가 아니라"를 풀면서 한 문장의 주어가 "계층은"이 되어 "계층은 … 계층을 … 자르며"로 읽힙니다. 사실은 바뀌지 않았습니다 | "즉 계층은 그대로 남습니다. 다만 계층을 가로로 자르는 대신 **비즈니스 기능 단위로 세로로 자르고, 각 조각이 자기 데이터 저장소를 갖습니다.**" (en 203줄은 주어 "you"가 있어 그대로 둬도 됩니다) |
| 권고 | 문체(의미 이동) | ko:146, en `en/M11-Microservices_Summary.md`:146 | "이 단서가 붙는 이유는 두 가지입니다." / "The caveat applies for two reasons." | 윤문 전은 "이 단서가 중요한 이유"(이 자료의 설명)였습니다. "붙는 이유"는 백서가 단서를 붙인 동기를 말하는 것처럼 읽히고, en "applies for two reasons"는 단서가 '적용되는' 이유라는 뜻이 되어 어색합니다. 사실은 바뀌지 않았습니다 | ko "이 단서를 함께 봐야 하는 이유는 두 가지입니다." / en "There are two reasons to keep this caveat in mind." |
| 참고 | 문체(균일한 리듬) | ko 전체, en 전체 | ko "다음과 같습니다" 19회, en "as follows" 14회 | "~하면 이렇습니다"를 바꾼 7곳(101·380·445·543·758·1016·1127줄)이 대부분 "다음과 같습니다"/"as follows"로 수렴했습니다 | 고치지 않아도 됩니다. 다음 윤문 때 일부를 "아래 표는 …", 문장 없이 바로 표로 잇기 등으로 나눌 수 있습니다 |
| 참고 | 문체 점수 | ko 전체 | `risk_band=medium risk_score=4 route_hint=heavy` | `protect_markup.py mask` → `prepare_monolith_input.py`(기본 장르)로 재측정. 윤문 전(`b355be4`)도 medium 4로 같습니다. 트리거는 `ending_comma_rate`, `comma_segment_length`, `lexical_diversity`(표·기술 용어 비중 영향). builder 보고서는 "low(점수 1)"로 적어 측정값이 다릅니다 | 고치지 않아도 됩니다. builder 보고서의 측정 방식(입력 범위·장르)을 다음 보고서에 적으면 대조가 쉬워집니다 |
| 참고 | 문체(ko·en 구문 차이) | en:1177 | "An EC2 instance, Amazon ECS, a mobile device, or **any application that can make an HTTP connection**" | ko 1177줄은 "… 모바일 디바이스 등 **HTTP 연결을 만들 수 있는 어떤 애플리케이션**이든"(예시 → 일반화)이고 en은 em dash를 "or"로 바꿔 나열이 되었습니다. 범위는 같습니다 | 고치지 않아도 됩니다. 맞추려면 "… a mobile device: **any application that can make an HTTP connection**" |

## 5. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: 없음.

## 6. 기타

- 문체 점수 재측정 중 `.kiro/skills/humanize-korean/scripts/_workspace/` 아래에 `2026-12-22-001-vM11`, `-vM11m`, `-vM11o` 세 실행 디렉터리가 생겼습니다. `.gitignore`(68줄 `_workspace/`) 대상이라 커밋에는 섞이지 않습니다. 이 에이전트는 삭제 권한이 없어 그대로 두었습니다.
- cross-module-notes 14의 M11 상태 칸 갱신은 builder가 메인 에이전트에 넘겼습니다(builder 보고서 7장). 이 검증에서 확인한 바로는 M11 본문의 교재 문장 인용 부정 구조 두 곳은 지워졌고 대조는 10.1에 있습니다.
