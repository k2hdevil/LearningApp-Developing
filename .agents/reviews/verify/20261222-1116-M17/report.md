# M17 검증 보고 (AI-DLC, 신규 모듈, 전체)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M17-AIDLC_Summary.md`(ko), `webapp/public/content/en/M17-AIDLC_Summary.md`(en), `pipeline/facts/citations/M17.json`(13건), `webapp/src/data/navigationTree.js`의 M17 항목, `README.md` 모듈 표 M17 행 |
| 범위 | `전체` (신규 모듈이라 두 로케일 전체) |
| 기준 커밋 | 대상 커밋 `af728b0`. 검증 시점 HEAD `84d3b37`(M15 커밋 하나가 더해졌고 M17 파일은 `af728b0` 이후 바뀌지 않음, `git diff --stat af728b0..HEAD`로 확인) |
| builder 보고서 | `.agents/tasks/builder/20261222-1300-M17-new-module.md` (읽었고, 주장은 아래에서 직접 확인) |
| 다시 읽은 출처 | 본문이 인용한 고유 URL **13개 전부**. 저장소 11개(`blob/v2.12.0/…` 10개, `releases/tag/v2.12.0`)와 AWS 블로그 2개는 `web_fetch`, AWS 개요 백서 Kiro 절은 aws-docs MCP `read_sections`. 덧붙여 `releases/latest`(여전히 2.12.0으로 감)와 저장소 첫 페이지(main)의 하네스 표를 확인함 |
| 문서 분량 | ko 531줄, en 531줄 |
| 모듈 범위(R 판정 기준) | AI-DLC 방법론의 정의, 단계·스테이지·승인 게이트, 워크플로 프로필, 에이전트, 설치와 하네스별 사용(특히 Kiro), AWS 인프라·운영과 맞닿는 스테이지, 주의점. 교재에 대응 모듈이 없는 신규 모듈이며(content-rules 7-1), 원본 덱과 1단계 초안이 없으므로 R4의 "원문" 기준은 건너뛰고 citations만 기준으로 봄 |

## 2. 판정

**PASS** (차단 0 · 권고 10 · 참고 13)

## 3. 기계 검사

| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M17-AIDLC_Summary` | ko 통과, en 통과 (링크 포함). `2개 대상 검사 완료 · 통과 2 · 실패 0` |
| `python3 pipeline/check_parity.py M17-AIDLC_Summary` | `일치` (`1개 모듈 · 일치 1 · 불일치 0`) |
| `python3 pipeline/check_consistency.py` | `불일치 28건`. 전부 M16 2.1 표(M02~M13)와 README 수치(근거 742/898, 변경 344/274, 출처 1,414/1726, 로케일별 707/869·857)로, 재검증 진행 중 생긴 기존 불일치. M17 행은 없음. 지시에 따라 `참고`로만 둠 |

추가로 직접 본 것:
- ko·en 숫자 대조(앵커 제외): 차이는 날짜 표기(`12월`↔`December`)와 숫자·단어 표기(`3개`↔`three`, `7개`↔`seven`)뿐. 사실 불일치(L6) 없음.
- 출처 줄 수: ko 47, en 47.
- 본문(N장·표기 설명 밖)에 교재 대조 문구 없음(R6). 날짜 없는 "최근/최신/새로운/예정" 없음(L5). en 본문 em dash는 출처 줄 밖에 없음.

## 4. 발견

### 권고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L7 | ko 473·476 / en 473·476 | "이 검사를 낮추는 설정(`AIDLC_SKIP_HUMAN_PRESENCE_GUARD=1`)이 있고, 켜져 있는 동안 AI-DLC가 알려 줍니다", "건너뛴 스테이지에는 게이트도 없습니다" | 두 사실은 `04-phases-and-stages.md`(v2.12.0) "Which stops you always get" 절에만 있음("only AIDLC_SKIP_HUMAN_PRESENCE_GUARD=1 does… AI-DLC tells you while it is off", "a stage it skips has no gate"). 8장 출처 목록(README·Kiro·Interaction Modes·Workflow Profiles·릴리스)에는 이 문서가 없고, Kiro 가이드 전체에도 `AIDLC_SKIP_HUMAN_PRESENCE_GUARD`가 없음. citations `aidlc-phases`·`aidlc-interaction-modes`의 `claim`에도 없음 | 8장 출처에 `Phases and Stages (v2.12.0)`를 ko·en 함께 더하고, `aidlc-phases` `claim`에 두 사실을 한 줄로 보탠다. 사실 자체는 맞으므로 문장은 그대로 둔다 |
| 권고 | L1 | ko 378 / en 378 | `Kiro CLI (V2) 2.6 이상 \| aidlc config --harness kiro-v2 \| kiro-cli --v2` | README(v2.12.0) 하네스 표: "kiro-cli --v2 (Kiro CLI 2.21.4 or later; for an older one, see Kiro CLI (V2) prerequisites)". main 브랜치 README도 같음 | "열기" 칸을 "`kiro-cli --v2`(Kiro CLI 2.21.4 이상. 그보다 오래된 버전은 저장소의 Kiro CLI (V2) 가이드 참조)"로 고친다. 2.6~2.21.3 사용자가 `--v2`를 그대로 따라 하게 되는 누락이라 권고로 둠 |
| 권고 | L3 | ko 436 / en 436 | "수동 복사 \| 네이티브 `aidlc`를 설치할 수 없을 때만 씁니다" | README(v2.12.0) Quick Start: "Prefer to manage the project files yourself, or cannot install a native executable? The manual-copy path…" | "프로젝트 파일을 직접 관리하고 싶거나 네이티브 실행 파일을 설치할 수 없을 때 씁니다"로 조건을 문서대로 넓힌다 |
| 권고 | L3 | ko 231 / en 231 | "블로그는 이 설계를 '하드와이어된 고정 워크플로를 피한다'는 원칙으로 설명합니다" | Open-Sourcing 블로그는 AI-DLC Method Definition Paper의 원칙 10("No Hard-Wired, Opinionated SDLC Workflows")을 설명하며, 워크플로 프로필은 언급하지 않음. 원칙 10의 인용문은 오히려 "경로별로 정해진 워크플로를 처방하지 않고 AI가 계획을 추천한다"고 함 | "이 설계를"을 빼고 "블로그는 AI-DLC가 고정 워크플로를 두지 않는다는 원칙(원칙 10)을 설명하며 … 예를 듭니다"처럼 원칙만 블로그에 귀속한다. 프로필이 그 원칙의 구현이라는 연결은 문서에 없으므로 단정하지 않는다 |
| 권고 | L2(판단 보류, 아래 6절) | ko 446 / en 446 | "AI-DLC는 AWS 서비스 전용 방법론이 아닙니다." | 7장 출처(Phases·Profiles·Agents)에 이 문장의 직접 근거가 없음. README의 "The methodology itself is provider-independent"는 모델 공급자에 대한 말이라 같은 뜻이 아님 | 문장을 지우고 "저장소가 정의한 스테이지 중 AWS 인프라와 운영을 직접 다루는 것은 다음과 같습니다"로 시작한다. 7-1의 "출처를 달 수 없는 문장은 쓰지 않는다"에 맞추기 위함 |
| 권고 | R2 | ko 406~410 / en 406~410 | "### 6.1 Kiro란 … IDE, CLI, 자율 웹 에이전트로 제공됩니다." | 같은 백서 문장을 M03 `6.5 Kiro: 스펙 기반 개발을 통한 AI 기반 IDE`(M03:873~885)가 이미 자세히 설명함 | 6.1을 한 문장과 상호 참조("Kiro가 무엇인지는 모듈 3의 6.5절을 보세요")로 줄인다. H3 제목을 지우면 9.4 표 링크에는 영향 없음(6장 링크만 씀) |
| 권고 | R3 | ko 450~457, 388·486, 422·475, 347·427·484, 417·472 / en 같은 줄 | 7장 표의 "담당·문서가 적은 산출물" 열, 5.5의 Bedrock 실패 조치, 6.2·6.3과 8장의 모델·폴더 신뢰·PATH 안내 | 7장 표 8행의 주도 에이전트·산출물이 2.2·2.3 표와 같은 내용을 되풀이함. "Amazon Bedrock 접근 실패" 조치가 5.5와 8장 문제 해결 표에 두 번, 폴더 신뢰 경고가 6.3과 8장에 두 번, Windows PATH 재시작이 5.2·6.3·8장에 세 번 나옴 | 7장 표는 "스테이지 / 지원 에이전트 / 이 자료의 관련 모듈"만 남기고 산출물은 2.3절 참조로 바꾼다. 5.5의 Bedrock 문장은 지우고 8장 표에만 둔다. 8장의 "폴더를 신뢰하면 훅이 실행됩니다" 행은 6.3절 참조 한 줄로 줄인다 |
| 권고 | R8 | ko 434 / en 434 | "하네스 이름 \| 2.11.3 이하와 2.11.4 프리뷰(2026-11-04, 2026-11-05)는 두 Kiro 이름을 반대로 읽습니다 …" | README·Kiro 가이드(v2.12.0)에 있는 사실이지만, 이 문서는 v2.12.0 기준이라 옛 릴리스의 이름 규칙은 수강생에게 쓰일 일이 드묾 | 한 문장으로 줄인다: "2.11.3 이하 릴리스는 `--harness kiro-ide`를 씁니다. `kiro-ide`는 v2.12.0에서도 Kiro를 가리킵니다." 날짜·프리뷰 이름은 뺀다 |
| 권고 | R7 | ko 531 / en 531 | "수고하셨습니다." / "Well done." | M15(과정 마무리)의 맺음말과 같은 문장. M17은 과정 마무리 모듈이 아니고 정보도 없음 | ko·en에서 함께 지운다(앞의 `---`도 함께) |
| 권고 | C7 | ko 451·456 / en 451·456 | "3.4 Infrastructure Design … 인프라 명세, IaC 설계 \| —", "4.5 Incident Response … \| —" | 모듈 13의 `3. 코드형 인프라와 배포 도구`(M13:241~)가 IaC를 다루는데 3.4 행은 관련 모듈이 비어 있음. 4.1·4.2 행은 모듈 13을 가리켜 기준이 고르지 않음 | 3.4 행에 "모듈 13"을 넣고, 관련 모듈 칸을 링크 없이 둘 거면 열 머리글 아래 설명 문장에 "관련 모듈은 이 자료가 붙인 안내"를 그대로 유지한다(이미 있음). 열 자체는 유지 의견(아래 7절) |

### 참고

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | C6 | ko 1 / en 1, `navigationTree.js` 236~237, README 63 | H1 `… (AI-DLC) 🆕`, 내비게이션 제목에는 🆕 없음, README 행에는 🆕 | content-rules 7-1과 위임 규칙의 "M17 파일 이름·제목" 행이 제목에 🆕를 요구함. M16은 H1에 🆕가 없고 README에만 있음(M16:1, README:62) | 사용자 판단 표 1·2번 |
| 참고 | L1 | ko 381 / en 381 | "opencode 1.18.29 이상" | README 하네스 표: "opencode >= 1.18.29 / OpenCode 2" | 필요하면 "/ OpenCode 2"를 덧붙인다 |
| 참고 | L3 | ko 176 / en 176 | "서로 의존하지 않는 Unit을 한 묶음으로 병렬로" | Phases(v2.12.0) "Units whose dependencies are done build together in one batch" | "의존 대상이 끝난 Unit을 한 묶음으로"가 문서에 더 가깝다. 지금 문장도 틀리지는 않음 |
| 참고 | L3 | ko 193 / en 193 | "그래도 계획 승인(Plan Approval), 검증 명령 선택, 모든 실패는 사람에게 남습니다" | Phases: "You still get Plan Approval (unless plan approval is off for the work), an enabled summary confirmation, the verification command choice, skeleton approval, and every failure." | 빠진 항목(스켈레톤 승인, 켜진 요약 확인)을 더하거나 "예를 들어"로 시작한다 |
| 참고 | L3 | ko 310 / en 310 | "Construction의 설계·구현 스테이지는 NOT-READY일 때 기본 두 번까지 고쳐서 다시 검토합니다" | Agents(v2.12.0): 프로필이 상한을 둠("bugfix, poc, classic, and workshop cap every stage to advisory; express caps reviews to none") | "프로필이 상한을 낮추지 않으면"을 덧붙일 수 있음 |
| 참고 | L3 | ko 285 / en 285 | "에이전트 경계마다 정보가 새기 때문입니다" | Agents: "Every agent boundary is a potential information loss point" | "샐 수 있기 때문입니다"(en "can leak"은 이미 가능형)로 ko를 en에 맞춘다 |
| 참고 | L3 | ko 63 / en 63 | "팀이 기술 결정과 아키텍처 선택을 그 자리에서 정리해 주는 의식" / "settles technical decisions" | 블로그: "the team provides clarification on technical decisions and architectural choices in real time" | "실시간으로 명확히 해 주는"/"clarifies … in real time"이 원문에 가깝다 |
| 참고 | L4 | ko 101 / en 101 | "블로그가 소개한 구현은 Amazon Q Developer 규칙(Rules)과 Kiro 스티어링(Steering) 파일입니다" | `deprecations/M03.yaml` `amazon-q-developer-ide-plugins`(state `discouraged`, 2027-04-30 지원 중단, M03 6.4). 이 문장은 블로그의 과거 구현 소개라 주 경로 안내는 아님 | 필요하면 "(Amazon Q Developer IDE 플러그인 지원 일정은 모듈 3의 6.4절)"을 덧붙인다 |
| 참고 | 형식 | ko 260·365 / en 260·365 | ```` ```bash ```` + "# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)" | `CodeBlockWrapper` 등록 언어에는 `text`가 없지만 M02:299·347, M04:393이 ```` ```text ````를 쓰고 게이트를 통과함. 지금 형태는 복사 버튼이 주석 줄까지 채팅에 붙여 넣게 함. 내용 왜곡은 없음 | 채팅 입력 블록은 `text`로 두고 주석 대신 블록 앞 문장으로 안내하는 방법도 있음(사용자 판단 표 5번) |
| 참고 | L7 | ko 25 / en 25, citations `_note`·`aidlc-release-2-12-0.section` | "v2.12.0(2026년 12월 9일 공개)" | 날짜를 `api.github.com`의 `published_at`으로 확인했다고 적음. `api.github.com`은 허용 목록 밖(github.com `path_prefix`와 다른 호스트). 릴리스 페이지 본문 "Promoted from v2.11.6-preview.20261209.1"이 같은 날짜를 뒷받침함 | `section`에 릴리스 페이지의 프리뷰 태그 날짜를 근거로 적어 두면 허용 도메인 안에서 닫힌다 |
| 참고 | 저작권 | en 123·386·408·422·434 등 | en 2.1 검증 게이트 설명, 5.5 공급자 설명, 6.1 Kiro 정의, 6.4 하네스 이름 행 | README·가이드 문장과 거의 같은 영어 문장이 여러 곳 있음(ko는 번역·재구성). 저장소 LICENSE는 MIT-0(`source-domains.yaml` 메모, 2026-12-22 확인)이라 표기 없이도 복사가 허용되고 출처도 달려 있음. 백서 Kiro 문장은 한 문장 인용 | 조치 필요 없음. en 윤문(`no-ai-slop`) 때 자기 문장으로 바꾸면 더 좋다 |
| 참고 | C2 | (집계) | `check_consistency.py` 불일치 28건 | 위 3절 | M16 재집계(묶음 6)에서 처리. M17은 deprecations가 없고 citations 13건이 README "898건"에 이미 들어 있음 |
| 참고 | C8 | ko 26 / en 26 | "그래서 H2 장마다 출처를 달고" | `## Developing on AWS`와 `## 9. 교재 대비 변경 사항`에는 출처 줄이 없음(둘 다 사실 서술이 없는 장이라 문제 없음) | "사실을 담은 H2 장마다"로 좁히면 문서 안 모순이 없어진다 |

## 5. 확인을 바란 항목에 대한 결과 (builder 보고서 8절)

| 항목 | 결과 |
|---|---|
| 2.3 Construction 기본 실행 방식, 스켈레톤 | 문서와 맞음. 스켈레톤 검사가 실패해도 Guard Policy가 strict가 아니면 승인할 수 있다는 점은 본문이 "검사를 돌린 뒤 승인"이라고만 써서 틀리지 않음 |
| 4.3 리뷰어 | 맞음(Advisory 한 번, Adversarial 기본 2회, 리뷰어는 고치지 않고 사람이 최종 결정). 프로필 상한은 참고로 둠 |
| 8장 `AIDLC_UNATTENDED`, `AIDLC_SKIP_HUMAN_PRESENCE_GUARD`, 팀 버전 | `AIDLC_UNATTENDED`는 Interaction Modes와 맞음. `AIDLC_SKIP_…`는 사실은 맞지만 8장 출처에 없는 Phases 문서에서 옴(권고 L7). 팀 버전 요건은 릴리스 노트 "Teams:" 문단과 맞음 |
| 1.4 블로그 구현과 v2.12.0 병기 | 두 사실을 따로 적고 관계를 단정하지 않음. 문제 없음 |
| 5.1 최소 버전, 5.4 표 | 5.1은 Getting Started 표와 맞음. 5.4는 Kiro CLI (V2) `--v2`의 2.21.4 조건 누락(권고), OpenCode 2 누락(참고) |
| H1 아래 출처 줄 | `validate.py` 6번 검사는 첫 H2 앞을 "(문서 서두)" 섹션으로 보고, 인용문 밖의 🆕가 있으면 그 구간에 출처를 요구함(validate.py:395~420). H1과 `## Developing on AWS` 사이가 출처를 둘 수 있는 유일한 자리라 지금 배치가 게이트와 맞음. 의견은 7절 1번 |
| 7장 마지막 열 | 저장소에 없는 대응임을 장 첫 문단에서 밝혔고 열 이름도 "이 자료의 관련 모듈"이라 적절함. 3.4 행 기준만 고르지 않음(권고 C7) |
| 설치 명령 형태 | Kiro 가이드(v2.12.0) "Native channel (recommended)" 블록과 줄 단위로 같음(`tmp="$(mktemp -d)"` … `rm -rf "$tmp"`). README 한 줄 형태가 있다는 설명도 맞음. Windows 명령은 README 형태(`irm … \| iex`)이고 Kiro 가이드는 내려받아 `Set-ExecutionPolicy -Scope Process …` 뒤 실행하는 형태를 보임. 출처가 README라 틀리지 않음 |
| 코드 태그 `bash` 통일 | 내용 왜곡 없음. 슬래시 명령 블록은 주석으로 셸 명령이 아님을 밝힘. `text` 대안은 참고 |
| 릴리스 태그와 main 차이 | `releases/latest`가 2.12.0을 가리키고, main README 하네스 표가 태그본과 같음을 확인. 차이 없음 |

## 6. 검증 불가 · 판단 보류

**검증 불가**: 없음. 인용 URL 13개를 모두 다시 읽었습니다. Kiro 가이드(90,131바이트)는 이번에 전체를 받아 본문 대조에 필요한 곳과 `AIDLC_SKIP_HUMAN_PRESENCE_GUARD`·`AIDLC_UNATTENDED` 검색에 썼고, builder가 읽지 않았다고 9.5에 적은 뒷부분(Kiro CLI (V2) 절, 문제 해결)의 내용은 본문에 쓰이지 않았으므로 대조 대상이 아닙니다.

**판단 보류**

| 항목 | 이유 |
|---|---|
| ko·en 446 "AI-DLC는 AWS 서비스 전용 방법론이 아닙니다"를 차단(L2)으로 올리지 않음 | 직접 근거는 없지만, 7장이 인용한 Workflow Profiles에 `terraform validate`가, README에 AWS 밖 하네스 목록이 있어 틀린 문장이라고 보기 어렵습니다. 7-1의 엄격 기준으로는 지우는 편이 맞아 권고로 둡니다 |
| 8장 `AIDLC_SKIP_…`·"건너뛴 스테이지 게이트 없음"을 L2가 아닌 L7로 둠 | 사실은 이 모듈이 다른 장에서 이미 인용하는 Phases 문서(citations `aidlc-phases`)에 있습니다. 근거 없는 단정이 아니라 출처 귀속 누락이라 판단했습니다 |

## 7. 사용자 판단이 필요한 항목 (의견 포함)

| # | 항목 | 선택지 | verifier 의견 |
|---|---|---|---|
| 1 | H1의 🆕와 H1 바로 아래 출처 두 줄 | (a) 지금대로 둔다 (b) builder 대안: H1에서 🆕를 빼고 README·내비게이션에만 둔다(M16 방식) (c) 게이트 6번이 H1 줄의 🆕를 서두 판정에서 빼도록 고친다 | **(a)**. content-rules 7-1과 위임 규칙 "M17 파일 이름·제목" 행이 제목에 🆕를 붙이라고 정했으므로 (b)는 규칙과 어긋납니다. H1 아래 출처 두 줄은 모듈 전체의 1차 근거(README, 블로그)라 내용상으로도 맞습니다. 렌더에서 H1과 부제 H2 사이에 인용문이 끼는 모양이 마음에 걸리면 (c)가 근본 해법이지만 게이트 변경이라 메인 에이전트와 사용자가 정할 일입니다. M16 H1에 🆕가 없는 차이는 이번에 맞추지 않아도 됩니다 |
| 2 | 내비게이션 제목의 🆕 | (a) 지금처럼 없음(M16과 같음) (b) 붙인다 | **(a)**. M16 내비게이션도 🆕 없이 README에만 둡니다. 위임 규칙의 제목 행은 H1·README 표기로 읽는 것이 자연스럽습니다 |
| 3 | 7장 "이 자료의 관련 모듈" 열 | (a) 유지하고 3.4 행만 모듈 13으로 채운다 (b) 열을 지운다 | **(a)**. 이 자료의 독자가 Developing on AWS 수강생이라 관련 모듈 안내가 쓸모 있고, 장 첫 문단이 저장소에 없는 대응임을 밝힙니다 |
| 4 | 분량(531줄) | (a) 권고 R2·R3·R7·R8만 반영(약 10~15줄 감소) (b) 2.2·2.3의 스테이지별 산출물 표를 단계 요약으로 줄인다(약 30줄 감소) | **(a)**. 2.2·2.3 표는 저장소 표를 열 하나(지원 에이전트)를 빼고 옮긴 형태지만, 7장과 프로필 설명이 이 표에 기대므로 남기는 편이 낫습니다. 저장소 문서를 통째로 복사한 곳은 없고 ko는 자기 문장으로 썼습니다 |
| 5 | 채팅 입력 코드 블록 태그 | (a) `bash` + 주석 유지 (b) `text`로 바꾸고 주석 대신 블록 앞 문장으로 안내 | **(b)** 약간 우세. M02·M04가 이미 `text`를 쓰고 게이트를 통과하며, 복사 버튼이 주석까지 채팅에 붙이지 않게 됩니다. 렌더 검사의 "구문 하이라이팅" 조건은 M17의 다른 `bash` 블록이 채웁니다. 다만 (a)도 틀린 것은 아닙니다 |

## 8. 문체 잔존

윤문 전 신규 모듈이므로 `humanize-korean`·`no-ai-slop` 점검은 하지 않았습니다(윤문 묶음에서 진행).
