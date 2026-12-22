# M10 다이어그램 변환 검증 보고서

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M10-Gateway_Summary (ko `webapp/public/content/M10-Gateway_Summary.md`, en `webapp/public/content/en/M10-Gateway_Summary.md`) |
| 작업 | 다이어그램 변환(D3) |
| 범위 | `바뀐 절만`: 3.1절(애플리케이션에서의 API Gateway 작동 방식 / How API Gateway Works in the Application) |
| 변경 커밋 | `d8de889` (builder 변환) |
| 변환 직전 커밋 | `1ae665d` (builder 보고서 기재, ASCII 원본 대조에 사용) |
| 기준 커밋(검증 시 HEAD) | `2fed185`. `d8de889` 이후 커밋은 M07·M09 변환뿐이고 M10 파일·그림·소스에는 변경이 없음을 `git diff d8de889 HEAD`로 확인 |
| 다시 읽은 출처 | 0건. 이번 변경은 그림 대체만이고 3.1절의 출처 줄·사실 문장은 바뀌지 않았습니다(재검증 범위 밖) |
| 본 그림 | `m10-apigw-request-response.ko.png`(1676×418), `.en.png`(1810×418). 전체와 좌·우 간선 라벨 구역을 잘라 확대해 봄 |

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 2)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M10-Gateway_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0). 그림 파일 존재·alt·언어 접미사 포함 |
| `python3 pipeline/check_parity.py M10-Gateway_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| 남은 ASCII 그림 | ko·en 본문에서 박스·화살표 문자(`─ │ ┌ └ ▶ ◀ ▲ ▼`) 검색 결과 0줄 |
| 이미지 참조 형식 | ko `![…](/diagrams/m10-apigw-request-response.ko.png)`, en `…en.png`. 규칙(content-rules 4장) 형식과 맞음 |

`check_consistency.py`는 이번 범위(그림 대체)와 관계가 없어 돌리지 않았습니다.

## 4. 대조 결과

### L8 그림 ↔ 본문·ASCII 원본

| 요소 | ASCII 원본(`1ae665d`) | 그림(ko / en) | 소스(`>>`/`<<`) | 본문 | 판정 |
|---|---|---|---|---|---|
| 노드 1 | 클라이언트 / client | 클라이언트 / Client (아이콘 `Client`) | `s.node(Client, …)` | "클라이언트" | 일치 |
| 노드 2 | 대괄호 처리 구간(API Gateway 자리) | Amazon API Gateway / Amazon API Gateway | `s.node(APIGateway, …)` | 첫 문장 "API Gateway는 요청 쪽에서 … 수행" | 일치. 대괄호 구간을 API Gateway 노드로 표시한 것은 본문 첫 문장이 뒷받침 |
| 노드 3 | 백엔드(통합 엔드포인트) / backend (integration endpoint) | 백엔드\n(통합 엔드포인트) / Backend\n(integration endpoint), 일반 상자 | `s.layer_box(…)` | "백엔드 엔드포인트는 통합 엔드포인트라고도 하며 Lambda 함수, HTTP 웹페이지 또는 AWS 서비스 작업" | 일치. 특정 서비스 아이콘을 쓰지 않아 본문의 세 가지 통합 대상을 모두 포괄 |
| 요청 간선 | 클라이언트 ─▶ […] ─▶ 백엔드 | 클라이언트 → API Gateway → 백엔드, 실선, "① 요청 방향" / "① Request direction", "①" | `client >> api`, `api >> backend` | 번호 목록 1 | 방향 일치 |
| 응답 간선 | 클라이언트 ◀─ […] ◀─ 백엔드 | 백엔드 → API Gateway → 클라이언트, 점선, "② 응답 방향" / "② Response direction", "②" | `client << api`, `api << backend` | 번호 목록 2 | 방향 일치. 점선은 키트의 `async_flow`("응답·비동기·관리 흐름(점선)")로 응답 용도에 맞음 |
| ko·en 구조 | — | 노드 3, 간선 4, 배치 동일 | 언어 분기 없음, 라벨 모두 `bi()` | — | 일치 |

본문에 없는 관계, 빠진 관계, 반대 방향 화살표는 없습니다. 서비스 이름 "Amazon API Gateway"는 본문 용어 "API Gateway"의 정식 이름입니다.

### L9 그림 품질

| 항목 | ko | en |
|---|---|---|
| 겹침·잘림 | 없음 | 없음 |
| 한글 깨짐 | 없음("클라이언트", "백엔드(통합 엔드포인트)", "① 요청 방향", "② 응답 방향" 모두 정상) | 해당 없음 |
| 라벨과 선 | 확대해 보니 "② 응답 방향"이 점선 곡선 바로 위에 있으나 닿지 않음. "①"·"②"도 선과 떨어져 있음 | "② Response direction"·"②" 모두 선과 떨어져 있음 |
| 아이콘 의미 | Client(클라이언트), API Gateway(Amazon API Gateway). 백엔드는 아이콘 없는 상자 | 같음 |
| 폭 | 1676px (2,200px 이하) | 1810px (2,200px 이하) |

표시 크기에서의 판독성(`check:render`의 `최소 축소` 값)은 프롬프트에 결과가 없어 판단 보류로 둡니다(5장).

### R9 ASCII 대체 부작용

| 항목 | 결과 |
|---|---|
| ASCII 정보 보존 | 요청 쪽 5단계(권한 부여·구성·계측·변환·매핑)와 응답 쪽 3단계(구성·변환·매핑)는 그림에 없지만 그림 바로 위 문장과 아래 번호 목록 1·2에 모두 있습니다. 노드·방향 정보는 그림에 있습니다. 빠진 정보 없음 |
| 번호 목록이 더한 내용 | 목록 1·2의 내용은 ASCII 원본과 바로 위 본문 문장 범위 안입니다. 새 사실 없음 |
| "위 그림"·번호 참조 | ko·en 모두 "위 그림"/"above figure" 같은 참조가 3.1절에 없습니다. 깨진 참조 없음 |
| ko·en 목록 | 문장·항목 수 대응 |

## 5. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | R9 | webapp/public/content/M10-Gateway_Summary.md:232-233, en 같은 줄 | "1. **요청 방향**: … API Gateway가 권한 부여·구성·계측·변환·매핑을 수행합니다." | 같은 절 228줄 "API Gateway는 요청 쪽에서 **권한 부여·구성·계측·변환·매핑**을 수행하고, 응답 쪽에서 **구성·변환·매핑**을 수행합니다." | 그림 앞 문장과 목록이 같은 단계를 두 번 말합니다. 접근성 목록(결정 #28) 때문에 생긴 반복이라 그대로 두어도 됩니다. 윤문 단계에서 줄이려면 228줄 첫 문장을 "API Gateway는 요청과 응답 양쪽에서 처리를 수행하며, 이 구성은 개발자의 책임입니다." 정도로 두고 단계는 목록에만 남기는 방법이 있습니다(사실 범위 변화 없음) |
| 참고 | L9 | webapp/public/content/M10-Gateway_Summary.md:232-233, en 같은 줄 | 목록 번호 "1.", "2." / 그림 라벨 "①", "②" | `m10-apigw-request-response.{ko,en}.png` | 번호 표기가 달라 대응이 한눈에 덜 보입니다. 키트·스킬의 다른 모듈 관례가 `1.`이면 그대로 둡니다 |

## 6. 검증 불가 목록

없음.

## 7. 판단 보류 목록

| 항목 | 이유 | 의견 |
|---|---|---|
| 표시 크기에서의 판독성(L9) | 메인 에이전트의 `check:render` 결과(`그림=n(최소 축소 …%)`)가 프롬프트에 없음 | 폭 1676·1810px, 높이 418px의 가로형 그림이고 라벨 글자가 원본에서 약 20px이라 일반 본문 폭에서 읽힐 것으로 보이지만, 수치로 확인되기 전까지 보류합니다 |
