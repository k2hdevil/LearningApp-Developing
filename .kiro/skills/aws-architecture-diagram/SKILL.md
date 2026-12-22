---
name: aws-architecture-diagram
description: >-
  Developing on AWS 정리 자료의 아키텍처 그림을 만들고 문서에 넣는다. 본문의 ASCII 다이어그램
  코드 블록(```text 안의 박스·화살표 그림)을 AWS 아이콘 그림으로 바꾸거나, 새 모듈(M17 등)에
  그림을 넣을 때 쓴다. 한국어·영어 라벨을 한 소스에서 만들고(pipeline/diagrams 키트, Python
  diagrams + Graphviz), 렌더한 PNG를 눈으로 확인한 뒤 webapp/public/diagrams 에 게시하고
  마크다운의 코드 블록을 이미지로 교체한다. "다이어그램 변환", "ASCII 그림 바꾸기", "아키텍처
  그림", "AWS 다이어그램" 요청에 쓴다. content-builder 가 만들고 content-verifier 는 그림과 본문을
  대조(L8)할 때 읽는다. 키트 코드(aws_diagram_kit, kit.py)는 고치지 않는다.
---

# AWS 아키텍처 다이어그램

본문의 ASCII 그림을 AWS 아이콘 그림으로 바꾸는 절차입니다. 도구는 `pipeline/diagrams/`에 있는 키트입니다(다른 프로젝트의 `aws-diagram-kit`을 복사해 `src/` 구조로 맞춘 것). 키트의 상세 규칙은 `pipeline/diagrams/docs/style-guide.md`(색·간선·배치·함정)와 `docs/ai-prompt.md`에 있습니다. 작업 전에 style-guide의 3~4장을 읽습니다.

## 철칙

1. **그림은 본문에 없는 사실을 만들지 않습니다.** 상자와 화살표 하나하나가 본문 문장과 그 절의 출처로 뒷받침돼야 합니다. ASCII 그림에 있던 것만 옮기고, 그림을 예쁘게 하려고 서비스나 관계를 더하지 않습니다. 예시 값(CIDR, 이름)은 소스 docstring에 예시라고 적습니다.
2. **서비스 이름은 인용한 AWS 문서의 표기를 따릅니다.** 모듈 본문에서 쓰는 용어와 같게 합니다(`Amazon API Gateway`처럼 본문 표기). 한국어 라벨은 본문의 한국어 용어를 씁니다.
3. **키트 코드는 고치지 않습니다.** `aws_diagram_kit/`, `kit.py`, `render.sh`, `docs/`는 읽기 전용입니다. 작성하는 것은 `pipeline/diagrams/src/<이름>.py` 하나와 그 결과 PNG, 그리고 마크다운입니다. 키트가 그림을 못 그린다고 판단되면 그림을 억지로 맞추지 말고 보고서에 "키트 한계"로 적고 ASCII를 그대로 둡니다.
4. **아이콘 파일을 저장소에 직접 넣지 않습니다.** 아이콘은 `diagrams` 패키지가 제공하는 것을 렌더 때 불러올 뿐입니다. 이용 조건은 `pipeline/diagrams/LICENSE-NOTES.md`에 있고 확인되지 않았습니다. 이 점은 보고서에 한 줄 적습니다.

## 어떤 그림을 바꾸는가

- 바꿈: 서비스·컴포넌트 사이의 흐름과 구조를 보여 주는 ASCII 그림(요청 흐름, 이벤트 소스, 배포 단계, 아키텍처).
- 바꾸지 않음: 표로 충분한 비교, 코드·명령 출력, JSON, 디렉터리 트리, 시간 순서만 있는 단순 목록. 이런 코드 블록은 그림이 아닙니다.
- 찾는 법: `text` 펜스에는 코드·출력도 많으므로 펜스 언어가 아니라 **박스 문자**로 찾습니다.
  ```bash
  grep -n '┌\|└\|▶\|▼\|+--\|-->' webapp/public/content/MNN-*.md
  ```
  후보 중에서 서비스·컴포넌트 사이의 흐름인 것만 그림입니다.

판단이 애매하면 바꾸지 않고 보고서에 사유를 적습니다.

## 절차 (그림 하나)

각 단계는 저장소 루트에서 실행합니다. 키트는 `python3 pipeline/diagrams/kit.py …`로 부릅니다(`render.sh`와 같습니다. 스킬의 명령은 모두 `kit.py`를 씁니다).

1. **원본 읽기.** ASCII 블록과 그 앞뒤 문단, 해당 절의 출처 줄을 읽고 노드와 간선 목록을 만듭니다. 각 항목 옆에 근거 문장(또는 출처)을 한 줄씩 적어 둡니다(작업 사본 `_workspace/`에 둡니다).
2. **소스 쓰기.** `python3 pipeline/diagrams/kit.py new m09-lambda-invoke`로 `src/m09-lambda-invoke.py`를 만듭니다. 이름은 `m<모듈 두 자리>-<소문자-하이픈>`입니다. 라벨은 모두 `bi("한국어", "English")`이고, 한 언어만 주면 점검이 실패합니다.
   - 노드 20개 이하, 노드 라벨은 언어당 2줄 이하, 간선 라벨은 짧게(`① tcp 8080`처럼 원 숫자와 짧은 동작). 설명은 본문 번호 목록에 둡니다.
   - 예제는 `pipeline/diagrams/examples/`에 있습니다(VPC 3계층, 요청 흐름, OIDC 연합).
   - **아이콘 클래스는 `pipeline/diagrams/docs/icon-classes.md`에서 고릅니다.** 같은 서비스에 클래스가 여럿일 수 있습니다. 예를 들어 `SimpleStorageServiceS3Object`는 속이 빈 고리로 그려져 의미가 전달되지 않습니다. 렌더한 PNG에서 아이콘이 비어 보이거나 다른 서비스처럼 보이면 다른 클래스를 고릅니다.
   - **PNG 폭은 2,200px 이하**로 맞춥니다. 본문 폭에서 줄어 보이므로 폭이 3,000px이 넘으면 글자가 너무 작아집니다(D1 M02 그림은 3,055px라 표시 33%였습니다). 넘으면 `direction`을 `TB`로 바꾸거나 노드를 줄이거나 그림을 둘로 나눕니다. `check:render` 출력의 `최소 축소`가 45% 아래이면 줄이는 것을 보고서에 적습니다.
   - 상자 안 동작 설명은 노드 둘째 줄로 넣습니다. 영어가 길어 그림이 넓어지니 두 언어 모두 확인합니다.
3. **점검과 렌더.**
   ```bash
   python3 pipeline/diagrams/kit.py check m09-lambda-invoke
   python3 pipeline/diagrams/kit.py render m09-lambda-invoke --mode all
   ```
   실패하면 그림 소스를 고치고 다시 돌립니다. 종료 코드 2(도구 없음)면 작업을 멈추고 보고서에 "환경 문제"로 적습니다.
4. **눈으로 확인.** `out/m09-lambda-invoke.ko.png`와 `.en.png`를 이미지로 열어 봅니다(`read` 도구가 PNG를 보여 줍니다). 확인 항목: ① 노드·라벨 겹침 ② 그룹 박스 잘림 ③ 한글 깨짐(□) ④ 아이콘이 의미에 맞는지 ⑤ 간선 라벨이 선·그룹 경계에 닿지 않는지 ⑥ 간선이 다른 상자·라벨을 가로지르지 않는지 ⑦ **ASCII 원본의 노드·화살표가 모두 있고 방향이 같은지**. 두 언어 모두 확인합니다(영어가 더 길어 한쪽만 깨질 수 있습니다). 고치고 다시 렌더하는 것은 3회까지입니다.
5. **게시.** `python3 pipeline/diagrams/publish.py m09-lambda-invoke`가 `out/…ko.png`, `…en.png`를 `webapp/public/diagrams/`로 복사합니다.
6. **마크다운 교체.** ko·en 모두 같은 작업에서 합니다.
   - ASCII 코드 블록을 지우고 같은 자리에 이미지를 둡니다.
     ```markdown
     ![Lambda 함수가 이벤트 소스에서 호출되는 흐름](/diagrams/m09-lambda-invoke.ko.png)
     ```
     영어 문서는 `![How a Lambda function is invoked from an event source](/diagrams/m09-lambda-invoke.en.png)`.
   - 설명(alt)은 그림이 보여 주는 흐름을 한 문장으로 씁니다. 캡션으로도 보이므로 "그림", "다이어그램" 같은 단어로 시작하지 않습니다.
   - 그림 앞뒤의 번호 목록·설명은 그대로 둡니다(그림의 ①②③와 대응). 원래 번호 목록이 없었다면 그림의 번호(①②③)와 같은 번호로 **목록을 새로 만들고**, 라벨에 있던 정보를 거기에 옮깁니다. 본문에 없던 내용을 더하지 않고 ASCII 그림의 정보만 옮깁니다. 본문이 "위 그림"이라고 가리키면 그대로 맞는지 봅니다.
   - 같은 그림을 ko·en이 같은 순서로 씁니다(`check_parity.py`가 이름과 순서를 비교).
7. **검사.** `python3 pipeline/validate.py MNN-<이름>`(그림 파일 존재, alt, 언어 접미사, ko·en 그림 대응 포함)을 통과시킵니다.
8. **커밋.** `pipeline/diagrams/src/<이름>.py`, `webapp/public/diagrams/<이름>.ko.png`, `.en.png`, 그 모듈의 ko·en 마크다운을 한 커밋으로(`docs(content): Replace ASCII diagrams in MNN with AWS diagrams`). 같은 모듈의 그림은 한 커밋에 모읍니다. `out/`은 git에 넣지 않습니다.

## 병렬 실행일 때

- 그림 이름에 모듈 번호가 들어가므로 파일이 겹치지 않습니다.
- 렌더(`kit.py render`)는 서로 독립이라 병렬로 돌려도 됩니다. `out/RENDER.txt`는 공유 기록이라 마지막 실행이 덮어씁니다. 모듈별 확인에는 쓰지 말고 `kit.py list`와 PNG 크기로 확인합니다.
- 한 모듈에 그림이 여러 개면 그림마다 이름을 다르게 하고(`m09-lambda-invoke`, `m09-event-source`), 마크다운은 정규식이 아니라 **블록 단위**로 하나씩 바꿉니다. 바꾸기 전에 대상 블록이 한 번만 나오는지 확인합니다.
- `npm run build`, `npm run check:render`는 돌리지 않습니다(메인 에이전트가 묶음마다 한 번 돌립니다).

## 보고서에 반드시 적을 것

- **변환 직전 커밋**: 변환 전 ASCII가 있던 마지막 커밋 해시(`git rev-parse --short HEAD`를 작업 시작 때 기록). verifier는 R9 대조에 이 커밋을 씁니다.
- 바꾼 그림 목록(이름, 절, 노드·간선 수), 바꾸지 않은 후보와 사유, 키트 한계, 아이콘 이용 조건 미확인 한 줄.

## 검증(content-verifier)

그림을 바꾼 모듈은 거짓 탐지에 L8을 더합니다.

| 코드 | 찾는 것 | 확인 방법 |
|---|---|---|
| L8 | 그림이 본문과 다름 | ko·en PNG를 열어 상자·화살표마다 본문 문장과 대조합니다. 본문에 없는 관계, 빠진 관계, 반대 방향의 화살표, ko와 en 그림의 구조 차이, 본문 용어와 다른 서비스 이름 |
| L9 | 그림 품질 | 겹침, 잘림, 한글 깨짐, 라벨이 선에 닿음. 두 언어 모두 봅니다 |
| R9 | 그림 대체의 부작용 | ASCII에 있던 정보가 그림에서 빠졌는지(ASCII 원본은 `git show <이전 커밋>:<파일>`로 봅니다), 본문의 "위 그림"·번호 참조가 맞는지 |

L8은 거짓과 같은 급이라 `차단`, L9·R9는 보통 `권고`입니다.

검증 요령(시범에서 나온 것):
- `read`는 PNG를 통째로 줄여 보여 주므로 라벨과 선이 가까운 곳은 잘라서 확대해 봅니다. 예: `sips -c 300 600 --cropOffset 150 800 <png> --out /tmp/crop.png`(macOS) 또는 PIL `Image.open(p).crop((x0,y0,x1,y1)).resize(...)`. 확대본은 `/tmp`에 두고 끝나면 지웁니다.
- 노드·간선 방향은 PNG의 화살표와 **소스 코드의 `>>`/`<<`** 로 대조합니다. SVG `<title>`은 `<<`로 그린 간선의 방향이 반대로 읽히므로 근거로 쓰지 않습니다. SVG 텍스트를 읽으려면 게시 PNG와 `out/` PNG의 해시가 같은지 먼저 봅니다(`out/`은 git에 없습니다).
- 소스에 언어별 분기(`if mode`/`if lang`)가 없고 모든 라벨이 `bi()`면 ko·en의 구조는 같습니다. 이때는 라벨 길이 때문에 한쪽만 깨졌는지만 확인합니다.
- 표시 크기에서 글자가 읽히는지는 `check:render` 출력의 `그림=n(최소 축소 …%)`를 인용합니다(메인 에이전트가 돌린 결과를 부르는 쪽이 프롬프트에 적어 줍니다). 값이 없으면 판단 보류로 둡니다.
