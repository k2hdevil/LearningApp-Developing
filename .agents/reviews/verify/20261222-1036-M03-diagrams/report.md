# M03 다이어그램 변환 검증 (D1, 바뀐 절만)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | M03 `M03-Environment_Summary.md` (ko·en) |
| 범위 | `바뀐 절만`: 커밋 `51fd1b9`가 바꾼 2.1절(그림 `m03-rest-api-request`, 번호 목록, 전송 계층 줄). L8·L9·R9와 이미지 참조 형식만 봅니다. 다른 재검증 내용은 보지 않았습니다 |
| 변환 직전 커밋(ASCII 원본) | `ba30955` (builder 보고서 기재. `git show ba30955:…` 46~49줄에서 확인) |
| 기준 커밋 | `c72305e` (HEAD. `51fd1b9` 이후 M03 파일·그림·소스는 바뀌지 않았음을 `git log`·`git diff`로 확인) |
| 다시 읽은 출처 | 0건. 바뀐 절에 출처 인용이 없고, 그림 대조 근거는 ASCII 원본과 교재 대장 `pipeline/extracted/M03.txt` 슬라이드 5입니다 |
| builder 보고서 | `.agents/tasks/builder/20261222-1035-M03-diagrams.md` |

## 2. 판정

**PASS** (차단 0, 권고 3, 참고 2)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M03-Environment_Summary` | ko·en 통과(실패 0). 경고는 게이트 9번 지원 종료 SDK 등장 7건씩(그림 변경과 무관) |
| `python3 pipeline/check_parity.py M03-Environment_Summary` | 일치 |
| `python3 pipeline/check_consistency.py` | 불일치 28건. M03 몫은 M16 2.1 표 M03 행(ko·en: 문서 16 / deprecations 18). 이 커밋은 facts·M16을 건드리지 않았고, content-rules 5장대로 M16 재집계(묶음 6)에서 맞출 항목이라 이 검증의 차단으로 세지 않습니다(참고 N2) |
| `python3 pipeline/diagrams/kit.py check m03-rest-api-request` | 점검 통과 |
| 게시 PNG ↔ `pipeline/diagrams/out/` PNG 해시 | ko `e7b9a4f4…`, en `9d825ff5…` 모두 일치 |
| 이미지 참조 형식 | ko 45줄 `.ko.png`, en 45줄 `.en.png`, 두 언어 모두 alt 있음 |

## 4. 대조 결과 요약

L8(그림 ↔ ASCII 원본 ↔ 본문):

| ASCII 원본 요소 | 그림(ko / en) | 소스 | 판정 |
|---|---|---|---|
| 클라이언트 애플리케이션 ──요청──▶ AWS REST API | ① 요청 / ① Request, 클라이언트 → API 실선 | `client >> … >> api` | 일치 |
| ◀──응답── | ② 응답 / ② Response, API → 클라이언트 점선 | `client << … << api` | 일치(화살촉이 클라이언트 쪽) |
| AWS REST API ──▶ 인스턴스 실행 | EC2 아이콘, ③ | `api >> ec2` | 일치 |
| ──▶ S3 파일 업로드 / 버킷 생성 | S3 버킷 아이콘, ③ | `api >> s3` | 일치(교재 슬라이드 5 "Amazon S3에 파일 업로드/버킷 생성"과도 맞음) |
| ──▶ 데이터베이스 항목 업데이트 | 일반 데이터베이스 아이콘, ③ | `api >> db` | 일치(특정 DB 서비스로 읽히지 않음) |
| 전송 계층: HTTP(S) · SigV4 · IAM 액세스 키 | 그림 밖 본문 50줄 | 없음 | 정보 유지(R9 권고 A3 참고) |

- 상자 5개, 간선 5개가 ASCII와 같고 본문에 없는 상자·관계는 없습니다. ko·en 소스에 언어 분기가 없고 라벨이 모두 `bi()`라 구조가 같습니다. 두 PNG를 열어 같은 배치임을 확인했습니다.
- "AWS REST API"를 아이콘 없는 상자로 둔 선택은 API Gateway로 오해되지 않게 하는 데 맞습니다.
- 바꾸지 않은 후보: `ba30955`의 ko·en을 `──┌└▶▼-->`로 다시 찾았고 46~48줄 한 그림뿐이었습니다. 현재 파일에는 상자 그림 문자와 `text` 코드 블록이 남아 있지 않습니다. builder의 "후보 없음"이 맞습니다.

## 5. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | R9 | `webapp/public/content/M03-Environment_Summary.md:46-48`, `en/…:46-48`, `pipeline/diagrams/src/m03-rest-api-request.py:25-27`, PNG 두 장 | "① 요청 … ② 응답 … ③" / "1. … 요청을 보냅니다. 2. … 응답을 돌려줍니다. 3. … 동작을 수행합니다." | `ba30955` 46~48줄(ASCII에는 번호가 없음), `pipeline/extracted/M03.txt` 슬라이드 5(요청·응답 라벨만 있고 순서 번호 없음) | ①②③ 번호와 순서 목록이 "응답 뒤에 동작이 일어난다"는 순서를 더합니다. 원본에 없는 순서이고 CreateBucket처럼 동작이 응답보다 먼저 끝나는 호출과도 어긋나게 읽힙니다. 동작 간선 세 개의 `③` 라벨을 지우고(ASCII처럼 라벨 없음), 번호 목록 3번을 목록 밖 문장 "AWS REST API로 인스턴스 실행, … 같은 동작을 할 수 있습니다." 정도로 옮기는 안을 권합니다. builder가 보고서 6장에서 물은 "③을 하나의 단계로 묶은 것"에 대한 답입니다. 판단 보류 H1도 참고하세요 |
| 권고 | L9 | `webapp/public/diagrams/m03-rest-api-request.ko.png`, `.en.png` (아래쪽 데이터베이스 간선, 약 x=1190 y=845 / en x=1270 y=845) | 아래쪽 간선의 "③" | 잘라 확대한 결과: 원 테두리가 선에 닿음. 위쪽·가운데 "③"과 ①②는 선과 떨어져 있음 | 위 R9 제안대로 `③`을 지우면 함께 해결됩니다. 라벨을 남기면 `xlabel`·`labeldistance` 등으로 선에서 띄웁니다(키트 코드는 고치지 않고 소스에서) |
| 권고 | R9 | `M03-Environment_Summary.md:50`, `en/…:50` | "전송 계층: HTTP(S) · SigV4 · IAM 액세스 키(ID, secret)" / "Transport layer: HTTP(S) · SigV4 · IAM access keys (ID, secret)" | `ba30955` 49줄(그림 안 라벨이었음), 교재 대장 슬라이드 5 강사 노트("대부분의 AWS 요청은 … 액세스 키로 서명", "HTTP가 전송한 AWS 요청에 인증 정보를 추가하는 … SigV4"), 본문 2.2절 | 그림 라벨이던 줄이 본문의 문장 아닌 조각으로 남았고, SigV4·액세스 키까지 "전송 계층"이라고 부르는 셈이 됐습니다. 본문 2.2절과 강사 노트 범위 안에서 문장으로 바꾸는 안: ko "요청은 HTTP(S)로 보내고 SigV4로 서명합니다. 서명에는 IAM 액세스 키(액세스 키 ID와 secret 액세스 키)를 씁니다(2.2절)." en "Requests are sent over HTTP(S) and signed with SigV4, using IAM access keys (an access key ID and a secret access key); see 2.2." |
| 참고 | — | `M03-Environment_Summary.md:45,48` ↔ `en/…:45,48` | ko "AWS REST API**로** … 수행합니다" / en "The AWS REST API performs actions" | — | ko는 "API로 (클라이언트가) 수행", en은 "API가 수행"으로 주어가 다릅니다. 사실 차이는 크지 않습니다. 위 R9 제안을 반영하면서 두 로케일을 같은 주어로 맞추면 됩니다 |
| 참고 | — | `pipeline/check_consistency.py` 출력 | "M16(ko) 2.1 표 M03: 문서 (16, 4, 2, 5, 5) / deprecations (18, 5, 3, 5, 5)" | 이번 커밋 diff(facts·M16 변경 없음) | 그림 변경과 무관한 집계 차이입니다. M16 재집계(묶음 6)에서 맞춥니다 |

## 6. 검증 불가

없음.

## 7. 판단 보류

| 번호 | 항목 | 의견 | 보류 이유 |
|---|---|---|---|
| H1 | ③ 번호를 L8(본문과 다른 관계, 차단)로 볼지 | R9 권고로 두었습니다. 간선과 노드 자체는 ASCII·교재와 같고, 더해진 것은 번호가 암시하는 순서뿐입니다. RunInstances처럼 응답 뒤에도 인스턴스 시작이 이어지는 호출이 있어 "틀린 순서"라고 단정하기 어렵습니다 | 순서를 단정한 문장이 본문에 없어 거짓으로 확정할 수 없음 |
| H2 | 표시 크기에서 라벨 가독성 | PNG 폭이 1624px(ko)·1700px(en)이고 라벨이 작은 편이라 본문 폭에서 많이 줄어들 수 있습니다 | 이 검증 프롬프트에 메인 에이전트의 `check:render` `그림=n(최소 축소 …%)` 값이 없음 |

## 8. 기타

- 확대 확인용으로 `/tmp/m03v_*.png` 6개를 만들었습니다. 이 에이전트의 권한 규칙이 `rm`을 막아 지우지 못했습니다. 저장소 밖 임시 파일입니다.
