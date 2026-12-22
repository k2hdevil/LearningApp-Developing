# M06 윤문 검증 보고서

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M06-Storage2_Summary.md`, `webapp/public/content/en/M06-Storage2_Summary.md` |
| 범위 | 바뀐 절만 (윤문 검증, `.agents/tasks/polish-verify-brief.md`) |
| 비교 | `git diff ad6499d 3542c2a -- <두 M06 파일>` (ko 윤문 `a1106b0`, en 윤문 `3542c2a`) |
| 검증 시점 HEAD | `b355be4` (`git log -1 --format=%h`) |
| builder 보고서 | `.agents/tasks/builder/20261222-1255-M06-polish.md` |
| 다시 읽은 출처 수 | 0. 윤문 diff에서 URL·출처 줄·수치·API 이름·날짜 변경이 0건이라 외부 문서를 다시 조회할 대상이 없었습니다 |

## 2. 판정

**PASS** (차단 0 · 권고 3 · 참고 2, 그중 판단 보류 1)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M06-Storage2_Summary` | 통과 2 · 실패 0. 경고는 지원 종료 항목 'AWS SDK for Java 1.x' 등장(로케일당 5회)으로 윤문 전과 같음 |
| `python3 pipeline/check_parity.py M06-Storage2_Summary` | 일치 1 · 불일치 0 |

## 4. 사실 보존 확인 (diff 전수 대조)

| 확인 항목 | 결과 |
|---|---|
| 숫자·날짜·한도 | 변경 없음. ko 2.3의 "400은 400·403·404 세 코드와 함께"가 "400도 403·404와 마찬가지로"로 바뀌어 "400" 표기가 한 번 줄었지만 같은 사실입니다(en 131행 "400 is one of the general codes (400 / 403 / 404)"와 대응) |
| 서비스·API 이름, 인라인 코드, 코드 블록 | 변경 없음 |
| 부정·긍정, 서법 | 변경 없음. 4.3 "`aws s3 presign`은 GET용 URL만 생성합니다"의 "만"·"only" 유지 |
| URL, 출처 줄, 🆕/🔄 | 변경 없음 |
| 그림 | `m06-presigned-url-flow.ko.png`/`.en.png` 링크와 alt(ko·en 689행) 변경 없음. 게이트 12번 통과 |
| 삭제 문장 | 5.1 RRS "현재 AWS는 RRS 사용을 권장하지 않습니다"는 바로 아래 표 "AWS 입장: 사용하지 않도록 권장" 행에 같은 사실이 있어 정보 손실 없음. 4.1·4.3·2.4·3.2의 삭제 문구는 도입 군더더기뿐이었음 |
| 7.5 도입 문장 | "AWS 문서로 확정하지 못했거나 문서로 확인할 대상이 아닙니다"가 표 4행(문서 간 값 불일치 1행, Java·Python 언어/교재 코드 문제 3행)과 맞음. en도 같음 |
| 2.9 표 머리글 | "흔한 오해" → "출력 항목"(en "Common misconception" → "Output item"). 셀 내용 변경 없음. 아래 판단 보류 참고 |
| 헤딩·앵커 | 변경 없음 |
| 교재 대조 문구(R6) | 7장·표기 설명·목차 밖 본문에 "교재는/슬라이드 N/강사 노트/책에는/흔한 오해" 없음(ko), en도 Courseware 언급은 목차·Notation뿐 |
| 날짜 없는 "최근/최신/새로운" | 559행 "더 새로운 서비스 기능"(Boto3 문서 문구 "newer service features" 대응), 850행 "최신이거나"(비교 조건)만 남음. 둘 다 시점어가 아님 |
| 영어 본문 em dash | 없음. 남은 "—"는 출처 줄과 7.1 표 출처 칸의 "—"(출처 없음 표시, ko와 같음)뿐 |

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 (윤문으로 생긴 범위 변화) | ko `M06-Storage2_Summary.md:1032`, en `en/M06-Storage2_Summary.md:1032` | "대량 정리 작업을 배치 작업까지 쓰지 않고 처리할 때는 다중 객체 삭제 API를 씁니다." / "To handle bulk cleanup without going as far as Batch Operations, use the multi-object deletion API." | 윤문 전 문장은 "API와 그 한도를 알아 두면 유용합니다"(선택지 안내)였는데, 윤문 뒤 지시형이 되어 다른 방법(개별 `DeleteObject`, 수명 주기 만료)을 배제하는 것처럼 읽힙니다. 출처 [DeleteObjects API](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjects.html)는 권장을 말하지 않습니다 | ko "…처리할 때는 다중 객체 삭제 API를 쓸 수 있습니다. 한도는 다음과 같습니다." / en "To handle bulk cleanup without going as far as Batch Operations, you can use the multi-object deletion API. Its limits are as follows." |
| 권고 | 문체 잔존(균일한 리듬) | ko `M06-Storage2_Summary.md:1327-1344`, en `en/M06-Storage2_Summary.md:1313-1344` | 7.4 "왜 더했는가" 열: "…알면 운영이 쉬워짐"(1327), "…모르면 오해하기 쉬움"(1332), "…API를 알아야 함"(1333), "…알면 수동 루프를 피할 수 있음"(1334), "…파라미터를 알아야 함"(1339), "…선택지를 알아야 함"(1341), "…모르면 … 오해하기 쉬움"(1343), "…알아야 파트 요금을 피함"(1344) | 4행을 고쳤지만 같은 열에 "알아야/알면/모르면" 10회가 남았고, 고친 행 일부(1329, 1343)가 "모르면 … 어려움/쉬움" 틀로 바뀌어 반복이 옮겨 갔습니다. en도 "need to know"·"knowing"·"Without knowing"·"easy to" 13회 | 행마다 이유의 실체(무엇이 깨지는지)를 앞세웁니다. 예: 1339 "버킷 한도가 10,000을 넘는 계정에서는 페이지 매김 없는 요청이 거부됨", 1341 "전역 네임스페이스라 다른 계정이 이름을 먼저 쓸 수 있음". 사실 칸은 그대로 둡니다 |
| 권고 | 문체 잔존(번역투) | ko `M06-Storage2_Summary.md:189` | "`HeadBucketRequest`를 버킷 이름으로 구축하고 결과를 캡처한 뒤 예외를 검토합니다." | 윤문 지점 바로 그 문장입니다. "구축"은 build의 직역이고 요청 객체에는 "만들고"가 자연스럽습니다. en은 "Build a `HeadBucketRequest`…"로 문제없음 | "`HeadBucketRequest`를 버킷 이름으로 만들고 결과를 받은 뒤 예외를 확인합니다." |
| 참고 | 문체 잔존(요약 되풀이) | ko `M06-Storage2_Summary.md:705`, en `en/M06-Storage2_Summary.md:705` | "즉 미리 서명된 URL의 기능은 **그것을 만든 사용자의 권한으로 제한됩니다.**" / "In other words, …" | 첫 문장(굵게)과 같은 내용을 같은 단락에서 다시 말합니다. 강의 강조용으로 둘 수 있어 참고로만 둡니다 | 그대로 두거나 "즉"/"In other words"만 지웁니다 |
| 참고 | 판단 보류 | ko `M06-Storage2_Summary.md:351-357`, en 같은 줄 | "버전 관리 스켈레톤 출력에서 확인할 점은 다음 세 가지입니다." / 머리글 "출력 항목 \| 실제 동작" | 머리글이 "흔한 오해"에서 "출력 항목"으로 바뀌어, `"Status": "Disabled"`·`"MFADelete": "Disabled"`가 위 코드 블록이나 실제 CLI 스켈레톤 출력에 나오는 값처럼 읽힐 수 있습니다. 위 코드 블록에는 스켈레톤 출력이 없고, 이 두 값은 `pipeline/facts/deprecations/M06.yaml`의 교재 슬라이드 13 출력에서 온 것입니다. 실제 `--generate-cli-skeleton output`이 어떤 값을 내는지는 이번에 확인하지 않았습니다. 교재 언급을 본문에 넣으면 R6이 되므로 단순 제안이 어렵습니다 | 고치려면 도입 문장을 "스켈레톤 출력 예시에 자주 보이는 다음 값은 실제 동작과 다릅니다"처럼 값이 '예시'임을 밝히는 쪽을 검토합니다. 윤문 단계 전체 기준(cross-module-notes 14)과 함께 판단합니다 |

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: 2.9 스켈레톤 표 머리글(위 표 마지막 행).
