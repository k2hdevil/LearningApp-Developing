# M06 다이어그램 변환 시범 검증

## 1. 대상과 범위

| 항목 | 내용 |
|---|---|
| 대상 | M06 `M06-Storage2_Summary.md` (ko·en) 4.1절 미리 서명된 URL 그림 |
| 그림 | `webapp/public/diagrams/m06-presigned-url-flow.ko.png`(1743x582), `.en.png`(1811x585), 소스 `pipeline/diagrams/src/m06-presigned-url-flow.py` |
| 범위 | `바뀐 절만`. 4.1절의 그림 교체 부분(ko·en 687~694줄)만 봤습니다. 재검증 결과는 다시 보지 않았습니다 |
| 변경 커밋 | `6f4c4e7`(builder 변환), `4117a7c`(S3 아이콘을 `SimpleStorageServiceS3BucketWithObjects`로 교체) |
| 기준 커밋 | `d0322fb` (HEAD). M06 ko·en, 그림 PNG, 그림 소스는 `4117a7c` 이후 바뀌지 않았습니다(`git diff --quiet 4117a7c HEAD`) |
| ASCII 원본 | `git show b68a76e:webapp/public/content/M06-Storage2_Summary.md` 4.1절. builder가 쓴 `b1e85bf`의 4.1절과 같습니다(diff 없음) |
| 게시 PNG | `pipeline/diagrams/out/`의 렌더 결과와 md5가 같습니다(ko `9af48943…`, en `e6b2008b…`). 지금 소스로 만든 그림입니다 |
| 다시 읽은 출처 | 1건. 4.1절 출처 [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)(MCP `read_documentation`) |

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 5)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M06-Storage2_Summary` | ko·en 모두 `통과`. 경고는 `AWS SDK for Java 1.x` 지원 종료 항목 등장 4건씩(로케일별)으로 이번 그림 변경과 무관합니다. 그림 파일 존재·alt·언어 접미사 검사(12번)도 통과 |
| `python3 pipeline/check_parity.py M06-Storage2_Summary` | `일치` (1개 모듈 · 일치 1 · 불일치 0). 그림 이름·순서 포함 |
| `python3 pipeline/check_consistency.py` | `집계 검사: 불일치 28건`. M06 몫은 M16(ko·en) 2.1 표 M06 행 `문서 (26, 10, 11, 4, 1) / deprecations (24, 9, 9, 5, 1)` 두 줄이고 나머지는 다른 모듈과 README 합계입니다. 이번 변경은 출처 줄·N장·deprecations를 건드리지 않아 집계에 영향이 없습니다. M16 재집계(묶음 6) 몫이라 이전 verifier 보고서(M08·M10·M11)와 같이 `참고`로 둡니다(N5) |

## 4. L8 그림 ↔ 본문 대조 (차단 0)

ko·en PNG를 `read`로 열고, 라벨과 선이 가까운 곳은 PIL로 잘라 2배 확대해 다시 봤습니다(작업 사본은 `/tmp/m06v/`, 저장소 밖).

| ASCII 원본 요소 | 그림(ko / en) | 본문·출처 근거 | 판정 |
|---|---|---|---|
| 상자 "클라이언트" / "Client" | `Client` 아이콘, "클라이언트" / "Client" | 4.1 본문 "AWS 보안 인증이나 권한이 없는 사용자가 … 검색(GET)하거나 … 업로드(PUT)" | 일치 |
| 상자 "애플리케이션 (EC2 등)", 안에 "IAM 자격 증명으로 미리 서명된 URL 생성 ②" | `EC2` 아이콘, 라벨 1줄 "애플리케이션 (EC2 등)" / "Application (EC2, etc.)", 2줄 "② IAM 자격 증명으로 URL 생성" / "② Generates URL with IAM credentials" | 본문 705줄 "미리 서명된 URL이 사용하는 보안 인증은 그 URL을 생성한 IAM 주체의 것", 표 "보안 인증정보" 행. 출처 "The credentials used by the presigned URL are those of the … IAM principal who generated the URL" | 일치. ②가 간선이 아니라 상자 안에 있는 것도 원본과 같습니다 |
| 상자 "Amazon S3 대상 객체" | S3 버킷(객체 포함) 아이콘, "Amazon S3 / 대상 객체" / "Amazon S3 / Target object" | 본문 표 "객체 키 | 단일 객체" | 일치. 서비스 표기 `Amazon S3`는 본문과 같습니다 |
| ① 클라이언트 → 애플리케이션 "링크 요청" | 실선, 화살촉이 애플리케이션 쪽 | ASCII 원본 ① | 방향 일치 |
| ③ 애플리케이션 → 클라이언트 "미리 서명된 URL 반환" | 점선, 화살촉이 클라이언트 쪽 | ASCII 원본 ③ | 방향 일치 |
| ④ 클라이언트 → Amazon S3 "미리 서명된 URL로 직접 GET/PUT" | 곡선 실선, 애플리케이션을 거치지 않고 S3로 | 출처 "A presigned URL can be entered in a browser or used by a program to download an object", "allow someone to upload a specific object" | 방향·경로 일치. 라벨에서 "직접"은 빠졌지만 선이 애플리케이션을 거치지 않고, 번호 목록 4에 "직접"이 있습니다 |

- 본문에 없는 상자·관계: 없습니다. 소스의 `app >> s.invisible() >> obj`는 배치용 보이지 않는 간선이고 그림에 그려지지 않습니다(SVG의 간선 `<g>` 3개).
- 빠진 관계: 없습니다(상자 3, 화살표 3, 상자 안 동작 1).
- ko·en 구조: 한 소스에서 `bi()`로 렌더했고, 두 PNG의 노드 배치·간선 수·선 종류(실선/점선/곡선)·번호가 같습니다. SVG 텍스트도 언어별 8개 라벨이 1:1로 대응합니다.
- "애플리케이션 (EC2 등)"과 클라이언트가 링크를 요청하는 단계는 교재 ASCII에서 온 것이고 출처 문서는 이 중간 애플리케이션을 직접 그리지 않습니다. 이번 변경이 더한 관계가 아니고, "등"으로 예시임을 밝혀 L8 위반으로 보지 않았습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거(URL 또는 파일) | 제안 |
|---|---|---|---|---|---|
| 참고 | L9 | `webapp/public/diagrams/m06-presigned-url-flow.ko.png`, `.en.png` | 폭 1743px / 1811px, 라벨 글자 높이 약 22px | PNG 크기와 `read`로 본 글자 크기. 본문 폭(약 800~1000px로 가정)에 맞춰 줄면 라벨이 원래의 절반 정도(약 10~12px)로 보일 수 있습니다. 위쪽 약 120px(높이의 약 20%)가 비어 있습니다 | 실제 표시 폭은 이번에 보지 못했습니다(판단 보류 H1). 메인 에이전트의 렌더 검사 때 확대 없이 읽히는지 한 번 보면 됩니다. 클릭 확대(`DiagramImage`)가 있어 고치지 않아도 됩니다 |
| 참고 | L9 | 같은 그림 | ③ "Return presigned URL"의 "URL", ④ "GET/PUT with presigned URL"의 "URL"이 곡선에 가까움 | 2배 확대(`/tmp/m06v/en-l3.png`, `en-l4.png`)에서 원본 기준 약 5~6px 떨어져 있고 닿지 않습니다. ko도 같은 위치가 가깝지만 닿지 않습니다 | 고칠 필요 없습니다. 다른 모듈에서 영어 라벨이 더 길면 닿을 수 있으니 builder가 en을 먼저 확인합니다 |
| 참고 | R9 | ko:689~690, en:689~690 | `![…](/diagrams/m06-presigned-url-flow.ko.png)` 다음 줄에 바로 `1. 클라이언트가 …` | CommonMark에서 `1.`로 시작하는 목록은 문단을 끊을 수 있어 렌더에는 문제가 없습니다. 파일의 다른 목록·표는 앞에 빈 줄을 둡니다(694→695줄) | 원하면 그림 줄 뒤에 빈 줄을 하나 넣습니다. 스킬 6단계 예시에도 빈 줄을 보이면 모듈 사이 형식이 같아집니다 |
| 참고 | R9 | ko:692·701, en:692·701 | "미리 서명된 URL(PUT/GET, 만기, 단일 객체)" 와 바로 아래 표 "HTTP 메서드 / 객체 키 / 만료 시간 간격" | 같은 세 정보가 목록 3과 표에 연달아 나옵니다. ASCII 원본 ③ 라벨에 있던 것을 옮긴 것이라 새로 생긴 반복은 아닙니다 | 고치지 않아도 됩니다. 줄이려면 목록 3을 "미리 서명된 URL을 클라이언트에 반환합니다"로 두고 괄호는 표에 맡깁니다(ko·en 함께) |
| 참고 | C2 | `M16-NewFeatures_Summary.md` 2.1 표 M06 행(ko·en), README 합계 | `문서 (26, 10, 11, 4, 1) / deprecations (24, 9, 9, 5, 1)` | `check_consistency.py` | M16 재집계 때 맞춥니다. 이번 변경과 무관합니다 |

### 문제 없음으로 확인한 것

- **번호 목록 1~4 (R9)**: 네 문장 모두 ASCII 원본의 상자·라벨을 풀어 쓴 것이고 원본에 없던 사실(서비스, 조건, 수치)은 없습니다. 번호는 그림의 ①②③④와 같은 단계를 가리킵니다. en 2의 "with its IAM credentials"의 "its"는 ko에 없지만 본문 705줄(생성한 IAM 주체의 보안 인증)과 출처에 맞아 사실 차이가 아닙니다.
- **ASCII 정보 보존 (R9)**: ③의 "(PUT/GET, 만기, 단일 객체)"는 목록 3으로, ④의 "직접"은 목록 4로 옮겨졌습니다. 빠진 정보가 없습니다.
- **"위 그림"·번호 참조 (R9)**: M06 ko·en에 "위 그림", "아래 그림", "diagram", "figure"를 가리키는 문장이 없습니다(`grep`). 그림 앞 문장 "미리 서명된 URL의 발급·사용 흐름입니다." / "The flow for issuing and using a presigned URL:"은 그림을 가리키는 소개로 맞습니다.
- **아이콘 의미 (L9)**: `4117a7c` 이후 S3는 녹색 버킷과 그 안의 도형(객체)으로 그려져 S3로 읽힙니다. 속 빈 고리(`SimpleStorageServiceS3Object`)는 더 쓰이지 않습니다. EC2는 주황 칩 아이콘, 클라이언트는 `Client` 데스크톱 아이콘입니다. 비어 보이거나 다른 서비스로 보이는 아이콘은 없습니다.
- **겹침·잘림·한글 (L9)**: 노드·라벨 겹침, 잘림, 한글 깨짐(□)이 두 언어 모두 없습니다. ③ 점선은 애플리케이션 아이콘 왼쪽에서 나와 라벨을 가로지르지 않습니다. ④ 곡선은 애플리케이션 라벨 아래를 지나며 닿지 않습니다.
- **이미지 참조 형식**: ko `.ko.png`, en `.en.png` 접미사가 맞습니다. alt는 "그림"·"다이어그램"으로 시작하지 않고 흐름을 한 문장으로 설명합니다. ko alt와 en alt의 내용(링크 요청 → 애플리케이션이 만든 URL → S3 객체에 직접 GET/PUT)이 같습니다.

## 6. 검증 불가, 판단 보류

**검증 불가**: 없습니다.

**판단 보류**

| # | 항목 | 이유 |
|---|---|---|
| H1 | 앱 화면에서 그림이 줄어든 크기로 읽히는지 | 병렬 실행 규칙상 verifier는 `npm run dev`·`check:render`를 돌리지 않습니다. 본문 표시 폭을 알 수 없어 위 L9 참고 1건의 크기는 추정입니다 |
| H2 | 아이콘 이용 조건 | `pipeline/diagrams/LICENSE-NOTES.md`대로 확인되지 않은 상태입니다. 검증 범위 밖이라 등급을 매기지 않았습니다 |

## 7. 도구 체인 평가 (verifier 쪽)

검증에 쓴 것: `read`(PNG 전체 보기), PIL 잘라 확대(`/tmp`), `pipeline/diagrams/out/*.svg`의 `<text>` 추출, `git show`로 ASCII 원본, MCP로 출처 1건. 걸린 시간의 대부분은 확대 이미지를 만드는 일이었습니다.

| # | 부족했던 점 | 영향 | 제안 |
|---|---|---|---|
| T1 | `read`는 PNG를 통째로 축소해 보여 줍니다. 라벨과 선의 간격(L9 "라벨이 선에 닿음")은 축소 화면으로 판정하기 어렵습니다 | 이번에는 PIL로 영역을 잘라 2배로 키운 뒤 다시 `read`로 열었습니다. 좌표를 눈대중으로 골라야 했습니다 | 스킬 검증 절에 "가까운 곳은 잘라 확대해 본다"와 명령 예를 넣거나, 키트에 `kit.py inspect <이름> --zoom` 같은 확대 출력이 있으면 좋겠습니다(키트는 읽기 전용이라 제안만 합니다) |
| T2 | 그림의 노드·간선 목록을 기계로 읽을 수단이 없습니다. SVG `<title>`은 노드 ID가 해시값이고, ③처럼 `client << … << app`으로 그린 간선은 SVG 제목이 `client->app`으로 나와 실제 화살 방향(app → client)과 반대로 읽힙니다 | L8의 방향 판정을 PNG 눈 확인과 소스 코드 읽기에 기댈 수밖에 없었습니다 | 렌더 때 `out/<이름>.edges.txt`(보이는 간선마다 출발·도착 라벨, 선 종류, 라벨)를 함께 내면 ASCII 원본과 표로 대조할 수 있습니다 |
| T3 | `out/`의 SVG는 git에 없어서 다른 시점의 verifier는 다시 렌더해야 텍스트를 볼 수 있습니다 | 이번에는 `out/` PNG가 게시본과 md5가 같아 SVG를 믿고 썼습니다 | 스킬 검증 절에 "게시 PNG와 `out/` PNG의 해시가 같을 때만 SVG 텍스트를 근거로 쓴다"를 적어 둡니다 |
| T4 | 스킬의 R9 확인 방법이 `git show <이전 커밋>`이라고만 해서 어느 커밋인지 정하지 않습니다. 이번에는 부르는 쪽(`b68a76e`)과 builder 보고서(`b1e85bf`)가 다른 커밋을 줬습니다(4.1절은 둘이 같았음) | 두 커밋을 diff로 맞춰 본 뒤 진행했습니다 | builder 보고서 서식에 "변환 직전 커밋"을 필수 칸으로 두고 verifier는 그 커밋을 씁니다 |
| T5 | L9에 "표시 크기에서 읽히는가" 기준이 없습니다. 폭 1700px대 PNG가 본문 폭으로 줄 때 글자 크기를 볼 방법이 verifier에게 없습니다(빌드·렌더 금지) | 판단 보류 H1로 남겼습니다 | `check:render`가 그림마다 표시 폭(`naturalWidth` 대비 `clientWidth` 비율)을 출력하면 verifier가 보고서에서 그 값을 인용할 수 있습니다 |
| T6 | L8·L9·R9 코드는 `aws-architecture-diagram` 스킬에만 있고 verifier 정의의 절차(2단계 문장)와 심각도 표(L1~L7, R1~R8)에는 없습니다 | 등급은 이번 프롬프트(L8 차단, L9·R9 권고)를 따랐습니다 | verifier 정의의 심각도 표에 L8(차단), L9·R9(권고)를 더합니다 |
| T7 | ko·en 그림 구조 비교는 `check_parity.py`가 이름·순서만 봅니다 | 한 소스에서 `bi()`로 렌더하므로 구조는 같게 만들어지지만, 이를 확인하려면 소스와 두 PNG를 따로 봐야 했습니다 | 스킬에 "소스에 언어별 분기(`if lang`)가 없으면 구조가 같다고 보고 라벨 길이만 확인한다"를 적으면 L8의 ko·en 대조가 짧아집니다 |
