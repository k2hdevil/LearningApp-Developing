# 모듈 17: AI 기반 개발 수명 주기(AI-DLC) 🆕
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
## Developing on AWS (한국어)
---
## 목차
1. [AI-DLC란 무엇인가](#1-ai-dlc란-무엇인가)
2. [단계, 스테이지, 승인 게이트](#2-단계-스테이지-승인-게이트)
3. [워크플로 프로필](#3-워크플로-프로필)
4. [에이전트](#4-에이전트)
5. [설치와 시작](#5-설치와-시작)
6. [예시 1: PollyNote에 기능 추가하기](#6-예시-1-pollynote에-기능-추가하기)
7. [예시 2: 3티어 웹 애플리케이션 새로 만들기](#7-예시-2-3티어-웹-애플리케이션-새로-만들기)
8. [승인하기 전에](#8-승인하기-전에)
9. [교재 대비 변경 사항](#9-교재-대비-변경-사항)

> **표기 설명**
>
> - 🆕 원본 강사용 덱에 없는 내용. AWS 공식 문서와 AWS가 운영하는 저장소로 확인한 항목입니다.
> - 검증일: 2026년 12월 28일. 조회한 AI-DLC 릴리스는 **v2.12.0**(2026년 12월 9일 공개)입니다.
> - **이 모듈은 모듈 전체가 교재 밖입니다.** 원본 강사용 덱에 대응하는 모듈이 없습니다. 그래서 H2 장마다 출처를 달고, 출처를 달 수 없는 문장은 쓰지 않았습니다.
> - 1.5절의 바이브 코딩 설명은 AWS 문서의 근거 없이 이 자료가 쓴 것이라 출처 줄이 없습니다.
> - 6장과 7장의 예시는 이 자료가 설명을 위해 만든 시나리오입니다. 스테이지 구성은 AI-DLC 문서(v2.12.0)를 따르고, 기능과 확인 항목은 예시입니다.
> - AI-DLC 저장소의 내용은 릴리스마다 바뀝니다. 이 문서의 명령, 버전, 단계 수는 v2.12.0 기준입니다. 쓰기 전에 [릴리스 페이지](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)와 저장소의 현재 문서를 확인하세요.
---
## 1. AI-DLC란 무엇인가

### 1.1 한 줄 정의와 진행 방식
AI-DLC(AI-Driven Development Life Cycle)는 AI가 개발의 모든 활동에 참여하도록 짠 개발 방법론입니다. AI가 계획을 세우고 질문을 던집니다. 사람이 답하고 검증하면 그때 구현으로 넘어갑니다. 이 흐름을 요구 사항, 설계, 구현, 테스트, 배포 활동마다 되풀이합니다. 중요한 결정은 사람에게 맡깁니다. 비즈니스 요구 사항의 맥락은 사람만 알기 때문입니다.

한 스테이지는 다음 순서로 진행됩니다.

1. AI가 질문과 산출물 초안을 만듭니다.
2. 사람이 질문에 답하고 초안을 검토합니다. 고칠 곳이 있으면 수정을 요청하고, 괜찮으면 승인합니다.
3. 산출물과 결정이 프로젝트 저장소에 파일로 남습니다.
4. 다음 스테이지가 앞 스테이지의 산출물을 입력으로 씁니다.

AWS DevOps 블로그가 이 방법론을 소개했고, `awslabs/aidlc-workflows` 저장소가 실행 가능한 형태로 구현합니다. 저장소는 AI 코딩 도구 안에서 돌아갑니다. 이 문서는 AI-DLC를 실행하는 AI 코딩 도구를 **하네스**(harness)라고 부릅니다. 지원하는 하네스는 Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, GitHub Copilot입니다.

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 1.2 다른 개발 방식과 무엇이 다른가
AWS DevOps 블로그는 기존 개발 방식을 사람이 이끄는 긴 과정이라고 설명합니다. 제품 책임자, 개발자, 아키텍트가 계획과 회의 같은 SDLC 의식에 시간을 많이 쓴다고 합니다. AI-DLC는 이 구조를 AI 중심으로 다시 짠 방법입니다. 같은 활동을 하지만 주도하는 쪽과 부르는 말이 달라집니다.

| 항목 | 기존 개발 방식 | AI-DLC |
|---|---|---|
| 주도 | 사람이 계획하고 이끕니다 | AI가 작업 계획을 세우고 질문을 하며, 사람이 검증합니다. 중요한 결정은 사람이 내립니다 |
| 작업 주기 | 스프린트 | Bolt. 주 단위가 아니라 시간이나 일 단위로 재는 더 짧은 주기입니다 |
| 작업 단위 | 에픽 | Unit of Work(줄여서 Unit) |
| 팀 협업 | 각자 따로 일하는 시간이 많습니다 | AI가 반복 작업을 맡는 동안 팀이 함께 모여 AI의 질문과 제안을 검증합니다(Mob) |

AI-DLC는 계획, 요구 사항, 설계 산출물을 프로젝트 저장소에 저장해 여러 세션에 걸쳐 작업을 이어 갑니다.

블로그는 AI를 쓰는 기존 접근을 둘로 나눕니다. AI-DLC는 이 둘이 속도와 품질에서 만족스럽지 못한 결과를 냈다는 판단에서 출발합니다.

| 접근 | 설명 |
|---|---|
| AI 지원 개발(AI-assisted) | 문서화, 코드 완성, 테스트 같은 개별 작업을 AI가 돕습니다 |
| AI 자율 개발(AI-autonomous) | 요구 사항만 받아 사람 개입 없이 애플리케이션 전체를 AI가 만들길 기대합니다 |
| AI-DLC | AI가 개발 전 과정에서 계획과 질문을 주도하고, 사람이 검증한 뒤에 구현합니다 |

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 1.3 용어
AI-DLC는 애자일 용어를 일부 바꿔 씁니다. 이 모듈에서 자주 나오는 말만 모았습니다.

| 용어 | 뜻 |
|---|---|
| 인텐트(intent) | 수명 주기를 한 번 돌리는 작업 하나입니다 |
| Unit of Work(Unit) | 에픽을 대신하는 작업 단위입니다. Construction은 Unit을 하나씩 만듭니다 |
| Bolt | 스프린트를 대신하는 작업 주기입니다 |
| Mob Elaboration | Inception에서 AI가 낸 질문과 제안을 팀 전체가 검증하는 의식입니다 |
| Mob Construction | Construction에서 팀이 기술 결정과 아키텍처 선택을 그 자리에서 정리해 주는 의식입니다 |
| 승인 게이트(approval gate) | 스테이지가 끝날 때 사람이 결과를 검토하고 승인해야 다음으로 넘어가는 지점입니다 |
| 워크플로 프로필(스코프) | 어떤 스테이지를 어떤 깊이로 돌릴지 정한 설정입니다. 사용자 쪽 표현이 워크플로 프로필이고 엔진 쪽 표현이 스코프입니다 |

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

### 1.4 AWS가 설명하는 기대 효과
블로그는 기대 효과로 다섯 가지를 듭니다. 아래는 블로그의 주장입니다. 조회한 글에는 측정 결과나 수치가 없습니다.

| 항목 | 블로그의 설명 |
|---|---|
| 속도(Velocity) | AI가 요구 사항, 스토리, 설계, 코드, 테스트를 빠르게 만들고 다듬어서, 몇 주 걸리던 작업을 몇 시간이나 며칠에 끝낼 수 있다고 설명합니다 |
| 혁신(Innovation) | AI가 무거운 일을 맡아 생긴 시간으로 창의적인 해법을 탐색할 수 있다고 설명합니다 |
| 품질(Quality) | 계속 되묻기 때문에 팀이 의도한 것을 정확히 만들고, 조직의 코딩 방식·설계 패턴·보안 요구를 일관되게 적용한다고 설명합니다 |
| 시장 대응(Market Responsiveness) | 개발 주기가 짧아 시장과 사용자 피드백에 빨리 대응한다고 설명합니다 |
| 개발자 경험(Developer Experience) | 반복 작업을 AI가 맡아 개발자가 핵심 문제 해결에 집중하게 된다고 설명합니다 |

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 1.5 바이브 코딩과 무엇이 다른가
*이 절은 AWS 문서의 근거 없이 이 자료가 설명합니다. 바이브 코딩에 관한 서술에는 출처 줄이 없습니다(9.5절).*

바이브 코딩은 2025년 2월 Andrej Karpathy가 소개한 용어입니다. 원하는 것을 AI에게 말로 설명하고, 생성된 코드를 자세히 읽지 않은 채 받아들이며, 오류가 나면 메시지를 그대로 다시 입력해 해결될 때까지 반복하는 개발 방식을 가리킵니다. AI-DLC도 AI가 코드를 만든다는 점은 같습니다. 다른 점은 사람이 어디에서 무엇을 확인하는지입니다.

| 항목 | 바이브 코딩 | AI-DLC |
|---|---|---|
| 진행 방식 | 하고 싶은 일을 프롬프트로 말하고, 결과를 바로 확인하면서 반복합니다 | 정해진 스테이지를 순서대로 진행합니다. AI가 먼저 질문하고 초안을 만들며, 사람이 승인합니다 |
| 코드 검토 | 동작하면 코드를 자세히 읽지 않고 넘어가기도 합니다 | 스테이지마다 산출물과 코드를 사람이 검토하고 승인해야 다음 단계로 넘어갑니다 |
| 요구 사항 | 대화하면서 그때그때 정해지고, 대화 기록에만 남습니다 | 요구 사항 문서로 작성하고 승인한 뒤에 구현합니다 |
| 오류 대응 | 오류 메시지를 그대로 붙여 넣고 해결될 때까지 반복합니다 | 요구 사항과 테스트 기준에 비추어 원인을 확인하고, Build and Test 스테이지에서 검증합니다 |
| 테스트 | 직접 실행해 보는 정도에 그치는 경우가 많습니다 | Build and Test 스테이지에서 테스트를 작성하고 실행합니다. 수준은 프로필의 테스트 전략에 따라 다릅니다 |
| 기록과 추적 | 대화 기록 외에는 남는 것이 적습니다 | 산출물, 결정 사항, 승인 이력이 저장소에 파일로 남습니다 |
| 적합한 경우 | 작은 프로토타입, 일회성 스크립트, 아이디어 탐색 | 여러 사람이 만들고 유지해야 하는 소프트웨어, 근거를 남겨야 하는 프로젝트 |
| 속도와 부담 | 시작이 빠르고 절차가 거의 없습니다 | 승인과 문서 작업에 시간이 듭니다. 프로필로 절차를 줄일 수 있습니다 |

둘은 서로 대립하는 방식이 아닙니다. 아이디어를 빠르게 확인할 때는 바이브 코딩이 편하고, 결과물을 팀이 이해하고 유지해야 할 때는 AI-DLC가 맞습니다. 다만 AI-DLC를 쓰면서 산출물을 읽지 않고 "동작하니까 괜찮다"며 승인만 반복하면, 실제로는 바이브 코딩과 다르지 않습니다.

---

## 2. 단계, 스테이지, 승인 게이트

### 2.1 다섯 단계 한눈에 보기
블로그는 Inception, Construction, Operations 세 단계로 소개합니다. 저장소 v2.12.0은 앞에 Initialization과 Ideation을 더해 다섯 단계, 33개 스테이지로 정의합니다.

| 단계 | 번호 | 스테이지 수 | 하는 일 |
|---|---|---|---|
| Initialization | 0.1~0.3 | 3 | 작업 공간을 준비하고 상태를 초기화합니다. 승인 게이트 없이 자동으로 지나갑니다 |
| Ideation | 1.1~1.7 | 7 | 의도를 잡고, 타당성을 보고, 범위를 정하고, 진행 승인을 받습니다 |
| Inception | 2.1~2.9 | 9 | 코드베이스를 분석하고 요구 사항을 정리하고, 설계하고, 작업 단위로 쪼개고, 전달 계획을 세웁니다 |
| Construction | 3.1~3.7 | 7 | 설계, 구현, 테스트를 검토할 수 있는 조각으로 나눠 만듭니다 |
| Operation | 4.1~4.7 | 7 | 배포 파이프라인, 환경, 관찰성, 피드백 루프를 갖춥니다 |

단계는 순서대로 실행됩니다. Ideation에서 Inception으로, Inception에서 Construction으로, Construction에서 Operation으로 넘어가는 경계마다 검증 게이트(verification gate)가 자동으로 추적성을 확인합니다. 빠진 연결, 어디에도 쓰이지 않는 산출물, 앞뒤가 맞지 않는 내용을 잡아 내기 위해서입니다. 검증이 실패하면 계속할지 돌아가 고칠지 사람에게 묻습니다. Operation의 마지막 스테이지(4.7)를 승인하면 워크플로가 끝납니다.

> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 2.2 33개 스테이지
담당 열의 이름은 `aidlc-<이름>-agent`를 줄여 쓴 것입니다. 에이전트는 [4장](#4-에이전트)에서 설명합니다. 실행 열의 `조건부`는 선택한 워크플로 프로필, 프로젝트 유형, 계획에 따라 건너뛸 수 있다는 뜻입니다.

**Ideation**

| 번호 | 스테이지 | 담당 | 만드는 것 | 실행 |
|---|---|---|---|---|
| 1.1 | Intent Capture & Framing | Product | 의도 서술, 이해관계자 정리 | 항상 |
| 1.2 | Market Research | Product | 경쟁 분석, 직접 구축 대 구매 판단 | 조건부 |
| 1.3 | Feasibility & Constraints | Architect | 타당성 평가, 제약 등록부, RAID 로그 | 조건부 |
| 1.4 | Scope Definition | Product | 범위 정의, 인텐트 백로그 | 항상 |
| 1.5 | Team Formation | Delivery | 팀 평가, mob 구성 계획 | 조건부 |
| 1.6 | Rough Mockups | Design | 와이어프레임, 사용자 흐름 | 조건부 |
| 1.7 | Approval & Handoff | Delivery | 이니셔티브 브리프, 결정 로그 | 항상 |

**Inception**

| 번호 | 스테이지 | 담당 | 만드는 것 | 실행 |
|---|---|---|---|---|
| 2.1 | Reverse Engineering | Developer | 기존 코드를 분석한 산출물 9종 | 기존 코드가 있는 프로젝트 |
| 2.2 | Practices Discovery | Pipeline Deploy | 팀의 관행과 규칙, 그 근거 | 조건부 |
| 2.3 | Requirements Analysis | Product | 요구 사항 문서 | 항상 |
| 2.4 | User Stories | Product | 사용자 스토리, 페르소나 | 사용자 대면 기능 |
| 2.5 | Refined Mockups | Design | 고해상도 목업, 상호작용 명세 | UI 프로젝트 |
| 2.6 | Domain Design | Architect | 컴포넌트 목록, 설계 결정 기록(ADR) | 실행 계획에 따라 |
| 2.7 | Units Generation | Architect | Unit 목록, Unit 의존 관계 그래프(DAG), Unit과 스토리의 대응 | 항상 |
| 2.8 | Contract Design | Architect | 계약 요약 | 조건부 |
| 2.9 | Delivery Planning | Delivery | Bolt 계획, 팀 배분, 위험과 순서의 근거, 외부 의존성 지도 | 항상 |

**Construction**

| 번호 | 스테이지 | 담당 | 만드는 것 | 실행 |
|---|---|---|---|---|
| 3.1 | Functional Design | Architect | 엔터티, 규칙, 기능 명세 | Unit마다, 조건부 |
| 3.2 | NFR Requirements | Architect | 성능·보안·확장성·신뢰성·관찰성 비기능 요구 사항 | Unit마다, 조건부 |
| 3.3 | NFR Design | Architect | 비기능 설계 명세 | Unit마다, 조건부 |
| 3.4 | Infrastructure Design | AWS Platform | 인프라 명세, IaC 설계 | Unit마다, 조건부 |
| 3.5 | Code Generation | Developer | 애플리케이션 코드와 코드 문서 | Unit마다, 항상 |
| 3.6 | Build and Test | Quality | 테스트 결과, 품질 보고서 | 항상, 마지막에 한 번 |
| 3.7 | CI Pipeline | Pipeline Deploy | CI 구성, 품질 게이트 | 조건부, 마지막에 한 번 |

**Operation**

| 번호 | 스테이지 | 담당 | 만드는 것 | 실행 |
|---|---|---|---|---|
| 4.1 | Deployment Pipeline | Pipeline Deploy | CD 구성, 배포 전략, 롤백 런북 | 조건부 |
| 4.2 | Environment Provisioning | AWS Platform | 환경 목록, 검증 보고서 | 조건부 |
| 4.3 | Deployment Execution | Pipeline Deploy | 배포 로그, 스모크 테스트, 헬스 체크 | 조건부 |
| 4.4 | Observability Setup | Operations | 대시보드, 경보, SLO 구성 | 조건부 |
| 4.5 | Incident Response | Operations | SSM 런북, 인시던트 계획, 에스컬레이션 표 | 조건부 |
| 4.6 | Performance Validation | Quality | 부하 테스트 결과, NFR 검증 표 | 조건부 |
| 4.7 | Feedback & Optimization | Operations | SLO 보고서, 비용 분석, 피드백 루프 문서 | 조건부 |

Construction은 3.1~3.5를 Unit마다 되풀이하고, 3.6과 3.7은 모든 Unit을 만든 뒤 한 번 실행합니다. 새로 시작하는 단독 작업에 Unit이 있고 소스를 만들면 기본은 Unit 하나씩 차례로 만드는 방식입니다. Unit 하나의 설계와 코드 생성이 끝나면 사람이 승인하고, 그다음 Unit으로 넘어갑니다. Construction에서 실패하면 자율 모드에서도 항상 멈춥니다.

> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.3 승인 게이트와 질문에 답하는 방법
Initialization의 세 스테이지를 뺀 모든 스테이지가 승인 게이트로 끝납니다. 기본 선택지는 두 가지입니다.

| 선택지 | 동작 |
|---|---|
| Approve | 스테이지를 완료로 기록하고 다음 스테이지로 넘어갑니다 |
| Request Changes | 수정 의견을 적으면 에이전트가 고쳐서 게이트를 다시 띄웁니다 |

같은 스테이지에서 변경을 세 번 이상 요청하면 "Accept as-is" 선택지가 추가됩니다. 지금 문서 그대로 승인하고 넘어가는 선택지입니다. 승인할 때 선택지 이름을 그대로 입력하지 않고 평소 말로 답해도 됩니다. 게이트는 사람이 실제로 보낸 메시지가 있어야 통과합니다. 에이전트가 대신 답할 수 없습니다. Construction에서는 "Continue automatically"를 고르면 일반 완료 체크포인트가 자동으로 지나갑니다. 그래도 계획 승인(Plan Approval)과 모든 실패는 사람에게 남습니다.

스테이지에 사람의 입력이 필요하면 에이전트가 질문을 파일에 쓰고 답하는 방식을 묻습니다. 한 작업에서 한 번 고르면 이후 스테이지가 그 선택을 재사용합니다.

| 방식 | 설명 |
|---|---|
| Guide me | 에이전트가 질문을 하나씩(또는 묶음으로) 대화로 묻고 답을 기록합니다 |
| I'll edit the file | 질문 파일을 직접 열어 답을 적고 끝났다고 알립니다 |
| Chat | 자유롭게 대화하면 에이전트가 결정을 뽑아 질문 파일에 되써 줍니다 |

> — 출처: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.4 기록이 남는 곳
AI-DLC가 만드는 것은 프로젝트 루트의 `aidlc/` 디렉터리 아래에 모입니다. 하네스별 엔진 디렉터리(Kiro는 `.kiro/`)와 분리되어 있고, 사람이 열어 볼 대상은 `aidlc/`입니다.

| 경로 | 내용 |
|---|---|
| `aidlc/spaces/<space>/memory/` | 팀이 일하는 방식(규칙). 커밋 대상입니다 |
| `aidlc/spaces/<space>/knowledge/` | 에이전트가 읽는 도메인 지식과 표준 문서입니다 |
| `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/` | 작업 하나의 기록. 산출물이 단계별 폴더에 쌓입니다 |
| 인텐트 폴더 안의 `aidlc-state.md` | 이 작업이 수명 주기 어디에 있는지 |
| 인텐트 폴더 안의 `audit/` | 결정 이력. 모든 결정을 추적합니다 |

스페이스(space)는 한 팀의 인텐트, 지식, 관행을 담는 공간입니다. 대부분은 `default` 하나만 씁니다.

> — 출처: [Spaces and Intents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/03-spaces-and-intents.md)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 3. 워크플로 프로필

AI-DLC는 모든 작업을 같은 수명 주기로 밀어 넣지 않습니다. 큰 기능, 빠른 버그 수정, 인프라 변경처럼 작업 종류마다 워크플로 프로필을 제공합니다. 블로그는 이 설계를 "하드와이어된 고정 워크플로를 피한다"는 원칙으로 설명합니다. 단순한 결함 수정에는 정교한 요구 사항 분석이 필요 없고, 인프라 이전 작업에는 도메인 모델링이 필요 없다는 예를 듭니다.

### 3.1 11개 프로필
스테이지 수는 Initialization의 3개를 뺀 수이고, 분모 30은 그 나머지 전체입니다. 조건부 스테이지는 조건이 맞지 않으면 건너뜁니다.

| 프로필 | 쓰는 경우 | 스테이지 | 깊이 | 시작 명령 |
|---|---|---|---|---|
| Feature | 전체 수명 주기를 쓰는 프로덕션 기능 | 30 / 30 | Standard | `/aidlc feature` |
| Enterprise | 규제·고보증 작업, 전체 추적성 | 30 / 30 | Comprehensive | `/aidlc enterprise` |
| MVP | Operation 없이 첫 제품 증분 | 20 / 30 | Standard | `/aidlc mvp` |
| Classic | 이전 버전 방식의 절차. Inception과 Construction을 거쳐 Build and Test에서 끝납니다 | 15 / 30 | Standard | `/aidlc classic` |
| Express | 요구 사항에서 코드·테스트까지 가장 가벼운 경로 | 7 / 30 | Minimal | `/aidlc express` |
| Proof of concept | 가장 작은 구현으로 타당성 검증 | 5 / 30 | Minimal | `/aidlc poc` |
| Bugfix | 원인이 알려진 결함의 집중 수정과 회귀 테스트 | 6 / 30 | Minimal | `/aidlc bugfix` |
| Refactor | 동작을 바꾸지 않는 내부 개선 | 7 / 30 | Minimal | `/aidlc refactor` |
| Infrastructure | 환경, IaC, 배포 기반, 비용 작업 | 12 / 30 | Standard | `/aidlc infra` |
| Security patch | CVE나 좁은 범위의 취약점 대응 | 7 / 30 | Minimal | `/aidlc security-patch` |
| Workshop | 진행자가 이끄는 교육·그룹 세션. 테스트는 Minimal | 23 / 30 | Standard | `/aidlc workshop` |

깊이(depth)와 테스트 전략은 각각 `minimal`, `standard`, `comprehensive` 세 단계입니다. `--depth`, `--test-strategy` 옵션으로 프로필 안에서 따로 조정할 수 있고, 이 조정이 한 프로필을 다른 프로필로 바꾸지는 않습니다.

> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)

### 3.2 프로필을 고르는 방법
프로필 이름을 외울 필요는 없습니다. 작업을 말로 설명하면 AI-DLC가 맞는 프로필을 제안하고, 시작하기 전에 단계 경로를 확인받습니다. 맞는 프로필이 없으면 적응형 composer를 쓰자고 제안합니다. composer는 맞춤형 단계 경로를 제안하고 승인을 기다립니다.

```bash
# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
/aidlc Fix the login timeout bug
/aidlc Build a regulated payment approval service
/aidlc compose "harden the deployment pipeline and add observability"
```

문서는 작은 변경에는 작은 프로필을 권합니다. 작고 잘 아는 변경이라면 `feature`처럼 모든 스테이지를 도는 프로필 대신 `express`(알려진 버그라면 `bugfix`)로 시작하고, 필요한 스테이지 하나만 더하라고 안내합니다. `--add`로 더한 스테이지는 이 작업의 계획에만 적용됩니다.

프로필을 고를 때 문서가 밝힌 주의는 다음과 같습니다.

| 프로필 | 문서의 주의 |
|---|---|
| Express | 모호하거나 팀 사이에 걸치거나 규제 대상이거나 아키텍처 비중이 큰 작업에는 고르지 않습니다. 결정 표면을 의도적으로 줄여서 빠릅니다 |
| Proof of concept | 이후 결정을 위한 증거이고 프로덕션 준비 프로필이 아닙니다 |
| Refactor | 사용자가 보는 동작이 바뀌면 Feature를 씁니다 |
| Security patch | 더 넓은 보안·컴플라이언스 프로그램에는 Enterprise를 씁니다 |
| Classic | 문제 자체가 불분명해 시장 조사나 타당성 분석이 필요하면 Feature나 Enterprise를 씁니다 |

> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)

---

## 4. 에이전트

AI-DLC는 좁은 전문가 수십 개 대신, 여러 스테이지와 단계에 걸쳐 일하는 도메인 에이전트 11개를 둡니다. 좁은 전문가를 늘리면 폭포수식 인수인계 사슬이 되살아나고, 에이전트 경계마다 정보가 새기 때문입니다. 한 에이전트가 여러 스테이지를 맡으면 맥락을 그대로 이어 갑니다. 3~5명이 기능 하나를 처음부터 끝까지 맡는 사람 팀의 모브와 같은 발상이라고 문서는 설명합니다. 에이전트는 모두 14개입니다.

| 구분 | 에이전트 | 영역 |
|---|---|---|
| 도메인 전문가 | `aidlc-product-agent` | 요구 사항, 사용자 스토리, 범위, 시장 조사 |
| 도메인 전문가 | `aidlc-design-agent` | UX/UI, 와이어프레임, 접근성 |
| 도메인 전문가 | `aidlc-delivery-agent` | 팀 구성, 용량 계획, 전달 순서 |
| 도메인 전문가 | `aidlc-architect-agent` | 도메인 설계, 비기능 요구 사항, 컴포넌트 분해. 가장 많은 스테이지(3개 단계에 걸쳐 10개)에 관여합니다 |
| 도메인 전문가 | `aidlc-aws-platform-agent` | AWS 인프라, CDK/CloudFormation, 비용 최적화 |
| 도메인 전문가 | `aidlc-compliance-agent` | 규제 점검, 데이터 분류, 위험 평가(지원 전용) |
| 도메인 전문가 | `aidlc-devsecops-agent` | 위협 모델링, 보안 스캔, DevSecOps 파이프라인(지원 전용) |
| 도메인 전문가 | `aidlc-developer-agent` | 코드 구현, 코드 분석, 데이터 모델링 |
| 도메인 전문가 | `aidlc-quality-agent` | 테스트 전략, 테스트 생성, 성능 검증 |
| 도메인 전문가 | `aidlc-pipeline-deploy-agent` | CI/CD 파이프라인, 배포 전략, 릴리스 실행 |
| 도메인 전문가 | `aidlc-operations-agent` | 관찰성, 인시던트 대응, SLO 추적, 피드백 루프 |
| 리뷰어 | `aidlc-product-lead-agent` | 요구 사항, 스토리, UX 산출물의 완전성·사업 정합성·테스트 가능성 |
| 리뷰어 | `aidlc-architecture-reviewer-agent` | 기술 설계의 건전성, 구현 가능성, 깨진 상호 참조, 달성 불가능한 NFR 목표 |
| composer | `aidlc-composer-agent` | 적응형 워크플로 경로 구성(요청 시에만 호출) |

지원 전용 에이전트는 협업자(collaborators) 설정이 켜져 있을 때만 참여하고, 그 설정은 `enterprise`에서만 기본으로 켜집니다. 켜지 않으면 각 스테이지는 주도 에이전트 혼자 실행합니다.

리뷰어는 산출물을 만들지 않고, 스테이지가 만든 결과를 독립된 서브에이전트로 검토해 READY 또는 NOT-READY 판정과 지적 사항을 남깁니다. 리뷰어는 산출물을 직접 고치지 않으며 막지도 않습니다. 최종 결정은 항상 사람이 합니다.

> — 출처: [Agents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/06-agents.md)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 5. 설치와 시작

이 장은 Kiro를 하네스로 쓰는 경우를 기준으로 합니다. Kiro는 AWS의 에이전트형 개발 시스템이고 IDE, CLI, 자율 웹 에이전트로 제공됩니다. 자세한 소개는 모듈 3의 6.5절을 보세요.

### 5.1 사전 준비

| 항목 | 내용 |
|---|---|
| 하네스 | Kiro IDE 1.1.70 이상(로그인 필요) 또는 Kiro CLI 2.24.1 이상(`kiro-cli --version`, 로그인 필요). 이 배포가 확인된 가장 오래된 빌드입니다 |
| 채팅 모델 | Claude Opus 5.5. 워크플로를 시작하기 전에 채팅 모델을 Opus 5.5로 맞추라고 안내합니다. 약한 모델에서 생기는 문제는 [8장](#8-승인하기-전에)에 있습니다 |
| Bun, Node.js | 네이티브 설치에는 필요 없습니다 |

> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [AWS Overview: Kiro](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/machine-learning.html)

### 5.2 설치
README의 한 줄 설치 명령은 설치 스크립트를 바로 셸에 넘깁니다. Kiro 가이드는 스크립트를 먼저 내려받아 실행하는 형태를 보여 줍니다. 아래는 후자입니다.

```bash
# macOS, Linux, WSL: 설치 스크립트를 내려받은 뒤 실행합니다
tmp="$(mktemp -d)"
curl -fsSL \
  https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh \
  -o "$tmp/install.sh"
sh "$tmp/install.sh"
rm -rf "$tmp"
```

Windows는 PowerShell에서 `irm https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.ps1 | iex`를 실행합니다. 관리자 권한 PowerShell로 실행하면 경고가 나옵니다. 일반 PowerShell 창에서 실행하라고 안내합니다.

설치 프로그램은 네이티브 `aidlc` 명령과 모든 하네스 런타임을 함께 설치합니다. 릴리스 메타데이터, 실행 파일, 런타임 압축 파일을 게시된 SHA-256 체크섬으로 검증합니다. 설치할 때 Kiro가 열려 있었다면(Kiro 자체 터미널에서 설치한 경우 포함) Kiro를 완전히 종료하고 다시 엽니다. Kiro는 시작할 때의 PATH를 유지하므로 `aidlc`를 찾지 못하기 때문입니다.

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)

### 5.3 프로젝트 설정과 첫 실행
프로젝트 폴더에서 하네스를 지정해 설정하고 상태를 점검합니다.

```bash
cd /path/to/your-project
aidlc config --harness kiro
aidlc doctor
```

설정은 Kiro용 `.kiro/` 파일을 프로젝트에 투영합니다. 다음은 Kiro IDE 기준 순서입니다.

1. Kiro IDE에서 프로젝트 폴더를 열고 폴더를 신뢰한 뒤 창을 다시 불러옵니다.
2. 채팅 패널의 에이전트 선택기에서 `aidlc`를 고릅니다.
3. 만들 것을 말로 설명합니다.

```bash
# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
/aidlc Build a REST API for inventory management
```

Kiro CLI에서는 프로젝트 안에서 `kiro-cli --v3`를 실행하면 `aidlc` 에이전트로 열립니다. 이후 AI-DLC가 요청에서 워크플로를 고르고, 빠진 결정을 묻고, 승인 게이트에서 멈춥니다.

> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 5.4 Kiro에서 알아둘 점

| 항목 | 내용 |
|---|---|
| 폴더 신뢰 | Kiro IDE의 내장 터미널에서 신뢰하지 않은 폴더로 실행하면 Kiro가 먼저 폴더를 신뢰할지 묻습니다. **Trust Folder & Continue**는 자기 프로젝트이거나 직접 확인한 폴더에만 고릅니다. 신뢰하면 그 폴더의 `.kiro` 훅이 컴퓨터에서 명령을 실행하기 때문입니다 |
| 승인 게이트 표시 | Kiro는 번호가 붙은 산문 선택지로 보여 줍니다. 게이트가 언제 뜨는지, 무엇을 묻는지는 하네스와 무관하게 같습니다 |
| `.kiro/` 공유 불가 | Kiro와 Kiro CLI (V2) 배포는 `.kiro/`를 함께 쓸 수 없습니다. Kiro CLI (V2) 프로젝트에서 `aidlc config --harness kiro`를 실행하면 `.kiro/`를 이 배포로 바꿉니다. 터미널에서는 먼저 묻습니다 |
| 업데이트 | `aidlc update`를 실행하면 각 프로젝트가 다음에 열 때 새 릴리스를 따라잡고, 진행 중인 작업은 이어집니다 |

Claude Code, Codex CLI, Cursor 같은 다른 하네스는 `aidlc config --harness <이름>`으로 설정합니다. Codex CLI는 `/aidlc` 대신 `$aidlc`를 씁니다. 하네스별 최소 버전과 호출 방법은 [저장소 README](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)의 하네스 표를 확인하세요.

> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [AI-DLC v2.12.0 릴리스(Release notes)](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 6. 예시 1: PollyNote에 기능 추가하기

모듈 2의 PollyNote는 사용자가 Amazon Cognito로 인증하고, Amazon S3에서 웹 UI를 받고, Amazon API Gateway와 AWS Lambda로 노트를 만들고 고치고 지우며, Amazon DynamoDB에 저장하고, Amazon Polly로 음성을 만드는 애플리케이션입니다. 이미 동작하는 이 애플리케이션에 작은 기능 하나를 AI-DLC로 추가한다고 해 봅니다. 기능은 **노트에 즐겨찾기 표시를 달고, 즐겨찾기 노트만 모아 보는 것**입니다.

### 6.1 프로필 고르기
요구 사항이 분명하고 변경이 작으므로 가장 가벼운 `express`로 시작합니다. 문서가 `express`를 권하는 경우가 이런 작업입니다. 요구 사항, 코드 생성, 테스트를 거쳐 조건부 배포로 끝나는 경로이고, 설계 스테이지와 리뷰어가 없습니다.

```bash
# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
/aidlc express 노트에 즐겨찾기 표시를 추가하고 즐겨찾기 노트만 모아 보는 목록을 만든다
```

> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

### 6.2 거치는 스테이지와 승인 전 확인
`express`가 실행하는 스테이지는 Initialization, 조건부 Reverse Engineering, Requirements Analysis, Code Generation, Build and Test, 조건부 Deployment Pipeline·Deployment Execution·Observability Setup입니다. 코드 계획 승인은 꺼져 있어서, 계획은 한 줄로 안내되고 그대로 만들어집니다. 원하면 계획을 먼저 보자고 요청할 수 있습니다.

| 스테이지 | PollyNote에서 하는 일 | 승인하기 전에 확인할 것 |
|---|---|---|
| 0.1~0.3 Initialization | 작업 공간을 준비합니다. 승인 없이 자동으로 지나갑니다 | 없음 |
| 2.1 Reverse Engineering(조건부) | 이미 있는 PollyNote 코드를 읽고 구조와 의존 관계를 정리합니다 | 노트 처리 Lambda 함수, DynamoDB 테이블, 웹 UI 파일을 빠짐없이 짚었는가 |
| 2.3 Requirements Analysis | 즐겨찾기 요구 사항을 씁니다. 이 경로에는 설계 스테이지가 없으므로 동작과 완료 기준을 여기서 정합니다 | 표시, 해제, 목록 보기마다 통과와 실패를 가를 기준이 있는가. 다른 사용자의 노트는 바꿀 수 없다는 조건이 있는가 |
| 3.5 Code Generation | Lambda 함수, DynamoDB 항목의 속성, 웹 UI를 고칩니다 | 생성된 코드를 읽었는가. 기존 노트 만들기·수정·삭제와 부딪히지 않는가. 비밀 값이 코드에 없는가 |
| 3.6 Build and Test | 즐겨찾기 기능의 테스트를 만들고 실행합니다 | 정상 사례와 실패 사례가 모두 있는가. 다른 사람이 같은 결과를 재현할 수 있는가 |
| 4.1, 4.3, 4.4(조건부) | 배포 절차를 정리하고, 배포하고, 관찰성을 설정합니다. PollyNote는 AWS SAM으로 배포합니다(모듈 2) | 롤백 방법이 적혀 있는가. 배포한 뒤 동작을 확인한 로그가 남았는가 |

설계 스테이지와 리뷰어가 없는 만큼 요구 사항과 생성된 코드를 사람이 더 꼼꼼히 봐야 합니다.

> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

### 6.3 더 가볍게, 더 무겁게
- 설계 문서를 남기고 싶으면 `express`에 스테이지 하나를 더합니다. `--add`는 이 작업의 계획에만 적용되고 나머지 설정은 그대로 둡니다.

  ```bash
  # 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
  /aidlc express --add functional-design 노트에 즐겨찾기 표시를 추가한다
  ```

- 기능이 커지면 프로필을 바꿉니다. 노트 공유처럼 프로덕션 기능으로 전체 수명 주기를 돌려야 하면 `feature`를 씁니다.
- 한 번 만들어 보고 버릴 실험이라면 `poc`가 맞습니다. 이후 결정을 위한 증거로만 쓰고 프로덕션 준비 프로필로는 쓰지 않습니다.

> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

---

## 7. 예시 2: 3티어 웹 애플리케이션 새로 만들기

웹 계층(화면), 애플리케이션 계층(API와 비즈니스 규칙), 데이터 계층(데이터베이스)으로 나뉜 일반적인 웹 애플리케이션을 처음부터 만든다고 해 봅니다. 예로 **도서 대출 관리 웹 애플리케이션**을 듭니다.

### 7.1 프로필 고르기
새 제품의 첫 증분을 만드는 일이므로 `mvp`가 맞습니다. 문서는 `mvp`를 Operation 단계 없이 실제로 쓸 첫 제품 증분을 만드는 프로필로 설명합니다. Inception과 Construction의 설계와 구현 경로는 Standard 깊이로 모두 거칩니다.

```bash
# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
/aidlc mvp 도서 대출 관리 웹 애플리케이션을 웹, 애플리케이션, 데이터베이스 3티어로 만든다
```

새 프로젝트이므로 기존 코드를 분석하는 2.1 Reverse Engineering은 건너뜁니다.

> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)

### 7.2 거치는 스테이지와 승인 전 확인
`mvp`는 Ideation 7개 중 4개(1.1, 1.3, 1.4, 1.6), Inception과 Construction 전부를 실행합니다. 아래 표는 3티어 구조와 관련이 큰 스테이지를 골랐습니다.

| 스테이지 | 3티어 애플리케이션에서 하는 일 | 승인하기 전에 확인할 것 |
|---|---|---|
| 1.1 Intent Capture & Framing | 풀려는 문제와 성공 기준을 정리합니다. 예: 도서 대출 현황을 종이 대장 대신 웹에서 관리 | 문제가 한 문장으로 쓰였는가. 성공을 재는 방법이 있는가 |
| 1.4 Scope Definition | 이번에 만들 것과 뺄 것을 정합니다 | 제외 범위가 적혀 있는가 |
| 1.6 Rough Mockups | 대출 목록, 대출 신청 같은 화면의 초안을 그립니다 | 화면 흐름이 요구와 맞는가 |
| 2.3 Requirements Analysis | 기능과 비기능 요구 사항을 정리합니다 | 각 요구에 통과와 실패를 가를 기준이 있는가 |
| 2.4 User Stories | 사용자 스토리와 페르소나를 씁니다. 예: 회원, 사서 | 역할마다 스토리가 있는가 |
| 2.6 Domain Design | 컴포넌트를 웹, 애플리케이션, 데이터 계층으로 나누고 설계 결정을 기록합니다 | 계층 사이 경계가 분명한가. 대안을 비교하고 고른 이유가 적혀 있는가 |
| 2.7 Units Generation | 작업을 Unit으로 나눕니다. 예: 회원 인증, 도서 관리, 대출 관리 | Unit 사이에 순환 의존이 없는가. Unit마다 따로 테스트할 수 있는가 |
| 2.8 Contract Design(조건부) | Unit 사이 경계의 계약을 정리합니다. 예: 웹 계층이 부르는 API, 애플리케이션 계층이 데이터 계층에 요청하는 형태 | 부르는 쪽과 받는 쪽의 설명이 일치하는가 |
| 3.1 Functional Design | 엔터티와 규칙을 설계합니다. 예: 대출 기간, 같은 책 중복 대출 금지 | 규칙이 요구 사항과 맞는가 |
| 3.2, 3.3 NFR Requirements, NFR Design | 성능, 보안, 확장성 목표를 정하고 설계합니다 | 목표에 수치와 측정 방법이 있는가 |
| 3.4 Infrastructure Design | 네트워크, 로드 밸런서, 컴퓨팅, 데이터베이스 같은 AWS 리소스를 설계합니다 | 서비스를 고른 근거, 비용 추정, 필요한 만큼만 준 IAM 권한, 삭제 방법이 있는가 |
| 3.5 Code Generation | Unit마다 코드를 만듭니다 | 코드를 읽고 이해했는가. 비밀 값이 코드에 없는가 |
| 3.6 Build and Test | 단위·통합 테스트를 만들고 실행합니다 | 정상 사례와 실패 사례가 모두 있는가 |
| 3.7 CI Pipeline | 빌드와 테스트를 자동화합니다 | 테스트가 실패하면 병합을 막는 품질 게이트가 있는가 |

Construction은 Unit 하나씩 3.1~3.5를 거치고, 그 Unit이 끝날 때마다 사람이 승인합니다. 마지막 두 스테이지(3.6, 3.7)는 모든 Unit이 끝난 뒤 한 번 실행합니다.

### 7.3 배포까지 하려면
`mvp`에는 Operation 단계가 없어서 AWS 환경을 만들고 배포하는 4.x 스테이지는 실행되지 않습니다. 3.4에서 인프라를 설계하는 데까지입니다. 배포와 운영까지 AI-DLC로 하려면 처음부터 전체 수명 주기를 쓰는 `feature`를 고릅니다. 문서는 제품에 운영과 전체 피드백 수명 주기가 필요해지면 `feature`나 `enterprise`로 옮기라고 안내합니다.

> — 출처: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

---

## 8. 승인하기 전에

### 8.1 승인은 내용을 책임진다는 뜻입니다
AI-DLC에서 사람은 스테이지마다 결과를 검토하고 승인합니다. README는 생성형 AI가 틀릴 수 있으므로 생성된 결과물과 비용을 실행에 옮기기 전에 검토하라고 경고합니다. 이해하지 못한 산출물은 승인하지 않습니다. 모르는 부분은 AI에게 근거와 대안을 물어봅니다. 산출물을 읽지 않고 승인만 반복하면 "사람이 검증한 뒤 구현한다"는 AI-DLC의 전제가 사라지고, [1.5절](#15-바이브-코딩과-무엇이-다른가)의 바이브 코딩과 다르지 않게 됩니다.

승인 버튼을 누르기 전에 아래를 확인합니다.

| 확인 | 질문 |
|---|---|
| 요구 사항 | 통과와 실패를 가를 기준(수치 포함)이 있는가 |
| 설계 | 선택한 이유와 비교한 대안이 적혀 있는가 |
| 비용 | 비용 추정이 있고, 실습이 끝난 뒤 만든 리소스를 지우는 방법이 있는가 |
| 권한 | IAM 권한이 필요한 작업만 허용하는가 |
| 비밀 값 | 액세스 키나 비밀번호가 코드와 산출물에 없는가. AWS에서 도는 애플리케이션은 IAM 역할의 임시 자격 증명을 쓸 수 있습니다 |
| 재현 | 다른 사람이 같은 절차로 같은 결과를 얻을 수 있는가 |

AWS 문서는 IAM 정책에서 작업에 필요한 권한만 부여하라고 안내합니다. 또 AWS 컴퓨팅 서비스(Amazon EC2, AWS Lambda 등)에서 도는 워크로드는 IAM 역할의 임시 자격 증명을 AWS SDK가 찾아 쓰므로 IAM 사용자의 장기 자격 증명을 배포할 필요가 없다고 설명합니다.

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

### 8.2 알아둘 한계

| 주의점 | 내용 |
|---|---|
| 모델에 따라 의식이 줄어듭니다 | Kiro 가이드는 Opus 5.5가 아닌 약한 모델이 리뷰어 단계와 학습 의식을 건너뛰고 게이트를 서두를 수 있다고 적습니다 |
| 사람 승인을 대신하지 않습니다 | 게이트는 사람이 보낸 실제 메시지가 있어야 통과합니다. 사람이 없는 자동화는 `AIDLC_UNATTENDED=1`을 지정해야 하고, 그러면 승인 게이트는 계속 기다립니다 |
| 손으로 고친 코드는 추적되지 않습니다 | Code Generation 뒤에 애플리케이션 코드를 직접 고쳐도 경고가 없습니다. 다시 검토받으려면 `/aidlc --stage <이름>`으로 가장 앞선 영향 받은 스테이지로 돌아갑니다 |
| 폴더를 신뢰하면 훅이 실행됩니다 | [5.4절](#54-kiro에서-알아둘-점)의 안내를 따릅니다 |
| 프로필에 따라 건너뛰는 단계가 많습니다 | Express는 Ideation, 설계, Unit 분해, 전달 계획, CI를 건너뜁니다. 건너뛴 스테이지에는 게이트도 없습니다 |
| 팀은 버전을 맞춰야 합니다 | v2.12.0 릴리스 노트에 따르면 원격이나 여러 저장소에 걸친 팀 작업을 2.12에서 시작했다면, 그 작업의 Unit을 맡거나 열어 보는 모든 컴퓨터와 CI 작업은 AI-DLC 2.12 이상이어야 합니다 |

문제가 생기면 프로젝트 루트에서 `aidlc doctor`를 먼저 실행합니다. README의 문제 해결 표가 안내하는 대표 증상은 다음과 같습니다.

| 증상 | 조치 |
|---|---|
| `aidlc`를 찾을 수 없음 | Windows는 터미널이나 IDE를 다시 열고, Unix는 설치 프로그램이 알려 준 PATH 안내를 따릅니다 |
| 프로젝트와 런타임 버전 불일치 | `aidlc config`를 실행합니다 |
| Amazon Bedrock 접근 실패 | 설정한 모델을 활성화하고 AWS 자격 증명과 리전을 확인합니다 |

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — 출처: [AI-DLC v2.12.0 릴리스(Release notes)](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 9. 교재 대비 변경 사항

**이 모듈에는 교재에 대응하는 모듈이 없습니다.** 그래서 교재 기술이 사실과 다른 항목, 동작이 바뀐 항목, 비권장·지원 종료 항목은 없습니다(9.1~9.3은 두지 않았습니다). 이 장은 이 자료가 더한 것(9.4)과 검증하지 못한 것(9.5)만 담습니다.

### 9.4 이 자료에서 더한 점

| 항목 | 이 문서의 위치 |
|---|---|
| AI-DLC의 정의, 기존 개발 방식·바이브 코딩과의 차이, 용어, AWS가 밝힌 기대 효과 | [1장](#1-ai-dlc란-무엇인가) |
| 다섯 단계 33개 스테이지, 담당 에이전트, 산출물, 검증 게이트, 승인 게이트와 질문 방식, 기록 위치 | [2장](#2-단계-스테이지-승인-게이트) |
| 11개 워크플로 프로필과 고르는 방법, 14개 에이전트 | [3장](#3-워크플로-프로필) · [4장](#4-에이전트) |
| 설치, 프로젝트 설정, Kiro에서 쓰는 방법 | [5장](#5-설치와-시작) |
| PollyNote 기능 추가와 3티어 웹 애플리케이션 신규 개발 예시 | [6장](#6-예시-1-pollynote에-기능-추가하기) · [7장](#7-예시-2-3티어-웹-애플리케이션-새로-만들기) |
| 승인 전 확인 사항, 한계와 문제 해결 | [8장](#8-승인하기-전에) |

### 9.5 검증하지 못한 항목

| 항목 | 왜 확인하지 못했는가 |
|---|---|
| 바이브 코딩 설명 | AI-DLC 문서와 AWS 블로그에는 바이브 코딩을 정의하거나 비교한 내용이 없고, 이 프로젝트의 근거 도메인 허용 목록에서도 정의를 찾지 못했습니다. 1.5절은 사용자 요청에 따라 출처 없이 이 자료가 설명했습니다. 용어를 Karpathy가 2025년 2월에 소개했다는 점은 AWS 밖 매체(MIT Technology Review, Britannica)로 확인했지만 허용 목록 밖이라 인용하지 않았습니다 |
| 6장과 7장 예시의 기능과 확인 항목 | 즐겨찾기 기능, 도서 대출 관리 앱, 승인 전 확인 질문은 이 자료가 만든 설명용 시나리오입니다. 문서로 확인한 것은 프로필별 스테이지 구성입니다 |
| AI-DLC Method Definition Paper | README가 링크한 방법 정의 문서는 이 프로젝트의 근거 도메인 허용 목록에 없는 주소에 있어 읽지 않았고 인용하지 않았습니다. 방법론의 원리는 AWS DevOps 블로그와 저장소 가이드로 한정했습니다 |
| Kiro 공식 사용자 문서 | `docs.aws.amazon.com` 검색에서 AI-DLC 사용 절차를 다루는 Kiro 페이지를 찾지 못했습니다. Kiro 사용 절차는 AI-DLC 저장소의 Kiro 가이드에 있는 것만 실었고, Kiro가 무엇인지는 AWS 개요 문서 한 문장으로 한정했습니다 |
| Claude Code, Codex CLI, Cursor, opencode, GitHub Copilot 개별 가이드 | 하네스별 가이드는 읽지 않았습니다. 5.4절은 이 하네스들의 설정 명령 형태만 README 범위로 적었습니다 |
| Kiro 가이드의 나머지 부분 | Kiro 가이드는 매우 길어서 앞부분(요구 사항, 설치, 첫 실행)만 읽었습니다. Kiro CLI (V2) 절, 훅과 설정의 세부, 문제 해결은 확인하지 못했습니다 |
| 팀 모드(여러 사람·여러 저장소 Construction)의 동작 | v2.12.0 릴리스 노트의 요약과 호환성 안내까지만 읽었습니다. 작업 방식 자체는 다루지 않았습니다 |
| 에이전트·모델 사용 비용 | README는 비용을 검토하라고만 하고 비용 수치나 산정 방법은 적지 않았습니다 |
| 블로그가 말하는 속도·품질 개선의 측정 결과 | 조회한 글에는 측정 수치가 없었습니다 |
| 이 문서 이후의 릴리스 | 2026년 12월 28일 이후 저장소가 바뀌었을 수 있습니다. 위의 명령과 수치는 v2.12.0 기준입니다. 같은 날 저장소에는 사전 릴리스(2.12.1 preview)가 올라와 있었고 이 문서는 읽지 않았습니다 |
