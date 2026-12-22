# M13 다이어그램 변환 검증 (D4)

## 1. 대상·범위

- 대상: M13 `M13-DevOps_Summary.md` (ko·en). 그림 `m13-sam-workflow.{ko,en}.png`, `m13-template-to-cloud.{ko,en}.png`. 소스 `pipeline/diagrams/src/m13-sam-workflow.py`, `m13-template-to-cloud.py`
- 범위: 바뀐 절만. 9.1절의 ASCII 그림 2개를 PNG로 바꾼 부분. 검사 코드 L8·L9·R9와 기계 검사
- 기준 커밋: HEAD `3c8897d`(builder 보고서 커밋). 변환 커밋 `94ebca1`, ASCII 원본 `84d3b37`. `git diff 84d3b37 94ebca1`은 그림 소스 2개, PNG 4개, ko·en 마크다운 각 +2 −8줄이고 다른 변경은 없습니다
- builder 보고서: `.agents/tasks/builder/20261222-1120-M13-diagrams.md`
- 다시 읽은 출처 수: 8건(모두 tier1, `@aws-docs` MCP)
  - 9.1절 출처 5건: `using-sam-cli-deploy.html`, `sam-cli-command-reference-sam-build.html`, `sam-cli-command-reference-sam-deploy.html`, `sam-cli-command-reference-sam-init.html`, `using-sam-cli-sync.html`
  - 그림 노드를 뒷받침하는 다른 절 출처 3건: `what-is-sam-overview.html`(4.3절, 서버리스 변환·SAM 템플릿이 CloudFormation 템플릿의 확장), `using-cfn-updating-stacks-changesets.html`(9.5절, 변경 세트), `serverless-sam-cli-command-reference.html`(8장, 명령 목록)

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 3)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M13-DevOps_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M13-DevOps_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사 불일치 32건. M16 2.1 표(ko·en, M02~M15)와 README 집계가 facts와 다릅니다. 판단 보류 H1 참고 |
| 이미지 참조 | ko 1581·1585행, en 1586·1590행. alt 있음, 접미사 `.ko.png`/`.en.png` 맞음, 파일 존재(sam-workflow 1769×227, template-to-cloud 1674×461, 두 언어 같은 크기). 폭 2,200px 이하 |
| 게시 PNG와 `out/` PNG | 4개 모두 SHA-1 일치 |
| 박스 문자 잔존 | ko·en 모두 0건 |
| 출처 줄 수 | `84d3b37`과 `94ebca1` 모두 ko 116, en 116. 변환이 출처 줄을 바꾸지 않았습니다 |

## 4. 발견

### L8 대조 (차단 없음)

**m13-sam-workflow** (소스: `init >> build`, `build >> local`, `local >> deploy`)

| 항목 | ASCII 원본(`84d3b37`) | 본문·출처 | 그림 ko / en | 판정 |
|---|---|---|---|---|
| 노드 1 | `sam init` / 초기화 (en init) | 9.1 표 "시작 `sam init` 초기화합니다", `sam init` 문서 "initialize a new serverless application" | sam init 초기화 / sam init Initialize | 일치 |
| 노드 2 | `sam build` / 빌드 | 9.1 표 "구축 `sam build`", `sam build` 문서 | sam build 빌드 / Build | 일치 |
| 노드 3 | `sam local invoke` / 로컬 테스트 | 9.1 표 "테스트 `sam local invoke`" | sam local invoke 로컬 테스트 / Local test | 일치 |
| 노드 4 | `sam deploy --guided` / 배포 | 9.1 표 "배포 `sam deploy`", 그림 뒤 문장의 `sam deploy --guided`, `using-sam-cli-deploy` "When you deploy … for the first time, use the `--guided` option" | sam deploy --guided 배포 / Deploy | 일치 |
| 간선 3개 | 왼→오 3개 | `what-is-sam-overview` "initialize, build, test, and deploy" | 왼→오 3개, 방향 같음 | 일치 |

**m13-template-to-cloud** (소스: `template >> cfn >> change_set >> stack >> cloud`)

| 항목 | ASCII 원본 | 본문·출처 | 그림 ko / en | 판정 |
|---|---|---|---|---|
| AWS SAM 템플릿 | 있음 | 4.3절, `what-is-sam-overview` | CloudFormation 템플릿 아이콘 + "AWS SAM 템플릿" / "AWS SAM template" | 일치(아이콘은 참고 N1) |
| AWS CloudFormation (서버리스 변환) | 있음, 부가 설명 포함 | 4.3절 "배포 중 … CloudFormation이 … 서버리스 변환을 적용", 문서 "During deployment, AWS SAM transforms …" | 같은 문구 / "(serverless transform)" | 일치 |
| 변경 세트 (배포 전 검토) | 있음, 부가 설명 포함 | 9.5절, `using-sam-cli-deploy` "creates an AWS CloudFormation change set and deploys your application to CloudFormation as a stack", 변경 세트 문서 "preview how proposed changes … impact your running resources" | 같은 문구 / "(pre-deploy review)" | 일치 |
| 스택 | 있음 | 9.5절, `using-sam-cli-deploy` 같은 문장 | 스택 / Stack | 일치 |
| AWS 클라우드 | 있음 | `sam deploy` 문서 "deploys an application to the AWS Cloud" | 아이콘 없는 상자 / AWS Cloud | 일치 |
| 간선 4개 | 왼→오 4개 | 위 근거 | 왼→오 4개, 방향 같음 | 일치 |

- ko·en 구조: 두 소스 모두 언어 분기가 없고 라벨은 모두 `layer_box(ko, en)`·`s.node(cls, ko, en)`입니다. PNG 두 언어 모두 노드·간선 수와 배치가 같습니다.
- 본문에 없는 관계: 없습니다.

### R9 대조

- ASCII의 노드·화살표·부가 설명이 모두 그림에 있습니다. en 첫 그림의 둘째 줄은 원본 `init`/`build`/`local test`/`deploy`에서 `Initialize`/`Build`/`Local test`/`Deploy`로 바뀌었지만 뜻은 같고 ko 원본("초기화")과 더 잘 맞습니다.
- 그림 앞 문장("네 단계를 흐름으로 보면 이렇습니다." / "The four steps as a flow:", "…흐름은 다음과 같습니다." / "…the flow from template to real resources is:")은 바로 아래 그림을 가리키므로 맞습니다.
- 그림 뒤 "위 흐름의 뒷부분(…)" 문단(ko 1596, en 1601)은 두 번째 그림을 가리키고, 그 그림이 변경 세트를 명시하므로 문장 내용과 맞습니다. 그림과 문단 사이에 `sam build` 안내 표가 끼어 있는 배치는 변환 전과 같습니다(판단 보류 H3).
- 원래 번호 목록이 없었고 그림에도 번호(①②)가 없어 새 목록이 필요하지 않습니다.

### 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | L8 | `pipeline/diagrams/src/m13-template-to-cloud.py:16` / PNG 첫 노드 | `s.node(CloudformationTemplate, "AWS SAM 템플릿", "AWS SAM template")` | 4.3절 "AWS SAM 템플릿이 AWS CloudFormation 템플릿의 확장", `what-is-sam-overview` "AWS SAM templates are an extension of CloudFormation templates." | builder가 확인을 청한 항목입니다. 라벨이 "AWS SAM 템플릿"이고 출처가 확장 관계를 밝히므로 L8(거짓)로 보지 않습니다. 고치지 않아도 됩니다 |
| 참고 | R9 | `webapp/public/content/M13-DevOps_Summary.md:1574,1577` (en 1579,1582) / `m13-sam-workflow` | 표 "시작 · 구축 · `sam deploy`" ↔ 그림 "초기화 · 빌드 · `sam deploy --guided`" | ASCII 원본(`84d3b37`)도 그림과 같은 표기였습니다. 그림 바로 뒤 문단이 `--guided`를 설명합니다 | 변환이 만든 차이가 아니라서 고치지 않아도 됩니다. 나중에 맞추려면 표의 단계 이름을 그림에 맞추는 편이 그림을 다시 렌더하는 것보다 간단합니다(윤문 단계 판단) |
| 참고 | L9 | `webapp/public/diagrams/m13-template-to-cloud.{ko,en}.png` | 두 줄 라벨(AWS CloudFormation, 변경 세트)이 한 줄 라벨(AWS SAM 템플릿, 스택)보다 약 10px 높게 놓이고, "AWS CloudFormation" 윗변과 아이콘 아랫변 사이가 약 3px | 원본 해상도에서 잘라 3배 확대해 확인(`/tmp/m13v-t2c-*.png`). 겹침·잘림·한글 깨짐은 없습니다 | 키트 기본 배치 결과라 고치지 않아도 됩니다 |

## 5. 검증 불가 · 판단 보류

### 검증 불가

없음.

### 판단 보류

| 항목 | 내용 | 의견 |
|---|---|---|
| H1 `check_consistency.py` 불일치 32건 | M16 2.1 표의 M02~M15 행과 README 집계가 facts와 다릅니다. M13 행은 문서 (40, 26, 10, 2, 2), deprecations (14, 10, 2, 0, 2)입니다 | 이 변환과 관계가 없습니다. 변환 전후 출처 줄 수가 같고(ko·en 116) facts 파일은 바뀌지 않았습니다. M13 차이는 재검증의 deprecations 이동(run-log 35, 18→14)에서 생겼습니다. content-rules 5장이 "재검증 도중에는 README·M16 집계가 일시적으로 어긋날 수 있습니다"라고 하고 M16 재집계(묶음 6)가 아직 안 끝났으므로 이 단위의 차단으로 올리지 않았습니다. 묶음 6에서 0으로 맞춰야 합니다 |
| H2 표시 크기 | `check:render`의 `그림=n(최소 축소 …%)` 값을 받지 못했습니다. `m13-sam-workflow`는 1769×227로 가로로 깁니다 | 원본 해상도에서 글자는 충분히 읽힙니다. 본문 폭에서 축소율이 45% 아래로 나오면 `direction="TB"`나 2×2 배치를 검토할 만합니다. 메인 에이전트의 렌더 결과로 판단합니다 |
| H3 "위 흐름" 문단 위치 | ko 1596 / en 1601의 "위 흐름의 뒷부분" 문단과 두 번째 그림 사이에 `sam build` 안내 표가 있습니다 | 변환 전과 같은 배치라 R9(대체 부작용)가 아닙니다. 읽는 흐름을 다듬고 싶으면 윤문 단계에서 이 문단을 그림 바로 아래로 옮기는 방법이 있습니다 |
| H4 첫 그림의 변환 적합성 | builder 보고서 메모처럼 `m13-sam-workflow`는 서비스가 아니라 CLI 명령 순서입니다 | 스킬의 "배포 단계" 범주에 들고 ASCII 박스 그림이었으므로 변환을 받아들입니다. 그림이 본문에 없는 정보를 더하지 않아 L8 문제는 없습니다 |

## 6. 검증 메모

- 노드·간선 방향은 PNG 화살표와 소스의 `>>`로 대조했습니다(SVG `<title>`은 쓰지 않음).
- 확대본 `/tmp/m13v-*.png`(4개)는 저장소 밖 임시 파일입니다. 이 에이전트는 `.agents/reviews/verify/` 밖을 정리하지 않습니다.
- 앱 빌드·렌더 검사는 지시대로 돌리지 않았습니다.
