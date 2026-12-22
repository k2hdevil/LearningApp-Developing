# aws-diagram-kit

Python `diagrams`와 Graphviz로 AWS 아키텍처 그림을 코드로 그리는 시작 키트입니다.
모든 라벨에 한국어와 영어를 함께 붙이고, 같은 소스에서 `both`(한·영), `ko`, `en` 3가지 PNG를 만듭니다.
폴더째 복사해 다른 프로젝트에서 쓸 수 있습니다(패키지 설치 없음).

![VPC 3계층 예제](docs/img/ex-vpc-three-tier.png)

## 들어 있는 것

```
aws-diagram-kit/
  render.sh               kit.py를 부르는 얇은 래퍼 (bash)
  kit.py                  CLI 본체 진입점 (Python, 표준 라이브러리만)
  aws_diagram_kit/        config.py(버전·기본값 한 곳), style.py, labels.py, fonts.py, embed_svg.py, cli.py, templates/
  diagrams/               그림 스크립트. ex-*.py 3개가 예제
  out/                    렌더 결과(PNG·SVG·RENDER.txt, git 제외)
  docs/                   style-guide.md, ai-prompt.md, build-report.md, img/
  LICENSE-NOTES.md        아이콘 사용 조건 확인 안내
```

## 설치

필요한 것은 세 가지입니다.

1. **uv**: https://docs.astral.sh/uv/getting-started/installation/ (그림 스크립트를 `diagrams==0.25.1`과 함께 실행)
2. **Graphviz 15.x**: macOS `brew install graphviz`, Debian·Ubuntu·WSL `sudo apt install graphviz`. `dot -V`로 15.x인지 확인합니다.
3. **한글·영문 폰트**: macOS는 기본 포함(Apple SD Gothic Neo). Linux·WSL은 `sudo apt install fonts-noto-cjk fontconfig` 또는 `fonts-nanum`. Windows는 맑은 고딕.
   직접 지정하려면 `AWS_DIAGRAM_FONT="Noto Sans CJK KR"`.

uv를 쓰지 않으려면 `python3 -m venv .venv && .venv/bin/pip install diagrams==0.25.1` 후
`AWS_DIAGRAM_PYTHON=$PWD/.venv/bin/python ./render.sh render`로 그 인터프리터를 지정합니다(버전은 `aws_diagram_kit/config.py`와 맞춥니다).

확인: `./render.sh check` (도구, 폰트, 라벨 한·영 누락 점검). 도구가 없으면 종료 코드 2로 멈추고 설치 방법을 알려 줍니다.

## 빠른 시작

```bash
./render.sh check                      # 환경과 라벨 점검
./render.sh render --mode all          # 예제 3개를 3가지 모드로 렌더 (out/에 PNG 9개 + SVG 9개)
./render.sh list                       # 그림 목록과 렌더 상태
```

## 새 그림 만들기

```bash
./render.sh new my-flow                # diagrams/my-flow.py 생성 (템플릿)
$EDITOR diagrams/my-flow.py
./render.sh check my-flow
./render.sh render my-flow --mode all
```

그림 스크립트는 이렇게 씁니다. 라벨은 모두 `bi(한국어, 영어)`입니다.

```python
from diagrams.aws.compute import EC2Instance
from aws_diagram_kit import style as s
from aws_diagram_kit.labels import bi

with s.diagram(direction="LR"):                       # 출력 이름은 스크립트 파일 이름
    with s.aws_cloud():
        with s.vpc(bi("VPC", "VPC"), cidr="10.0.0.0/16"):
            with s.private_subnet(bi("프라이빗 서브넷", "Private subnet"), cidr="10.0.1.0/24"):
                app = s.node(EC2Instance, "애플리케이션 서버", "Application server")
```

헬퍼: 그룹 `aws_cloud region vpc az public_subnet private_subnet security_group eks_cluster k8s_namespace onprem generic_group group`, 노드 `node layer_box`,
간선 `request`(실선) `async_flow`(점선) `blocked`(빨간 점선, 기본 라벨 `차단 / Blocked`) `invisible`(배치 고정).
색·배치 규칙과 함정은 [docs/style-guide.md](docs/style-guide.md), AI 도구에게 맡길 때 붙이는 지침은 [docs/ai-prompt.md](docs/ai-prompt.md)에 있습니다.

## 라벨 모드와 출력 파일 이름

| 모드 | 내용 | 출력 파일 |
|---|---|---|
| `both` (기본) | 한국어 위, 영어 아래(작은 회색 글자). 두 값이 같으면(VPC 등) 한 번만 | `name.png`, `name.svg` |
| `ko` | 한국어만 | `name.ko.png`, `name.ko.svg` |
| `en` | 영어만 | `name.en.png`, `name.en.svg` |

모드 선택: `render --mode both|ko|en|all` 또는 환경 변수 `AWS_DIAGRAM_LABEL_MODE`. 기본값은 `aws_diagram_kit/config.py`의 `DEFAULT_MODE`.
`bi()`에 한 언어만 주면 렌더 중 경고가 나오고 `check`가 실패(종료 코드 1)합니다. `out/RENDER.txt`에 파일 이름, 모드, 크기, 렌더 시각, 도구 버전이 기록됩니다.

종료 코드: 0 성공 / 1 개별 렌더·후처리·점검 실패(나머지는 계속) / 2 도구 없음·사용법 오류.
`./render.sh clean`은 `out/`의 생성 파일을 지웁니다.

## 다른 프로젝트에 쓰기

1. 이 폴더를 프로젝트 안으로 복사합니다(`.git`은 제외).
2. `diagrams/ex-*.py`를 지우거나 그대로 두고 `./render.sh new <이름>`으로 시작합니다.
3. 도구 버전은 `aws_diagram_kit/config.py` 한 곳에서만 바꿉니다.
4. 외부에 배포하는 그림은 [LICENSE-NOTES.md](LICENSE-NOTES.md)의 출처에서 아이콘 사용 조건을 먼저 확인합니다.

CLI를 쉘이 아니라 Python(`kit.py`)으로 구현한 이유: 쉘 스크립트는 macOS(BSD)와 Linux(GNU)의 명령 차이를 맞춰야 하고 Windows에서는 WSL이 필요합니다.
Python 표준 라이브러리만 쓰면 같은 코드가 어디서나 돌아 `render.sh`는 `python3 kit.py`를 부르는 래퍼로 충분합니다. `python3 -m aws_diagram_kit`도 같은 동작입니다.

---

## English summary

A starter kit for drawing AWS architecture diagrams as code (Python `diagrams` + Graphviz) with **Korean and English labels on every element**.
Every label is built with `bi(ko, en)`. The same source renders three variants: `both` (Korean on top, English below in small gray text), `ko`, `en`
(files `name.png`, `name.ko.png`, `name.en.png`). Copy the folder into any project; no package install is needed.

- Requirements: `uv` (or your own venv with `diagrams==0.25.1`), Graphviz 15.x, and a font with Korean and Latin glyphs (auto-detected; override with `AWS_DIAGRAM_FONT`).
- Commands: `./render.sh new <name> | render [names] [--mode both|ko|en|all] | list | check | clean`. Exit codes: 0 ok, 1 per-item failure, 2 missing tool or usage error.
- `check` verifies tools and fonts and fails when a label has only one language.
- Three examples live in `diagrams/ex-*.py` (VPC three-tier, request flow with a blocked path, OIDC federation). All names and CIDRs are examples.
- Only verified on macOS so far (see `docs/build-report.md`). The kit does not bundle AWS icons or judge their license terms; see `LICENSE-NOTES.md`.
