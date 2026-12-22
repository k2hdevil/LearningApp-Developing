# M02 다이어그램 재작업 검증 보고

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M02-WebApp_Summary (ko `webapp/public/content/M02-WebApp_Summary.md`, en `webapp/public/content/en/M02-WebApp_Summary.md`) |
| 그림 | `webapp/public/diagrams/m02-pollynotes-architecture.ko.png`(1720x1930), `.en.png`(1769x1930), 소스 `pipeline/diagrams/src/m02-pollynotes-architecture.py` |
| 범위 | `바뀐 절만`: 재작업 커밋 `c7c41dc`가 바꾼 그림 소스·PNG와, 그림이 놓인 2장(그림 앞 문장, alt, 번호 목록 1~7, 뒤 문장) |
| 변경 커밋 | `c7c41dc` (`git diff c7c41dc^ c7c41dc`: 소스 14줄, PNG 2개, builder 보고서. 마크다운 변경 없음) |
| 직전 그림 | `b7f27f9`(ASCII → 그림 변환, 이전 검증 `.agents/reviews/verify/20261222-1039-M02-diagrams/` PASS) |
| 기준 커밋 | `c7c41dc` (`git log -1 --format=%h`) |
| 다시 읽은 출처 수 | 0. 2장에는 출처 줄이 없고 이번 변경은 출처·본문을 건드리지 않았습니다. 그림은 ASCII 원본(`git show b7f27f9^:…` 2장), 재작업 전 PNG(`c7c41dc^`), 본문 2장과 대조했습니다 |
| builder 보고서 | `.agents/tasks/builder/20261222-1527-M02-diagram-redo.md` |

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 4)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M02-WebApp_Summary` | ko 통과, en 통과 (2개 대상, 실패 0) |
| `python3 pipeline/check_parity.py M02-WebApp_Summary` | 일치 (1개 모듈, 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사: 불일치 0건 |
| `sips -g pixelWidth` | ko 1,720px, en 1,769px. 둘 다 2,200px 이하 (이전 3,055px, 3,104px) |
| 게시본 ↔ 키트 출력 SHA-1 | ko·en 모두 `pipeline/diagrams/out/`과 같음 |

앱 빌드·렌더 검사는 지시대로 돌리지 않았습니다(메인 에이전트 몫).

## 4. L8 대조 (그림 ↔ 재작업 전 그림 ↔ ASCII 원본 ↔ 본문)

소스 diff는 `s.diagram`의 `ranksep`·`nodesep`과 보이지 않는 간선 4개(연결 대상과 `minlen="0"`)만 바꿨습니다. `s.node`·`s.layer_box`·`s.request`의 라벨과 방향은 한 글자도 바뀌지 않았습니다. 두 PNG를 열어 확인한 결과도 같습니다.

| 간선 | 재작업 전 | 재작업 후 | 본문 번호 목록 | 판정 |
|---|---|---|---|---|
| 최종 사용자 → Cognito "① 인증" | 있음 | 있음, 같은 방향 | 1 | 일치 |
| 최종 사용자 → S3 "② 웹 UI" | 있음 | 있음 | 2 | 일치 |
| 최종 사용자 → API Gateway "③ API 호출" | 있음 | 있음 | 3 | 일치 |
| API Gateway → Lambda "④" | 있음 | 있음 | 4 | 일치 |
| Lambda → DynamoDB "⑤ 노트 CRUD" | 있음 | 있음 | 5 | 일치 |
| Lambda → Polly "⑥ 텍스트→음성" | 있음 | 있음 | 6 | 일치 |
| Lambda → S3 "⑦ MP3 저장" | 직선 대각선 | 곡선(화살촉은 S3 쪽) | 7 | 일치. 선 모양은 권고 A1 |

노드 11개(최종 사용자, Cognito, S3, API Gateway, Lambda, DynamoDB, Polly, CloudWatch, X-Ray, IAM·STS, AWS SAM 상자)가 그대로이고, 관측·접근 제어·배포 노드 4개는 여전히 보이는 간선이 없습니다. 이 4개는 본문 그림 뒤 문장("그림 안의 Amazon CloudWatch · AWS X-Ray는 모니터링·추적을, IAM · AWS STS는 모든 접근 제어를, AWS SAM은 배포를 맡습니다")과 ASCII 원본 하단 문구로 뒷받침됩니다. 본문에 없는 관계는 생기지 않았습니다.

ko·en 라벨 대응: ①~⑦, 노드 부제(사용자 풀 + 자격 증명 풀 / User pool + identity pool, 정적 웹 사이트 + MP3 / Static website + MP3, 모니터링 / Monitoring, 추적 / Tracing, 모든 접근 제어 / Controls all access, 배포 / Deployment)가 1:1로 대응합니다. 노드 배치도 두 언어가 같습니다.

본문: ko·en 56행의 그림 참조, alt, 앞 문장, 번호 목록 1~7, 뒤 문장이 `c7c41dc^`와 같습니다(마크다운 diff 없음).

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L9 | `webapp/public/diagrams/m02-pollynotes-architecture.ko.png`·`.en.png` (소스 49행 `fn >> … ⑦ … constraint="false" >> bucket`) | ⑦ "MP3 저장" / "Store MP3" 곡선 | ⑦ 곡선이 Lambda 왼쪽 아래에서 나와 API Gateway 오른쪽 가장자리(x≈690~700)를 따라 올라가며 ④ 간선의 시작점을 지납니다. 두 선이 API Gateway 바로 옆에서 만나서, ⑦을 "API Gateway ↔ S3" 간선으로 읽을 여지가 생깁니다. "⑦ MP3 저장" 라벨도 ④ 선 바로 아래, ⑦ 곡선 안쪽에 있어 어느 선의 라벨인지 덜 분명합니다. 재작업 전 그림은 Lambda에서 S3로 가는 직선 대각선이라 이 문제가 없었습니다(회귀) | 키트 코드를 고치지 않는 범위에서 소스만 바꿉니다. 예: ⑦ 간선에 포트 지정(`tailport="nw"`, `headport="se"` 등)을 넘겨 Lambda 위쪽에서 S3 오른쪽 아래로 곧게 가게 하거나, 보이지 않는 간선 순서를 바꿔 4개 노드를 Lambda 아래에 쌓아 Lambda가 S3와 가까운 높이에 오게 합니다. 바꾼 뒤 폭 2,200px 이하와 ①~⑦ 방향을 다시 확인합니다 |
| 참고 | L9 | 두 PNG, ③ 간선 | "③ API 호출" / "③ API call" | ③ 대각선이 라벨 앞의 "③" 기호를 지납니다. 읽기는 됩니다. 재작업 전 그림도 선이 "③"에 닿았습니다(builder 보고서 참고 항목과 같음) | 고치지 않아도 됩니다. A1을 고치면서 배치가 바뀌면 함께 봅니다 |
| 참고 | L9 | `…en.png`, ⑥ 간선 | "⑥ Text to speech" | 라벨 끝 "h"와 ⑥ 선 사이 간격이 좁습니다. 겹치지는 않습니다 | 고치지 않아도 됩니다 |
| 참고 | L9 | 두 PNG, ⑦ 화살촉 | "정적 웹 사이트 + MP3" / "Static website + MP3" | ⑦ 화살촉이 S3 아이콘이 아니라 S3 라벨 둘째 줄 "MP3" 바로 아래에서 끝납니다. 대상이 S3라는 것은 읽힙니다 | A1을 고치면 함께 해결될 가능성이 큽니다 |
| 참고 | L9 | 두 PNG 전체 | 1720x1930, 1769x1930 | 폭을 줄인 대신 세로가 1,400 → 1,930px로 늘었습니다. 본문 컬럼 약 1,000px이면 표시 높이가 약 1,100px로 한 화면을 넘습니다. CloudWatch 위와 좌우에 빈 공간이 큽니다. 관측·접근 제어·배포 4개 노드가 Lambda 열 바로 위에 쌓여 Lambda에만 해당하는 요소처럼 보일 수 있으나, 간선이 없고 본문 뒤 문장이 역할을 밝히므로 사실 왜곡은 아닙니다 | 고치지 않아도 됩니다. 실제 축소율은 메인 에이전트의 `check:render` 값으로 확인합니다 |

## 6. 검증 불가

없음.

## 7. 판단 보류

없음.

## 8. 기타

- 아이콘 이용 조건(`pipeline/diagrams/LICENSE-NOTES.md`)은 이번 범위가 아니어서 보지 않았습니다. builder 보고서에 "미확인"으로 남아 있습니다.
