# 빌드 보고서

작성 시점의 검증 환경: macOS(Apple Silicon), uv 0.11.11, Graphviz 15.1.1, diagrams 0.25.1(Python 3.12), 폰트 Apple SD Gothic Neo.
다른 OS와 다른 Graphviz 버전에서는 실행해 보지 않았습니다(7절).

## 1. 폴더 구조

```
aws-diagram-kit/
  render.sh  kit.py  README.md  LICENSE-NOTES.md  .gitignore
  aws_diagram_kit/
    config.py       버전·기본값 한 곳 (diagrams, Python, Graphviz 주 버전, 기본 모드, 폰트 후보, 영문 글자 크기·색)
    labels.py       bi(), BiLabel, 모드, 경고 (표준 라이브러리만)
    fonts.py        폰트 감지·설치 안내 (표준 라이브러리만)
    style.py        diagram(), 그룹·간선·node() 헬퍼, 라벨 점검
    embed_svg.py    SVG 아이콘 base64 내장
    cli.py          new / render / list / check / clean
    templates/new_diagram.py.tmpl
  diagrams/         ex-vpc-three-tier.py  ex-request-flow.py  ex-oidc-federation.py
  docs/             style-guide.md  ai-prompt.md  build-report.md  img/(예제 PNG 3개)
  out/              렌더 결과 (git 제외)
```

## 2. 열린 점에서 정한 것

| 항목 | 결정 | 이유 |
|---|---|---|
| CLI 구현 | **Python(`kit.py`)**, `render.sh`는 `python3 kit.py`를 부르는 래퍼 | 쉘은 macOS(BSD)와 Linux(GNU) 명령 차이(`sips`, `sed -i`, `date` 등)를 계속 맞춰야 하고 Windows는 WSL이 필요합니다. Python 표준 라이브러리만 쓰면 PNG 크기 읽기, 폰트 감지, 라벨 점검을 한 코드로 처리합니다. 래퍼는 `bash -n`·`zsh -n`을 통과합니다. |
| 한·영 표시 방식 | **HTML 라벨**: 한국어 줄 + 영어 줄(10pt, 회색 `#5F6B7A`) | 같은 위치에서 두 방식을 렌더해 비교했습니다. 두 줄 일반 텍스트는 같은 크기·색이라 두 언어가 구분되지 않고 간선 라벨이 선에 더 붙어 보였습니다. HTML 라벨은 노드, 그룹, 간선 라벨 모두에서 안정적으로 렌더됐습니다. 필요하면 `config.LABEL_STYLE = "plain"`으로 일반 두 줄로 바꿀 수 있습니다(이 대체 경로는 렌더 확인을 하지 않았습니다). |

## 3. 원본에서 바꾼 점

| 항목 | 원본 | 키트 |
|---|---|---|
| 라벨 | 한국어 문자열 | 모든 라벨 `bi(ko, en)`, 모드 3종. 같은 값이면 한 번만 그림 |
| 기본 라벨 | "AWS 클라우드", "리전 us-west-2", "학습자 PC" 하드코딩 | 한·영 쌍. 리전은 `<AWS_REGION>` 자리표시자, `onprem()` 기본 "온프레미스 / On-premises" |
| `local_pc()` 등 학습 맥락 헬퍼 | 있음 | 삭제. 대신 일반 `group()` 제공 |
| 그룹 헬퍼 | `vpc("VPC 10.0.0.0/16")` 문자열 | `vpc(bi(...), cidr=)`, 서브넷도 `cidr=` (양쪽 언어 첫 줄 끝에 붙임) |
| 노드 | `Icon("라벨")` 직접 호출 | `s.node(Icon, ko, en)`가 높이까지 계산 (HTML 라벨은 `\n`이 없어 diagrams의 높이 계산이 어긋남) |
| 차단 간선 기본 라벨 | `차단` | `bi("차단", "Blocked")`. 라벨을 주면 "차단 … / Blocked: …" |
| 간선 라벨 | 그대로 | 선과 글자가 붙지 않게 아래 여백 추가 |
| 여백 | `nodesep` 0.6, `ranksep` 0.8, `margin` 14, `pad` 0.4 | 0.7, 1.0, 18, 0.5 (라벨이 두 배로 길어짐) |
| 폰트 | `Apple SD Gothic Neo` 고정 | 자동 감지(macOS, Noto Sans CJK KR, Nanum, 맑은 고딕), `AWS_DIAGRAM_FONT`로 지정, 없으면 종료 코드 2 |
| PNG 크기 | macOS 전용 `sips` | Python으로 PNG 헤더 읽기 |
| 출력 이름 | `name.png` | `name.png`(both) / `name.ko.png` / `name.en.png`, 스크립트 이름에서 자동 |
| 실행기 | `uv run --with diagrams --with pillow` | 같은 방식. Pillow는 예제가 쓰지 않아 기본에서 뺌(`EXTRA_PACKAGES`). 버전은 `config.py` 한 곳. uv가 없으면 안내하고 `AWS_DIAGRAM_PYTHON`으로 직접 지정 가능 |
| RENDER.txt | 이름, 크기, 시각, 버전 | 라벨 모드 열 추가 |
| 라벨 점검 | 없음 | `bi()` 경고, 일반 문자열·같은 라벨 그룹 경고, `check`가 그리지 않고 실행해 모음 |
| 서브커맨드 | 렌더 스크립트 하나 | `new`, `render`, `list`, `check`, `clean` |
| 아이콘 | 교재 저장소의 렌더 환경 | 아이콘 파일 복사 없음. diagrams가 설치 시 제공하는 것만 사용 |

## 4. 레이아웃·폰트 발견과 해결

1. **영어 줄이 있어도 한국어가 먼저 눈에 들어와야 합니다.** 영어를 10pt 회색 HTML 글자로 두어 해결했습니다(2절).
2. **간선 라벨이 선에 붙음.** 두 줄 라벨의 아래 줄이 선에 닿았습니다. 간선 라벨에만 아래 여백(4pt 빈 줄)을 넣었습니다.
3. **HTML 라벨의 노드 높이.** diagrams는 높이를 `\n` 개수로 계산해서 HTML 라벨은 아이콘과 글자가 겹치기 쉬웠습니다. `s.node()`가 줄 수로 높이를 정합니다.
4. **차단 간선 라벨이 그룹 경계를 가로지름(예제 2).** 가운데 라벨이 네임스페이스 상단 경계에 겹쳤습니다. `near="head"`는 DB 아이콘과 겹쳐서 실패했고, `near="tail"` + `labeldistance="4.5"`, `labelangle="75"`로 네임스페이스 안쪽 빈 곳에 놓았습니다.
5. **NAT → 인터넷 게이트웨이 간선이 크게 돌아감(예제 1).**
   원본 구성 그대로 옮기면 인터넷 게이트웨이가 위 AZ 쪽으로 끌려가 아래 AZ로 가는 간선이 AZ 라벨 옆을 지났습니다. ⑤를 `constraint="false"`로 두면 게이트웨이는 가운데로 왔지만 ⑤가 VPC 위쪽을 크게 돌며 VPC 라벨, ③ 간선, 그룹 경계를 지나갔습니다.
   `igw << 간선 << nat`(순위는 게이트웨이 → NAT, 화살표만 반대)와 ④의 `constraint="false"`로 NAT 그룹이 두 AZ 사이 가운데 띠에 놓이고 ⑤는 곧은 가로선이 됐습니다. 그림 너비도 약 5,100px에서 약 4,570px로 줄었습니다.
6. **영어 모드에서만 라벨이 경계에 닿음(예제 3).** 영어 라벨이 더 넓어 ⑥ 라벨이 "Outside AWS" 상자 경계에 닿았고 `ranksep`을 1.6에서 2.2로 넓혔습니다. 완전히 떨어지지는 않았습니다(5절 남은 문제).
7. **조건이 다른 워크로드의 위치(예제 3).** 위쪽에 두면 차단 간선이 ① ② 간선과 겹쳐서 먼저 선언해 아래로 보냈습니다.
8. **폰트.** Apple SD Gothic Neo는 한글과 영문을 모두 가져서 영어 줄에 폰트를 따로 지정하지 않았습니다. fc-list 이름은 쉼표로 여러 별칭이 나오므로(예: `NanumBarunGothic,나눔바른고딕`) 쉼표로 쪼개 비교합니다.
9. **`bi()`가 반환한 값은 `str`의 하위 클래스**입니다. diagrams와 graphviz에 문자열로 그대로 들어가고, 헬퍼는 `.ko`·`.en`로 다시 조합합니다(CIDR 덧붙이기, 정렬, 차단 접두어).

## 5. 시각 확인 결과

PNG를 `scratch/`에 새 이름으로 복사해 이미지 읽기 도구로 열어 확인했고 확인 후 scratch를 지웠습니다. 모드 3종 × 예제 3개를 마지막 렌더에서 모두 봤습니다.
확인 항목: 라벨 잘림·겹침, 한글 깨짐, 아이콘 누락, 간선이 다른 상자·라벨을 가로지르는지.

| 예제 | both | ko | en |
|---|---|---|---|
| ex-vpc-three-tier (4571×2414 / 4560×2112 / 4616×2112) | 통과. 한글 깨짐·아이콘 누락 없음. 상자 경계를 지나는 간선은 필요한 곳(IGW → LB, 앱 → NAT)뿐 | 통과 | 통과. ④ 간선의 곡선이 "Egress IP" 라벨 오른쪽 끝에 가깝게 지남 |
| ex-request-flow (2906×1006 / 2906×920 / 2884×920) | 통과. 차단 라벨은 네임스페이스 안쪽에 놓이고 간선과 겹치지 않음 | 통과 | 통과 |
| ex-oidc-federation (2897×1904 / 2801×1612 / 3218×1612) | 통과. 간선끼리 교차하지만 라벨 위에서 교차하지 않음 | 통과 | 아래 남은 문제 |

남은 문제(고치지 않음):
- ex-oidc-federation `en`: "Blocked: sub mismatch" 라벨 가운데를 차단 간선이 지나 밑줄처럼 보입니다. `⑥ Temporary credentials`는 "Outside AWS" 상자 경계에 가깝습니다. ⑦ 곡선의 일부가 "Role trust policy" 라벨 왼쪽 글자에 닿습니다.
- ex-oidc-federation 전체 모드: ⑦ 간선이 ④ 간선과 교차하고, 긴 곡선으로 돌아갑니다(Graphviz 자동 경로).
- ex-vpc-three-tier: 서브넷 라벨이 4줄(한 2 + 영 2)이라 글자가 작게 보입니다. 이미지 폭이 4,500px 이상이라 문서에 넣을 때 축소됩니다.
- SVG는 파일 안에 절대 경로가 없고 base64 아이콘이 들어 있는지만 확인했습니다. 브라우저에서 열어 보지는 않았습니다.

## 6. 검증 결과

| # | 항목 | 결과 |
|---|---|---|
| 1 | `./render.sh check` | 통과(uv, Graphviz 15.1.1, Apple SD Gothic Neo, Python 3.13.2, 예제 3개 라벨 점검) |
| 2 | `render --mode all` | PNG 9개, SVG 9개. 모든 SVG에서 절대 경로 `href` 0개, base64 data URI 있음. 렌더 경고 0건 |
| 3 | 시각 확인 | 5절. 발견한 문제 중 4절 2~7번을 고쳤고 5절의 남은 문제는 그대로 둠 |
| 4 | `new foo` → `render foo` | 성공(모드 3종). `bi("한국어만 있음")`, 한 언어 노드 라벨, 일반 문자열 간선 라벨을 넣은 뒤 `check`가 3건을 잡고 종료 코드 1. `render`는 경고 3건을 출력하고 종료 코드 0. 확인 후 foo 삭제 |
| 5 | 구문 | `render.sh`는 `bash -n`·`zsh -n`, Python 12개 파일은 `python -m py_compile` 모두 통과. 개인 홈 경로, 계정 ID 형식(12자리 숫자), 고객사·교재 이름을 grep으로 찾아 0건 |
| 6 | git | 새 폴더 `git init`, 로컬 커밋 1개. push·원격 없음 |
| 기타 | 종료 코드 2 | `AWS_DIAGRAM_FONT`에 없는 폰트를 주면 2, PATH에서 `dot`을 뺀 환경에서 2, 잘못된 모드 값은 2 |
| 기타 | uv 없는 경로 | `python -m venv` + `pip install diagrams==0.25.1` 후 `AWS_DIAGRAM_PYTHON`으로 `render` 성공 |

`check`는 동작 확인용으로 라벨을 `both` 모드로만 점검합니다. 경고는 모드와 무관한 입력 오류만 잡습니다.
`bi("Server", "Server")`처럼 두 값이 같으면 번역 누락이 아니라 고유명사로 보고 통과시킵니다. 한국어 줄이 필요한 일반 단어에 영어만 두 번 넣는 실수는 잡지 못합니다.

## 7. 확인하지 못한 것

- Linux, WSL, Windows에서의 실행. 폰트 후보와 `fc-list` 처리는 코드에 있지만 macOS에서만 돌려 봤습니다. Windows는 `fc-list`가 없을 때 `C:\Windows\Fonts\malgun.ttf` 존재만 확인하는 경로이고 실행하지 않았습니다.
- Graphviz 15.1.1 외 버전에서의 레이아웃. 배포판 패키지 버전이 달라 Graphviz 15 검사를 `AWS_DIAGRAM_SKIP_GRAPHVIZ_VERSION=1`로 건너뛸 수 있게 했지만, 그 경우 그림이 달라지는지는 보지 않았습니다.
- `config.LABEL_STYLE = "plain"` 대체 경로의 렌더(코드만 있음).
- 예제의 AWS 사실(라우팅 요약, NAT 게이트웨이 리전 모드, OIDC 연합 호출 순서, 보안 그룹·NetworkPolicy 표현)을 AWS 공식 문서로 다시 대조하지 않았습니다. 원형 그림의 내용을 옮겼고 각 예제 docstring에 "외부 게시 전 확인"으로 적었습니다. 예제 2의 "Pod IP가 서브넷 주소에서 온다"는 VPC CNI를 쓰는 경우라는 단서를 붙였지만 문서로 확인하지 않았습니다.
- 그룹 색은 원형 그림의 값이고 AWS 공식 색 규정과 비교하지 않았습니다.
- 아이콘 사용 조건. 판단하지 않았고 `LICENSE-NOTES.md`에 확인할 출처만 적었습니다. 키트 코드의 라이선스도 정하지 않았습니다.
- 브라우저에서 SVG를 열어 보는 확인, 접근성(색 구분 외 단서) 검토.
