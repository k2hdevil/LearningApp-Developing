# M02 다이어그램 변환(D1) 검증 보고

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M02-WebApp_Summary (ko `webapp/public/content/M02-WebApp_Summary.md`, en `webapp/public/content/en/M02-WebApp_Summary.md`) |
| 그림 | `webapp/public/diagrams/m02-pollynotes-architecture.ko.png`(3055x1400), `.en.png`(3104x1400), 소스 `pipeline/diagrams/src/m02-pollynotes-architecture.py` |
| 범위 | `바뀐 절만`: 2장 그림·번호 목록·후속 문장, 그리고 바꾸지 않은 ASCII 2개(7.1, 7.4)의 사유. 다른 재검증 내용은 보지 않음 |
| 변경 커밋 | `b7f27f9` (변환 직전 `ba30955`, ASCII 원본은 `git show ba30955:<파일>` 2장) |
| 기준 커밋 | `c72305e` (`git log -1 --format=%h`). `b7f27f9..HEAD` 사이에 M02 파일·그림·소스 변경 없음 |
| 다시 읽은 출처 수 | 0. 2장에는 출처 줄이 없고, 이번 변경은 출처를 더하거나 바꾸지 않았습니다. 그림은 ASCII 원본과 본문(2.1 표, 5장, 6.3, 7장, 8장, 9.5)으로 대조했습니다 |
| builder 보고서 | `.agents/tasks/builder/20261222-1034-M02-diagrams.md` |

## 2. 판정

**PASS** (차단 0, 권고 2, 참고 5, 판단 보류 4)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M02-WebApp_Summary` | ko 통과, en 통과 (2개 대상, 실패 0). 그림 파일 존재·alt·언어 접미사 포함 |
| `python3 pipeline/check_parity.py M02-WebApp_Summary` | 일치 (1개 모듈, 불일치 0) |
| `python3 pipeline/check_consistency.py` | 불일치 28건, 종료 코드 1. M16 2.1 표(M02~M13)와 README 집계. 이번 커밋 원인이 아니어서 판단 보류 H4로 둡니다 |

이미지 참조 형식: ko 56행 `![Pollynotes 아키텍처: …](/diagrams/m02-pollynotes-architecture.ko.png)`, en 56행 `…/m02-pollynotes-architecture.en.png`. 두 alt 모두 "그림"·"다이어그램"으로 시작하지 않고 흐름을 한 문장으로 적었습니다. 게시 PNG와 `pipeline/diagrams/out/` PNG의 SHA-1이 ko·en 모두 같습니다.

## 4. L8 대조 (그림 ↔ ASCII 원본 ↔ 본문)

소스에 언어 분기가 없고 모든 라벨이 `s.node(아이콘, ko, en)`·`bi()`·`layer_box(ko, en)`로 두 언어를 함께 받습니다. 두 PNG를 열어 보니 노드 11개와 간선 7개가 같은 자리, 같은 방향으로 나옵니다.

| ASCII 원본 | 그림 (소스 `>>`) | 번호 목록 | 판정 |
|---|---|---|---|
| 최종 사용자 ─인증▶ Cognito "사용자 풀 + 자격 증명 풀" | `user >> ① 인증 >> cognito` | 1 | 일치 |
| 최종 사용자 ─웹 UI▶ S3 "정적 웹 사이트 + MP3" | `user >> ② 웹 UI >> bucket` | 2 | 일치 |
| 최종 사용자 ─API 호출▶ API Gateway | `user >> ③ API 호출 >> api` | 3 | 일치 |
| API Gateway ──▶ Lambda (라벨 없음) | `api >> ④ >> fn` | 4 | 일치. "요청을 보냅니다"는 7.1의 "요청을 전달"과 맞음 |
| Lambda ─노트 CRUD▶ DynamoDB | `fn >> ⑤ >> table` | 5 | 일치 |
| Lambda ─텍스트→음성▶ Polly | `fn >> ⑥ >> polly` | 6 | 일치 |
| Lambda ─MP3 저장─▶ S3 (`◀` 가 S3 쪽) | `fn >> ⑦ >> bucket` | 7 | 일치. 방향 Lambda→S3 |
| Lambda "(List/Search/Delete/Create/Update/Dictate)" | Lambda 노드 둘째 줄 | 4 | 일치 |
| CloudWatch · X-Ray 상자 "모니터링·추적" (간선 없음) | 노드 2개, 보이지 않는 간선만 | 66행 문장 | 일치(분리는 H1) |
| "IAM · AWS STS 로 모든 접근 제어 / AWS SAM 으로 배포" | IAM 노드, SAM 상자(간선 없음) | 66행 문장 | 일치 |
| AWS 클라우드 경계 | `s.aws_cloud()` 그룹 | — | 일치 |

본문에 없는 관계는 없고 빠진 관계도 없습니다. 서비스 이름(Amazon Cognito, Amazon S3, Amazon API Gateway, AWS Lambda, Amazon DynamoDB, Amazon Polly, Amazon CloudWatch, AWS X-Ray, IAM · AWS STS, AWS SAM)은 본문 표기와 같습니다. 5장의 "Amazon Polly가 만든 MP3 파일 저장"과 ⑦(Lambda→S3)도 어긋나지 않습니다. 아이콘은 서비스별 클래스(`Cognito`, `SimpleStorageServiceS3Bucket`, `APIGateway`, `LambdaFunction`, `Dynamodb`, `Polly`, `Cloudwatch`, `XRay`, `IAM`)를 썼고, 비어 보이거나 다른 서비스로 보이는 것은 없습니다.

## 5. 바꾸지 않은 ASCII 2개의 사유 판단

| 위치 | 내용 | builder 사유 | 판단 |
|---|---|---|---|
| ko·en 299행 (7.1) | `사용자가 요청 ──▶ API Gateway 가 AWS 리소스로 라우팅 ──▶ 응답을 사용자에게 다시 전송` | 시간 순서만 있는 한 줄이고, 응답을 보내는 주체가 본문에 없어 그리면 관계를 만들게 됨. 2장 ③④에 같은 경로가 있음 | **타당.** 스킬의 "시간 순서만 있는 단순 목록은 바꾸지 않음"에 해당합니다. 그림으로 바꾸려면 응답이 리소스→API Gateway→사용자로 돌아오는 간선을 그려야 하는데, 7.1 문장과 출처는 응답 경로의 주체를 적지 않습니다. 또 이 줄은 Pollynotes가 아니라 API Gateway 일반 동작이라 2장 그림과 겹칩니다 |
| ko·en 347행 (7.4) | `1) 사용자 풀 로그인 ──▶ OAuth 2.0 토큰 발급 / 2) … 자격 증명 풀에서 임시 AWS 자격 증명으로 교환 / 3) … S3 · DynamoDB 등에 권한 있는 액세스` | 번호 목록 텍스트이고 3단계의 주체와 방향이 본문에 없음 | **타당.** 세 단계 모두 행위자(앱·클라이언트)가 문장에 없습니다. 그림으로 그리면 "앱"이나 "브라우저" 노드를 새로 만들거나 자격 증명 풀→S3 같은 본문에 없는 화살표를 그려야 합니다. 서비스 사이 구조가 아니라 단계 목록이므로 바꾸지 않는 쪽이 맞습니다 |

두 블록은 화살표 문자가 있는 `text` 펜스로 남아 있습니다. 그림으로 바꾸지 않더라도 마크다운 번호 목록으로 바꾸면 화살표 없이 같은 정보를 담을 수 있습니다(참고 N2).

## 6. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 권고 | L9 | `webapp/public/diagrams/m02-pollynotes-architecture.ko.png`, `.en.png` (간선 ③·⑥ 라벨) | `③ API 호출`/`③ API call`, `⑥ 텍스트→음성`/`⑥ Text to speech` | PNG 확대 확인. 원본 해상도에서 ③의 원 숫자 왼쪽 아래와 간선 사이, ko ⑥의 "성" 오른쪽 아래와 간선 사이가 1~3px입니다. 전체 축소 보기에서는 선이 글자에 닿아 보입니다. ⑦은 간격이 충분합니다 | 해당 간선에 키트의 라벨 위치 옵션(예: `labelangle`/`labeldistance`, 또는 `xlabel`) 중 키트가 허용하는 것을 쓰거나 `ranksep`/`nodesep`을 조정해 라벨과 선 사이를 띄웁니다. 키트 코드는 고치지 않습니다 |
| 권고 | R9 | `webapp/public/content/M02-WebApp_Summary.md:58-64`, `en/…:58-64`, 그리고 같은 파일 `:488` | "7. AWS Lambda가 MP3를 Amazon S3에 저장합니다." / 9.5 "어떤 화살표가 정확히 어디로 향하는지는 실습 아키텍처를 직접 확인하세요" | 같은 모듈 9.5(검증하지 못한 항목) 488행 | 새 번호 목록은 ASCII 화살표를 평서문 7개로 옮겼습니다. 정보는 ASCII에 있던 것뿐이지만, 9.5는 화살표 방향을 확인하지 못했다고 적고 있어 목록이 확인된 사실처럼 읽힙니다. 목록 뒤 66행 문장에 "번호와 화살표는 교재 그림을 옮긴 것이며, 화살표 방향은 [9.5](#95-검증하지-못한-항목)에 적은 대로 실습 아키텍처로 확인하지 못했습니다"를 ko·en에 함께 더하는 것을 제안합니다(앵커는 각 로케일의 실제 슬러그로 맞춤) |
| 참고 | 문체 | `en/M02-WebApp_Summary.md:56` | "…and calls AWS Lambda through Amazon API Gateway, and Lambda uses…" | — | alt 한 문장에 "and"가 두 번 이어집니다. "…calls AWS Lambda through Amazon API Gateway; Lambda then uses…" 정도로 영어 윤문 단계에서 다룹니다 |
| 참고 | L9 | `m02-pollynotes-architecture.en.png` (간선 ①) | `① Auth` | 소스 `bi("① 인증", "① Auth")` | "Auth"는 authentication과 authorization 어느 쪽으로도 읽힙니다. 본문 1번은 "authenticates"입니다. 선에 닿지 않게 배치를 바꿀 수 있으면 `① Authenticate`로 되돌리는 것을 고려합니다 |
| 참고 | L9 | `m02-pollynotes-architecture.*.png` (AWS SAM) | `AWS SAM / 배포` | builder 보고서 "키트 한계" | SAM만 아이콘 없는 상자라 다른 노드와 모양이 다르지만, 라벨이 분명해 의미 전달에는 문제가 없습니다 |
| 참고 | 기타 | `webapp/public/content/M02-WebApp_Summary.md:299`, `:347` (en 같은 줄) | 7.1·7.4의 `text` 펜스 | 5장 판단 | 그림으로 바꾸지 않은 것은 타당합니다. 화살표 문자 블록을 없애고 싶으면 마크다운 번호 목록으로 바꿀 수 있습니다(사실 변화 없음). 필수는 아닙니다 |
| 참고 | 기타 | `.agents/tasks/builder/20261222-1034-M02-diagrams.md` 1절 | "이 커밋에 `.agents/tasks/cross-module-notes.md`, `.agents/tasks/run-log.md`의 변경이 함께 들어갔습니다" | `git show --stat b7f27f9` | 실제로 `b7f27f9`에 함께 들어간 것은 `.agents/tasks/builder/20261222-1035-M03-diagrams.md`(M03 builder 보고서)입니다. `cross-module-notes.md`·`run-log.md`는 지금 작업 트리에서 미커밋 수정 상태입니다. 콘텐츠에는 영향이 없고 보고서 기술만 틀렸습니다 |

## 7. 검증 불가

없음.

## 8. 판단 보류

| # | 항목 | 이유 | 의견 |
|---|---|---|---|
| H1 | CloudWatch·X-Ray를 두 노드로 나누고 라벨을 "모니터링"/"추적"으로 따로 붙인 것 | ASCII는 한 상자에 "모니터링·추적"을 함께 붙였고, 8.1은 "CloudWatch는 추적을 관찰 가능성의 일부로 다룹니다"라고 씁니다. 분리 라벨이 CloudWatch는 추적을 하지 않는다고 말하지는 않으므로 틀린 것은 아닙니다 | 그대로 두어도 됩니다. 66행 문장이 "CloudWatch · X-Ray는 모니터링·추적"으로 함께 묶어 두었습니다. 8.1과 더 맞추려면 CloudWatch 둘째 줄을 "모니터링·추적"으로 둘 수 있습니다 |
| H2 | 7.4 353행 "Pollynotes의 사용자 → Cognito → API Gateway → Lambda → DynamoDB·S3 경로가 이 흐름입니다" | 2장 그림에는 Cognito→API Gateway 간선이 없습니다(ASCII 원본에도 없었음). 이번 변경 전부터 있던 문장이고 범위 밖입니다 | 이번 변환으로 생긴 차이가 아니므로 L8로 보지 않았습니다. 다음 윤문·재검증 때 "경로"가 그림의 간선이 아니라 인증 후 호출 순서라는 점이 드러나게 다듬을지 봅니다 |
| H3 | 표시 크기에서 라벨이 읽히는지 | PNG 폭이 3055/3104px라 본문 폭에서 크게 줄어듭니다. 이번 프롬프트에 `check:render`의 `그림=n(최소 축소 …%)` 값이 없습니다 | 메인 에이전트의 묶음 `check:render` 결과로 판단합니다. 축소율이 낮으면 위쪽 한 줄(CloudWatch·X-Ray·IAM·SAM)을 두 줄로 접어 가로 폭을 줄이는 것을 검토합니다 |
| H4 | `check_consistency.py` 불일치 28건 | M16 2.1 표(M02~M13)와 README 집계입니다. `b7f27f9`는 facts·deprecations·M16·README·출처 줄을 건드리지 않았으므로 이번 변경이 원인이 아닙니다. 프롬프트가 지정한 기계 검사(validate, parity)에도 들어 있지 않습니다 | 묶음 6(M16 재집계, README 수치)에서 맞출 몫입니다. 이번 판정에서는 차단으로 세지 않았습니다 |
