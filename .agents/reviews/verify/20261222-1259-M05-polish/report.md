# M05 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M05-Storage1_Summary.md`, `webapp/public/content/en/M05-Storage1_Summary.md` |
| 범위 | 바뀐 절만(윤문 검증). `git diff ad6499d fd2f481 -- <두 파일>` |
| 기준 커밋 | 윤문 직전 `ad6499d`, 한국어 윤문 `5a3ce04`, 영어 윤문 `fd2f481`. 검증 시점 HEAD `b355be4`(`fd2f481..HEAD` 사이에 두 파일 변경 없음) |
| builder 보고서 | `.agents/tasks/builder/20261222-1300-M05-polish.md` |
| 바뀐 절 | 4.4(en 표 셀 1곳), 5.3, 6, 7.3, 7.4, 8.4, 8.5 |
| 다시 읽은 출처 | 2건. 서법이 바뀐 문장의 근거인 [Boto3 – Resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html)(MCP), [Using Amazon S3 in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3.html)(MCP). 나머지 출처는 윤문 diff가 사실 문구를 건드리지 않아 다시 읽지 않았습니다(같은 날 재검증 단계에서 전체 재조회) |

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 5). 권고 1건은 ko·en 같은 문장이라 `findings.json`에는 파일별로 2개 항목으로 적었습니다.

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M05-Storage1_Summary` | ko 통과, en 통과. 경고는 로케일마다 `AWS SDK for Java 1.x` 지원 종료 항목 등장 5건으로 윤문 전과 같음 |
| `python3 pipeline/check_parity.py M05-Storage1_Summary` | 일치(1개 모듈, 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사 불일치 0건 |

## 4. 사실 보존 대조

diff의 바뀐 줄 44개(ko 21, en 23)를 하나씩 봤습니다.

| 확인 항목 | 결과 |
|---|---|
| 숫자·날짜(99.5%~99.99%, 99.999999999%, 2023년 1월 5일, `us-east-2`·`us-west-1` 등) | 변경 없음 |
| 서비스·API·명령 이름, 인라인 코드 | 변경 없음 |
| 부정·긍정, 한정어 | 변경 없음("HTTPS·액세스 포인트를 지원하지 않습니다", "Reduced Redundancy Storage(99.99%)를 뺀" 등 그대로) |
| 표 행·열, 표 셀의 사실 | 변경 없음. en 4.4 `— default` → `(default)`는 표기만 바뀜 |
| 코드 블록, URL, 출처 줄, 🆕🔄, 그림 | 변경 없음 |
| 헤딩·앵커 | 변경 없음 |
| 7.3에서 지운 인과절("새로 나오는 서비스 기능은 클라이언트 인터페이스로 제공되므로") | 바로 위 인용 블록(출처 포함)에 같은 내용이 있음. Boto3 문서 Note "Customers can find access to newer service features through the client interface"로 확인. 손실 없음 |
| 8.4 "왜 더했는가" 열에서 지운 "더했습니다 / so we added it" | 열 제목과 8.4 도입 문장("각 항목은 … 필요해서 더했습니다")이 같은 내용을 말함. 각 행의 이유 서술은 그대로 |
| 본문(8장·표기 설명·목차 밖)의 교재 대조 문구 | 없음. ko "새로 나오는"(690행)은 Boto3 문서 인용 블록 안이라 허용 |
| 날짜 없는 "최근·최신·새로운" | 새로 생긴 것 없음 |
| 영어 본문 em dash | 출처 줄과 표의 빈 칸 `—` 말고는 없음 |

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | 문체(군더더기 도입) | `M05-Storage1_Summary.md:897`, `en/M05-Storage1_Summary.md:900` | "확인하지 못한 항목입니다. 강의에서 단정하기 전에 확인하세요." / "These items could not be confirmed. Check them before you state them definitively in class." | 바로 위 헤딩 "8.5 검증하지 못한 항목" / "Items That Could Not Be Verified"를 첫 문장이 되풀이함. ko는 "확인하지 못한 … 확인하세요"로 같은 동사가 이어져 어색함 | 첫 문장을 지우고 "강의에서 단정하기 전에 아래 항목을 확인하세요." / "Check these items before you state them definitively in class."로 한 문장만 둠 |
| 참고 | 서법 변화 | `M05-Storage1_Summary.md:542`, `en/…:544` | "`aws s3 sync`가 알맞습니다" / "is a good fit" (윤문 전 "사용하는 편이 좋습니다" / "prefer") | 권고에서 적합성으로 약간 약해졌지만 두 로케일이 같은 방향이고 AWS 권장 주장은 아님. 이 문장에 대응하는 citations 항목은 없음 | 그대로 두어도 됨 |
| 참고 | ko·en 서법 강도 | `M05-Storage1_Summary.md:694`, `en/…:696` | "쓰는 것이 좋습니다" / "New code should use the client interface." | citations `boto3-resource-interface`의 `corrects_courseware`는 이 문장을 "이 자료의 안내"로 둠. en "should"가 ko보다 조금 강하지만 AWS 권장으로 쓰지는 않음 | 맞추려면 en을 "New code is better off using the client interface."로 |
| 참고 | 표기 차이 | `M05-Storage1_Summary.md:368`, `en/…:370` | ko "— 기본값", en "(default)" | en만 본문 em dash 규칙으로 바꿈. 사실·구조는 같고 `check_parity.py` 일치 | 없음 |
| 참고 | 한국어 점수 | `M05-Storage1_Summary.md` 전체 | `risk_band=medium risk_score=4 route_hint=heavy` | `protect_markup.py mask` → `prepare_monolith_input.py`(기본 장르). 윤문 전(`ad6499d`)도 같은 값. 주된 원인은 `ending_comma_rate`, `da_streak_rate`, `relative_clause_nesting`의 z값과 낮은 어휘 다양성으로, 표·목록이 많은 기술 문서 특성. builder 보고서의 "위험도 low"는 이 방법으로는 재현되지 않음 | 윤문 추가는 필요 없음. builder 보고서의 위험도 표기 근거(절 단위인지 전문인지)를 적어 두면 됨 |
| 참고 | 작업 부산물 | `_workspace/2026-12-22-001-v*M05/` | 점수 계산이 만든 실행 디렉터리 3개 | `.gitignore` 68행 `_workspace/`로 무시됨. 이 에이전트의 권한 규칙상 `rm`을 쓸 수 없어 지우지 못함 | 필요하면 메인 에이전트가 정리 |

영어 no-ai-slop detect: 금지어, 이항 대조, 군더더기 도입("it is important", "note that", "in summary" 등), 줄임말, 본문 em dash를 검색했고 8.5 첫 문장 말고는 새 발견이 없습니다. 3.8 표의 "Ensure no existing object…"는 AWS API 설명 표현이라 builder 판단대로 둡니다.

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음
- 판단 보류: 없음
