# 모듈 17: AI 기반 개발 수명 주기(AI-DLC) 🆕

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

## Developing on AWS (한국어)

---

## 목차

1. [AI-DLC 개요](#1-ai-dlc-개요)
2. [단계와 승인 게이트](#2-단계와-승인-게이트)
3. [워크플로 프로필](#3-워크플로-프로필)
4. [에이전트](#4-에이전트)
5. [설치와 시작](#5-설치와-시작)
6. [Kiro에서 쓰기](#6-kiro에서-쓰기)
7. [AWS 작업과 맞닿는 단계](#7-aws-작업과-맞닿는-단계)
8. [주의점과 한계](#8-주의점과-한계)
9. [교재 대비 변경 사항](#9-교재-대비-변경-사항)

> **표기 설명**
>
> - 🆕 원본 강사용 덱에 없는 내용. AWS 공식 문서와 AWS가 운영하는 저장소로 확인한 항목입니다.
> - 검증일: 2026년 12월 22일. 조회한 AI-DLC 릴리스는 **v2.12.0**(2026년 12월 9일 공개)입니다.
> - **이 모듈은 모듈 전체가 교재 밖입니다.** 원본 강사용 덱에는 대응하는 모듈이 없습니다. 그래서 H2 장마다 출처를 달고, 출처를 달 수 없는 문장은 쓰지 않았습니다.
> - AI-DLC 저장소의 내용은 릴리스마다 바뀝니다. 이 문서의 명령·버전·단계 수는 v2.12.0 기준입니다. 쓰기 전에 [릴리스 페이지](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)와 저장소의 현재 문서를 확인하세요.

---

## 1. AI-DLC 개요

### 1.1 AI-DLC란 무엇인가

AI-DLC(AI-Driven Development Life Cycle)는 AI 지원 개발을 반복 가능하고 추적 가능한 단계로 구조화하는 방법론입니다. AWS의 AI-DLC 방법론에서 출발했고, `awslabs/aidlc-workflows` 저장소가 이것을 구현합니다. 저장소는 하네스(harness)에 중립인 코어 하나를 두고, 개발자가 이미 쓰는 AI 코딩 도구 안에서 돌립니다. 지원 도구는 Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, GitHub Copilot입니다. 이 문서는 AI-DLC를 실행하는 AI 코딩 도구를 **하네스**라고 부릅니다.

AWS DevOps 블로그는 AI-DLC가 풀려는 문제를 두 가지 기존 접근의 한계로 설명합니다.

| 접근 | 설명 |
|---|---|
| AI 지원 개발(AI-assisted) | 문서화, 코드 완성, 테스트 같은 개별 작업을 AI가 돕습니다 |
| AI 자율 개발(AI-autonomous) | 요구 사항만 받아 사람 개입 없이 애플리케이션 전체를 AI가 생성하길 기대합니다 |

블로그는 두 접근 모두 속도와 품질에서 만족스럽지 못한 결과를 냈고, AI-DLC가 이 점을 겨냥한다고 밝힙니다. 핵심 원리는 이렇습니다.

1. AI가 계획을 세우고, 맥락을 묻는 질문을 하고, 사람이 검증한 뒤에야 구현합니다.
2. 이 패턴을 모든 개발 활동에서 반복합니다.
3. 중요한 결정은 사람에게 넘깁니다. 비즈니스 요구 사항의 맥락은 사람만 알기 때문입니다.

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 1.2 용어

AI-DLC는 기존 애자일 용어를 일부 바꿔 씁니다. 블로그와 저장소 문서가 쓰는 용어를 모았습니다.

| 용어 | 뜻 |
|---|---|
| Bolt | 스프린트를 대신하는 작업 주기. 주 단위가 아니라 시간 또는 일 단위로 잰 더 짧고 집중적인 주기입니다 |
| Unit of Work | 에픽을 대신하는 작업 단위. 줄여서 Unit이라 부릅니다 |
| Mob Elaboration | Inception에서 AI가 낸 질문과 제안을 팀 전체가 검증하는 의식입니다 |
| Mob Construction | Construction에서 팀이 기술 결정과 아키텍처 선택을 그 자리에서 정리해 주는 의식입니다 |
| 승인 게이트(approval gate) | 단계가 끝날 때 사람이 결과를 검토하고 승인해야 다음으로 넘어가는 지점입니다 |
| 인텐트(intent) | 수명 주기를 한 번 돌리는 작업 하나입니다 |
| 스페이스(space) | 한 팀의 인텐트, 지식, 관행을 담은 공간입니다. 대부분은 `default` 하나만 씁니다 |
| 스코프(scope), 워크플로 프로필 | 어떤 단계를 어떤 깊이로 돌릴지 정한 설정입니다. 사용자 쪽 표현이 워크플로 프로필이고 엔진 쪽 표현이 스코프입니다 |
| 엔진(engine)과 지휘자(conductor) | 엔진은 다음에 무엇을 할지 결정론적으로 정합니다. 지휘자(`/aidlc` 세션)는 그 단계를 실행하고 사람에게 질문을 올립니다 |

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — 출처: [Spaces and Intents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/03-spaces-and-intents.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

### 1.3 AWS가 설명하는 기대 효과

블로그는 AI-DLC의 기대 효과로 다섯 가지를 듭니다. 아래는 블로그의 주장입니다. 조회한 글에는 측정 결과나 수치가 없습니다.

| 항목 | 블로그의 설명 |
|---|---|
| 속도(Velocity) | AI가 요구 사항, 스토리, 설계, 코드, 테스트를 빠르게 만들고 다듬어서, 몇 주 걸리던 작업을 몇 시간이나 며칠에 끝낼 수 있다고 설명합니다 |
| 혁신(Innovation) | AI가 무거운 일을 맡아 생긴 시간으로 창의적인 해법을 탐색할 수 있다고 설명합니다 |
| 품질(Quality) | 계속 되묻기 때문에 팀이 의도한 것을 정확히 만들고, 조직의 코딩 방식·설계 패턴·보안 요구를 일관되게 적용한다고 설명합니다 |
| 시장 대응(Market Responsiveness) | 개발 주기가 짧아 시장과 사용자 피드백에 빨리 대응한다고 설명합니다 |
| 개발자 경험(Developer Experience) | 반복 작업을 AI가 맡아 개발자가 핵심 문제 해결에 집중하게 된다고 설명합니다 |

> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 1.4 저장소가 말하는 특징

저장소 README는 AI-DLC를 "즉흥적(ad-hoc) AI 코딩이 프로젝트가 커지면 맥락을 잃는 문제"에 대한 답으로 소개하고, 요구 사항·결정·구현·테스트·운영 작업을 하나의 감사 가능한 수명 주기로 잇는다고 설명합니다. v2.12.0의 규모는 다음과 같습니다.

| 항목 | 값 |
|---|---|
| 단계(phase) | 5개 |
| 스테이지(stage) | 33개 |
| 에이전트 | 14개(도메인 전문가 11, 리뷰어 2, 적응형 composer 1) |
| 워크플로 프로필 | 11개 |
| 감사 이벤트 종류 | 145개 |

블로그가 소개한 구현은 Amazon Q Developer 규칙(Rules)과 Kiro 스티어링(Steering) 파일입니다. 이 규칙은 간단한 의도 설명에서 시작해 맥락과 복잡도를 평가하고 개발 경로를 구성하는 "워크플로 스캐폴드"로 설명됩니다. 2026년 12월 22일 조회한 저장소의 v2.12.0은 하네스 중립 코어와 `aidlc` 명령으로 구성됩니다.

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)
> — 출처: [Open-Sourcing Adaptive Workflows for AI-Driven Development Life Cycle (AI-DLC)](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/)

---

## 2. 단계와 승인 게이트

### 2.1 다섯 단계 한눈에 보기

블로그는 Inception, Construction, Operations 세 단계로 소개합니다. 저장소 v2.12.0은 앞에 Initialization과 Ideation을 더해 다섯 단계로 정의합니다.

| 단계 | 번호 | 스테이지 수 | 목적 |
|---|---|---|---|
| Initialization | 0.1~0.3 | 3 | 작업 공간을 준비하고 상태를 초기화합니다. 승인 게이트 없이 자동으로 지나갑니다 |
| Ideation | 1.1~1.7 | 7 | 의도를 잡고, 타당성을 보고, 범위를 정하고, 진행 승인을 받습니다 |
| Inception | 2.1~2.9 | 9 | 코드베이스를 분석하고 요구 사항을 끌어내고, 설계하고, 작업 단위로 쪼개고, 전달 계획을 세웁니다 |
| Construction | 3.1~3.7 | 7 | 설계·구현·테스트를 검토 가능한 조각으로 나눠 만듭니다 |
| Operation | 4.1~4.7 | 7 | 배포 파이프라인, 환경, 관찰성, 피드백 루프를 갖춥니다 |

단계는 순서대로 실행됩니다. Ideation→Inception, Inception→Construction, Construction→Operation 경계마다 검증 게이트(verification gate)가 자동으로 추적성(traceability)을 확인합니다. 누락된 연결, 고아 산출물, 불일치를 잡아 내기 위해서입니다. 검증이 실패하면 지휘자가 문제를 알리고 계속할지 돌아가 고칠지 묻습니다. Operation의 마지막 스테이지(4.7)를 승인하면 워크플로가 끝납니다.

> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — 출처: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 2.2 Ideation과 Inception 스테이지

표의 에이전트 이름은 [4장](#4-에이전트)에서 설명합니다. 조건이 `조건부`인 스테이지는 선택한 워크플로 프로필, 프로젝트 유형, 계획에 따라 건너뛸 수 있습니다.

| 번호 | 스테이지 | 주도 에이전트 | 주요 산출물 | 실행 |
|---|---|---|---|---|
| 1.1 | Intent Capture & Framing | `aidlc-product-agent` | 의도 서술, 이해관계자 지도 | 항상 |
| 1.2 | Market Research | `aidlc-product-agent` | 경쟁 분석, 직접 구축 대 구매 판단 | 조건부 |
| 1.3 | Feasibility & Constraints | `aidlc-architect-agent` | 타당성 평가, 제약 등록부, RAID 로그 | 조건부 |
| 1.4 | Scope Definition | `aidlc-product-agent` | 범위 정의, 인텐트 백로그 | 항상 |
| 1.5 | Team Formation | `aidlc-delivery-agent` | 팀 평가, mob 구성 계획 | 조건부 |
| 1.6 | Rough Mockups | `aidlc-design-agent` | 와이어프레임, 사용자 흐름 | 조건부 |
| 1.7 | Approval & Handoff | `aidlc-delivery-agent` | 이니셔티브 브리프, 결정 로그 | 항상 |
| 2.1 | Reverse Engineering | `aidlc-developer-agent` | 역설계 산출물 9종 | 기존 코드가 있는 프로젝트(brownfield) |
| 2.2 | Practices Discovery | `aidlc-pipeline-deploy-agent` | `team-practices.md`, `discovered-rules.md`, `evidence.md` | 조건부 |
| 2.3 | Requirements Analysis | `aidlc-product-agent` | `requirements.md` | 항상 |
| 2.4 | User Stories | `aidlc-product-agent` | `stories.md`, `personas.md` | 사용자 대면 기능 |
| 2.5 | Refined Mockups | `aidlc-design-agent` | 고해상도 목업, 상호작용 명세 | UI 프로젝트 |
| 2.6 | Domain Design | `aidlc-architect-agent` | `components.md`, `decisions.md`(ADR) | 실행 계획에 따라 |
| 2.7 | Units Generation | `aidlc-architect-agent` | `unit-of-work.md`, `unit-of-work-dependency.md`(DAG), `unit-of-work-story-map.md` | 항상 |
| 2.8 | Contract Design | `aidlc-architect-agent` | `contract-summary.md` | 조건부 |
| 2.9 | Delivery Planning | `aidlc-delivery-agent` | `bolt-plan.md`, `team-allocation.md`, `risk-and-sequencing-rationale.md`, `external-dependency-map.md` | 항상 |

Ideation 전체를 도는 프로필은 `enterprise`와 `feature`(7개 스테이지)이고, `mvp`는 네 개(Intent Capture, Feasibility & Constraints, Scope Definition, Rough Mockups), `poc`는 Intent Capture 하나만 돕니다. 나머지 프로필은 Ideation을 건너뜁니다.

> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.3 Construction과 Operation 스테이지

| 번호 | 스테이지 | 주도 에이전트 | 주요 산출물 | 실행 |
|---|---|---|---|---|
| 3.1 | Functional Design | `aidlc-architect-agent` | `entities.md`, `rules.md`, `functional-spec.md` | Unit마다, 조건부 |
| 3.2 | NFR Requirements | `aidlc-architect-agent` | 성능·보안·확장성·신뢰성·관찰성 비기능 요구 사항 | Unit마다, 조건부 |
| 3.3 | NFR Design | `aidlc-architect-agent` | 비기능 설계 명세 | Unit마다, 조건부 |
| 3.4 | Infrastructure Design | `aidlc-aws-platform-agent` | 인프라 명세, IaC 설계 | Unit마다, 조건부 |
| 3.5 | Code Generation | `aidlc-developer-agent` | 애플리케이션 코드와 코드 문서 | Unit마다, 항상 |
| 3.6 | Build and Test | `aidlc-quality-agent` | 테스트 결과, 품질 보고서 | 항상, 마지막에 한 번 |
| 3.7 | CI Pipeline | `aidlc-pipeline-deploy-agent` | CI 구성, 품질 게이트 | 조건부, 마지막에 한 번 |
| 4.1 | Deployment Pipeline | `aidlc-pipeline-deploy-agent` | CD 구성, 배포 전략, 롤백 런북 | 조건부 |
| 4.2 | Environment Provisioning | `aidlc-aws-platform-agent` | 환경 목록, 검증 보고서 | 조건부 |
| 4.3 | Deployment Execution | `aidlc-pipeline-deploy-agent` | 배포 로그, 스모크 테스트, 헬스 체크 | 조건부 |
| 4.4 | Observability Setup | `aidlc-operations-agent` | 대시보드, 경보, SLO 구성 | 조건부 |
| 4.5 | Incident Response | `aidlc-operations-agent` | SSM 런북, 인시던트 계획, 에스컬레이션 표 | 조건부 |
| 4.6 | Performance Validation | `aidlc-quality-agent` | 부하 테스트 결과, NFR 검증 표 | 조건부 |
| 4.7 | Feedback & Optimization | `aidlc-operations-agent` | SLO 보고서, 비용 분석, 피드백 루프 문서 | 조건부 |

Operation의 일곱 스테이지는 모두 조건부이고, `classic`, `mvp`, `poc` 프로필은 하나도 실행하지 않습니다([3장](#3-워크플로-프로필)).

Construction은 Unit마다 3.1~3.5를 되풀이합니다. 새로 시작하는 단독 작업에 Unit이 있고 소스를 만들면 기본은 **Unit 우선(unit-major), 직렬** 실행입니다. Unit 하나가 설계와 코드 생성을 마친 뒤 검증된 Unit 체크포인트에서 사람이 승인하고, 그다음 Unit으로 넘어갑니다. 워킹 스켈레톤(walking skeleton)이 켜져 있으면 첫 Unit이 동작하는 가장 작은 통합 조각이 되고, 실제 통합 검사를 돌린 뒤 사람이 승인해야 다음 Unit이 시작됩니다. 스테이지 우선(stage-major)과 swarm 실행을 직접 고르면 서로 의존하지 않는 Unit을 한 묶음으로 병렬로 만들 수 있습니다.

Construction에서 실패하면 자율 모드에서도 항상 멈춥니다. Unit의 코드 생성이 실패하면 재시도, 건너뛰기, 중단 중에서 고릅니다.

> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.4 승인 게이트

Initialization의 세 스테이지를 뺀 모든 스테이지가 승인 게이트로 끝납니다. 게이트가 표시하는 기본 선택지는 두 가지입니다.

| 선택지 | 동작 |
|---|---|
| Approve | 스테이지를 완료로 기록하고 상태 파일을 갱신한 뒤 다음 스테이지로 넘어갑니다 |
| Request Changes | 수정 의견을 적으면 에이전트가 고쳐서 게이트를 다시 띄웁니다 |

같은 스테이지에서 변경을 세 번 이상 요청하면 "Accept as-is" 선택지가 추가됩니다. 이 선택지는 지금 문서 그대로 승인하고 넘어가며, 끝없는 수정 반복을 막습니다. 승인할 때는 선택지 이름을 그대로 입력하지 않고 평소 말로 답해도 됩니다. 에이전트가 답을 읽고 그에 맞게 처리합니다. 게이트는 사람이 실제로 보낸 메시지가 있어야 통과합니다. 에이전트가 대신 답할 수 없습니다.

Construction에서는 게이트가 Unit 단위로 올 수 있고, "Continue automatically"를 고르면 일반 완료 체크포인트가 자동으로 지나갑니다. 그래도 계획 승인(Plan Approval), 검증 명령 선택, 모든 실패는 사람에게 남습니다.

> — 출처: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.5 질문에 답하는 세 가지 방식

스테이지가 사용자의 입력이 필요하면 에이전트는 질문을 파일에 쓰고 답하는 방식을 묻습니다. 한 작업에서 한 번 고르면 이후 스테이지가 그 선택을 재사용합니다.

| 방식 | 설명 |
|---|---|
| Guide me | 에이전트가 질문을 하나씩(또는 묶음으로) 대화로 묻고 답을 기록합니다 |
| I'll edit the file | 질문 파일을 직접 열어 답을 적고 끝났다고 알립니다 |
| Chat | 자유롭게 대화하면 에이전트가 결정을 뽑아 질문 파일에 되써 줍니다 |

세 방식 모두 질문 파일을 결정의 정본으로 삼습니다. 스테이지 도중에 방식을 바꿔도 이미 적은 답은 사라지지 않습니다.

> — 출처: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)

### 2.6 기록이 남는 곳

AI-DLC가 만드는 모든 것은 프로젝트 루트의 `aidlc/` 디렉터리 아래에 모입니다. 하네스별 엔진 디렉터리(Kiro는 `.kiro/`)와 분리되어 있고, 사람이 열어 볼 대상은 `aidlc/`입니다.

| 경로 | 내용 |
|---|---|
| `aidlc/spaces/<space>/memory/` | 팀이 일하는 방식(방법). 커밋 대상입니다 |
| `aidlc/spaces/<space>/knowledge/` | 에이전트가 읽는 도메인 지식과 표준 문서입니다 |
| `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/` | 작업 하나의 기록. 산출물이 단계별 폴더에 쌓입니다 |
| 인텐트 폴더 안의 `aidlc-state.md` | 이 작업이 수명 주기 어디에 있는지 |
| 인텐트 폴더 안의 `audit/` | 결정 이력. 모든 결정을 추적합니다 |

> — 출처: [Spaces and Intents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/03-spaces-and-intents.md)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 3. 워크플로 프로필

AI-DLC는 모든 작업을 같은 수명 주기로 밀어 넣지 않습니다. 큰 기능, 빠른 버그 수정, 인프라 변경처럼 작업 종류마다 워크플로 프로필을 제공합니다. 블로그는 이 설계를 "하드와이어된 고정 워크플로를 피한다"는 원칙으로 설명합니다. 단순한 결함 수정에는 정교한 요구 사항 분석이 필요 없고, 인프라 이전 작업에는 도메인 모델링이 필요 없다는 예를 듭니다.

### 3.1 11개 프로필

단계 수는 Initialization의 3개 스테이지를 뺀 정적 경로의 스테이지 수이고, 분모 30은 그 나머지 전체입니다. 조건부 스테이지는 조건이 맞지 않으면 건너뛸 수 있습니다.

| 프로필 | 쓰는 경우 | 스테이지 | 깊이 | 테스트 전략 | 시작 명령 |
|---|---|---|---|---|---|
| Classic | 이전 버전 방식의 절차. Inception과 Construction을 거쳐 Build and Test에서 끝납니다 | 15 / 30 | Standard | Standard | `/aidlc classic` |
| Express | 요구 사항에서 코드·테스트까지 가장 가벼운 경로 | 7 / 30 | Minimal | Minimal | `/aidlc express` |
| Feature | 전체 수명 주기를 쓰는 프로덕션 기능 | 30 / 30 | Standard | Standard | `/aidlc feature` |
| Enterprise | 규제·고보증 작업, 전체 추적성 | 30 / 30 | Comprehensive | Comprehensive | `/aidlc enterprise` |
| MVP | Operation 없이 첫 제품 증분 | 20 / 30 | Standard | Standard | `/aidlc mvp` |
| Proof of concept | 가장 작은 구현으로 타당성 검증 | 5 / 30 | Minimal | Minimal | `/aidlc poc` |
| Bugfix | 원인이 알려진 결함의 집중 수정과 회귀 테스트 | 6 / 30 | Minimal | Minimal | `/aidlc bugfix` |
| Refactor | 동작을 바꾸지 않는 내부 개선 | 7 / 30 | Minimal | Minimal | `/aidlc refactor` |
| Infrastructure | 환경, IaC, 배포 기반, 비용 작업 | 12 / 30 | Standard | Standard | `/aidlc infra` |
| Security patch | CVE나 좁은 범위의 취약점 대응 | 7 / 30 | Minimal | Minimal | `/aidlc security-patch` |
| Workshop | 진행자가 이끄는 교육·그룹 세션 | 23 / 30 | Standard | Minimal | `/aidlc workshop` |

깊이(depth)와 테스트 전략은 각각 `minimal`, `standard`, `comprehensive` 세 단계입니다. `--depth`, `--test-strategy` 옵션으로 프로필 안에서 따로 조정할 수 있고, 이 조정이 한 프로필을 다른 프로필로 바꾸지는 않습니다.

> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [Open-Sourcing Adaptive Workflows for AI-Driven Development Life Cycle (AI-DLC)](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/)

### 3.2 프로필을 고르는 방법

프로필 이름을 외울 필요는 없습니다. 작업을 말로 설명하면 AI-DLC가 맞는 프로필을 제안하고, 시작하기 전에 단계 경로를 확인받습니다. 맞는 프로필이 없으면 적응형 composer를 쓰자고 제안합니다. composer는 맞춤형 단계 경로를 제안하고 승인을 기다립니다.

```bash
# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
/aidlc Fix the login timeout bug
/aidlc Build a regulated payment approval service
/aidlc compose "harden the deployment pipeline and add observability"
```

프로필을 고를 때 문서가 밝힌 주의는 다음과 같습니다.

| 프로필 | 문서의 주의 |
|---|---|
| Express | 모호하거나 팀 사이에 걸치거나 규제 대상이거나 아키텍처 비중이 큰 작업에는 고르지 않습니다. 결정 표면을 의도적으로 줄여서 빠릅니다 |
| Proof of concept | 이후 결정을 위한 증거이고 프로덕션 준비 프로필이 아닙니다 |
| Refactor | 사용자가 보는 동작이 바뀌면 Feature를 씁니다 |
| Security patch | 더 넓은 보안·컴플라이언스 프로그램에는 Enterprise를 씁니다 |
| Classic | 문제 자체가 불분명해 시장 조사나 타당성 분석이 필요하면 Feature나 Enterprise를 씁니다 |

> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

---

## 4. 에이전트

### 4.1 "작은 모브, 폭넓은 에이전트"

AI-DLC는 좁은 전문가 수십 개 대신, 여러 스테이지와 단계에 걸쳐 일하는 도메인 에이전트 11개를 둡니다. 좁은 전문가를 늘리면 폭포수식 인수인계 사슬이 되살아나고, 에이전트 경계마다 정보가 새기 때문입니다. 한 에이전트가 여러 스테이지를 맡으면 맥락을 그대로 이어 갑니다. 3~5명이 기능 하나를 처음부터 끝까지 맡는 사람 팀의 모브와 같은 발상이라고 문서는 설명합니다.

### 4.2 14개 에이전트

| 구분 | 에이전트 | 영역 | 역할 |
|---|---|---|---|
| 도메인 전문가 | `aidlc-product-agent` | 요구 사항, 사용자 스토리, 범위, 시장 조사 | 주도 |
| 도메인 전문가 | `aidlc-design-agent` | UX/UI, 와이어프레임, 접근성 | 주도 |
| 도메인 전문가 | `aidlc-delivery-agent` | 팀 구성, 용량 계획, 전달 순서 | 주도 |
| 도메인 전문가 | `aidlc-architect-agent` | 도메인 설계, 비기능 요구 사항, 컴포넌트 분해 | 주도. 가장 많은 스테이지(3개 단계에 걸쳐 10개)에 관여 |
| 도메인 전문가 | `aidlc-aws-platform-agent` | AWS 인프라, CDK/CloudFormation, 비용 최적화 | 주도. `aws`, `cdk` 명령을 쓰기 위한 Bash 접근 |
| 도메인 전문가 | `aidlc-compliance-agent` | 규제 점검, 데이터 분류, 위험 평가 | 지원 전용 |
| 도메인 전문가 | `aidlc-devsecops-agent` | 위협 모델링, 보안 스캔, DevSecOps 파이프라인 | 지원 전용 |
| 도메인 전문가 | `aidlc-developer-agent` | 코드 구현, 코드 분석, 데이터 모델링 | 주도 |
| 도메인 전문가 | `aidlc-quality-agent` | 테스트 전략, 테스트 생성, 성능 검증 | 주도 |
| 도메인 전문가 | `aidlc-pipeline-deploy-agent` | CI/CD 파이프라인, 배포 전략, 릴리스 실행 | 주도 |
| 도메인 전문가 | `aidlc-operations-agent` | 관찰성, 인시던트 대응, SLO 추적, 피드백 루프 | 주도. 운영에서 얻은 통찰을 제품 에이전트에 되먹입니다 |
| 리뷰어 | `aidlc-product-lead-agent` | 요구 사항, 스토리, UX 산출물의 완전성·사업 정합성·테스트 가능성 | 검토만 |
| 리뷰어 | `aidlc-architecture-reviewer-agent` | 기술 설계의 건전성, 구현 가능성, 깨진 상호 참조, 달성 불가능한 NFR 목표 | 검토만 |
| composer | `aidlc-composer-agent` | 적응형 워크플로 경로 구성 | 요청 시에만 호출 |

지원 에이전트는 협업자(collaborators) 설정이 켜져 있을 때만 참여하고, 그 설정은 `enterprise`에서만 기본으로 켜집니다. 켜지 않으면 각 스테이지는 주도 에이전트 혼자 실행합니다.

### 4.3 리뷰어는 막지 않습니다

리뷰어는 산출물을 만들지 않습니다. 스테이지가 만든 결과를 독립된 서브에이전트로 검토해 READY 또는 NOT-READY 판정과 지적 사항을 남깁니다. 리뷰어는 검토 대상 산출물을 직접 고치지 않고, 사람이 항상 최종 결정권을 갖습니다. Ideation·Inception의 산문 스테이지는 한 번만 검토하고 지적 사항을 승인 게이트에 판단 자료로 보여 줍니다. Construction의 설계·구현 스테이지는 NOT-READY일 때 기본 두 번까지 고쳐서 다시 검토합니다.

> — 출처: [Agents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/06-agents.md)
> — 출처: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 5. 설치와 시작

### 5.1 사전 준비

| 항목 | 내용 |
|---|---|
| 하네스 | 설치하고 로그인한 AI 코딩 도구 하나 |
| 하네스 최소 버전 | Codex CLI 0.145.0, GitHub Copilot CLI 1.0.74, Kiro CLI 2.6.0(Kiro CLI (V2)) 또는 2.24.1(Kiro)입니다. 이 도구들은 `aidlc doctor`가 버전을 확인합니다 |
| Git | Codex CLI와 Cursor에서 필요합니다. Codex CLI는 Git 저장소 안에서만 프로젝트 훅을 찾으므로, 새 폴더라면 `aidlc config` 전에 `git init`을 실행합니다 |
| Bun, Node.js | 네이티브 설치에는 필요 없습니다. 수동 복사 경로에서만 Bun이 필요합니다 |

> — 출처: [Getting Started (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/01-getting-started.md)
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 5.2 설치

README의 한 줄 설치 명령은 `releases/latest` 주소의 설치 스크립트를 바로 셸에 넘깁니다. Kiro 가이드는 스크립트를 먼저 내려받아 실행하는 형태를 보여 줍니다. 아래는 후자입니다.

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

설치 프로그램은 네이티브 `aidlc` 명령과 모든 하네스 런타임을 함께 설치합니다. 릴리스 메타데이터, 실행 파일, 런타임 압축 파일을 게시된 SHA-256 체크섬으로 검증합니다. 설치 후 `aidlc`를 찾지 못하면, macOS·Linux·WSL에서는 설치 프로그램이 알려 주는 PATH 안내를 따릅니다. Windows에서는 터미널이나 IDE를 완전히 종료했다가 다시 엽니다. 이미 열려 있던 창은 설치 전의 PATH를 그대로 쓰기 때문입니다.

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [Getting Started (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/01-getting-started.md)

### 5.3 프로젝트 설정과 첫 실행

프로젝트 루트에서 쓰는 하네스를 지정해 설정하고, 상태를 점검합니다.

```bash
cd /path/to/your-project
aidlc config --harness claude   # claude 자리에 kiro, kiro-v2, codex, cursor, opencode, copilot 중 하나
aidlc doctor
```

`--harness`를 빼고 `aidlc config`를 실행하면 터미널에서 대화형 설정이 시작됩니다. 설정이 끝나면 하네스를 열어 만들 것을 말로 설명합니다.

```bash
# 하네스의 채팅 입력란에 입력합니다(셸 명령이 아닙니다)
/aidlc Build a REST API for inventory management
```

Codex CLI는 `/aidlc` 대신 `$aidlc`를 씁니다. AI-DLC가 요청에서 워크플로를 고르고, 빠진 결정을 묻고, 승인 게이트에서 멈춥니다.

### 5.4 하네스별 설정과 호출

| 하네스 | 설정 명령 | 열기 | 호출 |
|---|---|---|---|
| Claude Code | `aidlc config --harness claude` | `claude` | `/aidlc` |
| Kiro (Kiro IDE 1.1.70 이상 / Kiro CLI 2.24.1 이상, v3 엔진) | `aidlc config --harness kiro` | Kiro IDE에서 프로젝트를 열고 채팅 패널의 에이전트 선택기에서 `aidlc` 선택, 또는 `kiro-cli --v3` | `/aidlc` |
| Kiro CLI (V2) 2.6 이상 | `aidlc config --harness kiro-v2` | `kiro-cli --v2` | `/aidlc` |
| Codex CLI 0.145.0 이상 | `aidlc config --harness codex` | `codex` | `$aidlc` |
| Cursor | `aidlc config --harness cursor` | Cursor를 열거나 `agent` 실행 | `/aidlc` |
| opencode 1.18.29 이상 | `aidlc config --harness opencode` | `opencode` | `/aidlc` |
| GitHub Copilot (CLI 1.0.74 이상 / VS Code 1.130 이상) | `aidlc config --harness copilot` | Copilot CLI 또는 VS Code | `/aidlc` |

### 5.5 모델과 공급자

모델 공급자 설정은 하네스가 맡습니다. 배포된 프로젝트 설정은 사용자가 이미 고른 공급자와 모델을 그대로 둡니다. `aidlc config providers`는 지원하는 프로젝트 화면에서 Amazon Bedrock 설정을 적용하거나, 다른 하네스에는 수동 설정을 기록합니다. Kiro CLI와 Kiro IDE는 모델 접근이 Kiro에 포함되어 있어 공급자 답변이 필요 없습니다. 방법론 자체는 공급자와 무관합니다.

README가 가리키는 권장 모델은 Claude Opus 5.5입니다(2026년 12월 22일 조회한 v2.12.0 기준). AI-DLC는 추론 능력이 좋은 모델에서 가장 잘 동작한다고 설명합니다. Amazon Bedrock 접근이 실패하면 설정한 모델을 활성화하고 AWS 자격 증명과 리전을 확인합니다.

### 5.6 업데이트

```bash
aidlc update
```

업데이트하면 각 프로젝트는 다음에 열 때 새 릴리스를 따라잡고, 진행 중인 작업은 이어집니다. 프로젝트 안에서 `aidlc doctor`를 실행하면 그 프로젝트가 현재 릴리스인지 보입니다.

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [Getting Started (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/01-getting-started.md)
> — 출처: [AI-DLC v2.12.0 릴리스(Release notes)](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 6. Kiro에서 쓰기

### 6.1 Kiro란

Kiro는 AWS의 에이전트형 개발 시스템입니다. 의도를 관리하고, 큰 코드베이스에서 오래 걸리는 작업을 끝내고, 세션마다 학습하는 고급 에이전트로 코드 정합성을 검증합니다. IDE, CLI, 자율 웹 에이전트로 제공됩니다.

> — 출처: [AWS Overview: Kiro](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/machine-learning.html)

### 6.2 요구 사항

| 항목 | 내용 |
|---|---|
| 버전 | Kiro IDE 1.1.70 이상(로그인 필요) 또는 Kiro CLI 2.24.1 이상(`kiro-cli --version`, 로그인 필요). 이 배포가 확인된 가장 오래된 빌드입니다 |
| 채팅 모델 | Claude Opus 5.5. 문서는 약한 모델이 리뷰어 단계와 학습 의식 같은 선택 단계를 건너뛰고 게이트를 서두를 수 있다고 경고합니다. 워크플로를 시작하기 전에 채팅 모델을 Opus 5.5로 맞추라고 안내합니다 |
| Bun | 소스에서 생성한 `dist/` 프로젝션이나 버전 고정 수동 복사 런타임을 쓸 때만 필요합니다. 네이티브 설치는 필요 없습니다 |

### 6.3 설치부터 첫 실행까지

1. 5.2절의 설치 스크립트를 실행합니다. Kiro IDE의 내장 터미널에서 신뢰하지 않은 폴더로 실행하면 Kiro가 먼저 폴더를 신뢰할지 묻습니다. **Trust Folder & Continue**는 자기 프로젝트이거나 직접 확인한 폴더에만 고릅니다. 신뢰하면 그 폴더의 `.kiro` 훅이 컴퓨터에서 명령을 실행하기 때문입니다.
2. 프로젝트 폴더에서 `aidlc config --harness kiro`와 `aidlc doctor`를 실행합니다. 설정이 Kiro용 `.kiro/` 파일을 프로젝트에 투영합니다.
3. Kiro IDE에서는 `your-project/`를 열고 폴더를 신뢰한 뒤 창을 다시 불러옵니다. 채팅 패널의 에이전트 선택기에서 `aidlc`를 고르고 `/aidlc --doctor`를 실행합니다.
4. Kiro CLI에서는 프로젝트 안에서 `kiro-cli --v3`를 실행합니다. `aidlc` 에이전트로 열립니다. Kiro CLI 2.33.0 이상은 처음에 작업 공간을 신뢰할지 묻습니다. 내용을 아는 폴더라면 **Trust, continue**를 고릅니다(Don't trust를 고르면 종료됩니다).

설치할 때 Kiro가 열려 있었다면(Kiro 자체 터미널에서 설치한 경우 포함) Kiro를 완전히 종료하고 다시 엽니다. Kiro는 시작할 때의 PATH를 유지하므로 훅, 에이전트, 다른 터미널이 `aidlc`를 찾지 못합니다. `Developer: Reload Window`로는 충분하지 않습니다.

### 6.4 Kiro에서 달라지는 점

| 항목 | 내용 |
|---|---|
| 승인 게이트와 질문 | Kiro는 번호가 붙은 산문 선택지로 보여 줍니다. 게이트가 언제 뜨는지, 무엇을 묻는지, 사용자가 통제권을 쥔다는 의미는 하네스와 무관하게 같습니다 |
| 하네스 이름 | 2.11.3 이하와 2.11.4 프리뷰(2026-11-04, 2026-11-05)는 두 Kiro 이름을 반대로 읽습니다. 그 릴리스에서는 Kiro가 `--harness kiro-ide`, Kiro CLI (V2)가 `--harness kiro`였고 `kiro-v2`를 알지 못합니다. `--harness kiro-ide`는 그 릴리스와 v2.12.0 모두에서 Kiro를 가리킵니다 |
| `.kiro/` 공유 불가 | Kiro와 Kiro CLI (V2) 배포는 `.kiro/`를 함께 쓸 수 없습니다. Kiro CLI (V2) 프로젝트에서 `aidlc config --harness kiro`를 실행하면 `.kiro/`를 이 배포로 바꿉니다. 터미널에서는 먼저 묻고, `--yes`를 주면 바로 바꿉니다 |
| 수동 복사 | 네이티브 `aidlc`를 설치할 수 없을 때만 씁니다. Kiro는 `runtime/kiro-ide/`를 복사합니다 |

> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

---

## 7. AWS 작업과 맞닿는 단계

AI-DLC는 AWS 서비스 전용 방법론이 아닙니다. 다만 저장소가 정의한 스테이지 중에는 AWS 인프라와 운영을 직접 다루는 것이 있습니다. 이 장은 저장소가 스테이지의 산출물과 담당 에이전트로 적어 둔 것만 옮깁니다. 저장소 문서는 이 과정의 모듈과 AI-DLC 스테이지를 대응시키지 않습니다. 마지막 열은 이 자료가 붙인 안내일 뿐입니다.

| 스테이지 | 담당 | 문서가 적은 산출물 | 이 자료의 관련 모듈 |
|---|---|---|---|
| 1.3 Feasibility & Constraints | `aidlc-architect-agent`(지원: `aidlc-aws-platform-agent`, `aidlc-compliance-agent`) | 타당성 평가, 제약 등록부, RAID 로그 | — |
| 3.4 Infrastructure Design | `aidlc-aws-platform-agent`(지원: `aidlc-devsecops-agent`, `aidlc-compliance-agent`) | 인프라 명세, IaC 설계 | — |
| 4.1 Deployment Pipeline | `aidlc-pipeline-deploy-agent` | CD 구성, 배포 전략, 롤백 런북 | 모듈 13 |
| 4.2 Environment Provisioning | `aidlc-aws-platform-agent`(지원: `aidlc-devsecops-agent`, `aidlc-compliance-agent`) | 환경 목록, 검증 보고서 | 모듈 13 |
| 4.3 Deployment Execution | `aidlc-pipeline-deploy-agent`(지원: `aidlc-developer-agent`) | 배포 로그, 스모크 테스트, 헬스 체크 | 모듈 13 |
| 4.4 Observability Setup | `aidlc-operations-agent` | 대시보드, 경보, SLO 구성 | 모듈 14 |
| 4.5 Incident Response | `aidlc-operations-agent` | SSM 런북, 인시던트 계획, 에스컬레이션 표 | — |
| 4.7 Feedback & Optimization | `aidlc-operations-agent`(지원: `aidlc-aws-platform-agent`) | SLO 보고서, 비용 분석, 피드백 루프 문서 | — |

`Infrastructure` 프로필은 이런 작업에 맞춘 경로입니다. 12개 스테이지를 Standard 깊이로 돌리고, 사용자 대면 제품 절차를 걷어 내 요구 사항, 비기능 요구 사항, 인프라 설계, CI/CD, 배포, 관찰성에 집중합니다. 코드 생성(Code Generation)이 계획 승인(Plan Approval)을 거쳐 IaC를 쓰고, Build and Test가 `terraform validate`나 `cdk synth` 같은 검사를 돌린 뒤에야 Environment Provisioning이 그 IaC를 적용합니다.

> — 출처: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [Agents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/06-agents.md)

---

## 8. 주의점과 한계

| 주의점 | 내용 |
|---|---|
| 생성형 AI는 틀릴 수 있습니다 | README는 생성된 결과물과 비용을 실행에 옮기기 전에 검토하라고 경고합니다 |
| 모델에 따라 의식이 줄어듭니다 | Kiro 가이드는 Opus 5.5가 아닌 약한 모델이 리뷰어 단계와 학습 의식을 건너뛰고 게이트를 서두를 수 있다고 적습니다 |
| 사람 승인을 대신하지 않습니다 | 게이트는 사람이 보낸 실제 메시지가 있어야 통과합니다. 사람이 없는 자동화는 `AIDLC_UNATTENDED=1`을 지정해야 하고, 그러면 승인 게이트는 계속 기다립니다. 이 검사를 낮추는 설정(`AIDLC_SKIP_HUMAN_PRESENCE_GUARD=1`)이 있고, 켜져 있는 동안 AI-DLC가 알려 줍니다 |
| 손으로 고친 코드는 추적되지 않습니다 | Code Generation 뒤에 애플리케이션 코드를 직접 고쳐도 경고가 없습니다. 다시 검토받으려면 `/aidlc --stage <이름>`으로 가장 앞선 영향 받은 스테이지로 돌아갑니다. Unit이 없는 작업(예: bugfix, refactor)은 소스 목록(manifest)이 없어서 직접 고친 코드를 승인 전에 스스로 확인해야 합니다 |
| 폴더를 신뢰하면 훅이 실행됩니다 | Kiro에서 폴더를 신뢰하면 `.kiro` 훅이 명령을 실행합니다. 직접 확인한 폴더에만 신뢰를 줍니다 |
| 프로필에 따라 건너뛰는 단계가 많습니다 | Express는 Ideation, 설계, Unit 분해, 전달 계획, CI를 건너뜁니다. PoC는 5개 스테이지만 돕니다. 건너뛴 스테이지에는 게이트도 없습니다 |
| 팀은 버전을 맞춰야 합니다 | v2.12.0 릴리스 노트에 따르면 원격이나 여러 저장소에 걸친 팀 작업을 2.12에서 시작했다면, 그 작업의 Unit을 맡거나 그 작업을 여는 모든 컴퓨터와 CI 작업은 AI-DLC 2.12 이상이어야 합니다. 릴리스는 스크립트 호환성이 깨진다고 표시했습니다 |
| 릴리스마다 바뀝니다 | 이 문서의 수치와 명령은 v2.12.0 기준입니다 |

문제가 생기면 프로젝트 루트에서 `aidlc doctor`를 먼저 실행합니다. README의 문제 해결 표가 안내하는 대표 증상은 다음과 같습니다.

| 증상 | 조치 |
|---|---|
| `aidlc`를 찾을 수 없음 | Windows는 터미널이나 IDE를 다시 열고, Unix는 설치 프로그램이 알려 준 PATH 안내를 따릅니다 |
| 프로젝트와 런타임 버전 불일치 | `aidlc config`를 실행합니다 |
| Amazon Bedrock 접근 실패 | 설정한 모델을 활성화하고 AWS 자격 증명과 리전을 확인합니다 |
| 플러그인 스테이지가 새로고침 뒤 사라짐 | `/aidlc plugin sync`를 실행합니다 |
| 새로 고친 스킬이 적용되지 않음 | 새 하네스 세션을 시작합니다 |

> — 출처: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — 출처: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — 출처: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — 출처: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — 출처: [AI-DLC v2.12.0 릴리스(Release notes)](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 9. 교재 대비 변경 사항

**이 모듈에는 교재에 대응하는 모듈이 없습니다.** 그래서 교재 기술이 사실과 다른 항목, 동작이 바뀐 항목, 비권장·지원 종료 항목은 없습니다(9.1~9.3은 두지 않았습니다). 이 장은 이 자료가 더한 것(9.4)과 검증하지 못한 것(9.5)만 담습니다.

### 9.4 이 자료에서 더한 점

| 항목 | 이 문서의 위치 |
|---|---|
| AI-DLC의 정의, 용어, AWS가 밝힌 기대 효과 | [1장](#1-ai-dlc-개요) |
| 다섯 단계 33개 스테이지, 담당 에이전트, 산출물, 검증 게이트 | [2.1절](#21-다섯-단계-한눈에-보기) · [2.2절](#22-ideation과-inception-스테이지) · [2.3절](#23-construction과-operation-스테이지) |
| 승인 게이트와 질문 방식, 기록 위치 | [2.4절](#24-승인-게이트) · [2.5절](#25-질문에-답하는-세-가지-방식) · [2.6절](#26-기록이-남는-곳) |
| 11개 워크플로 프로필과 고르는 방법 | [3장](#3-워크플로-프로필) |
| 14개 에이전트 | [4장](#4-에이전트) |
| 설치, 프로젝트 설정, 하네스별 호출, 업데이트 | [5장](#5-설치와-시작) |
| Kiro 사용 방법 | [6장](#6-kiro에서-쓰기) |
| AWS 인프라·운영 스테이지 | [7장](#7-aws-작업과-맞닿는-단계) |
| 주의점과 문제 해결 | [8장](#8-주의점과-한계) |

### 9.5 검증하지 못한 항목

| 항목 | 왜 확인하지 못했는가 |
|---|---|
| AI-DLC Method Definition Paper | README가 링크한 방법 정의 문서는 이 프로젝트의 근거 도메인 허용 목록에 없는 주소에 있어 읽지 않았고 인용하지 않았습니다. 방법론의 원리는 AWS DevOps 블로그 두 편과 저장소 가이드로 한정했습니다 |
| Kiro 공식 사용자 문서 | `docs.aws.amazon.com` 검색에서 AI-DLC 사용 절차를 다루는 Kiro 페이지를 찾지 못했습니다. Kiro 사용 절차는 AI-DLC 저장소의 Kiro 가이드에 있는 것만 실었고, Kiro가 무엇인지는 AWS 개요 문서 한 문장으로 한정했습니다 |
| Claude Code, Codex CLI, Cursor, opencode, GitHub Copilot 개별 가이드 | 하네스별 가이드는 읽지 않았습니다. 5.4절의 표는 README의 하네스 표 범위입니다 |
| Kiro 가이드의 나머지 부분 | Kiro 가이드는 매우 길어서 앞부분(요구 사항, 설치, 첫 실행)만 읽었습니다. Kiro CLI (V2) 절, 훅과 설정의 세부, 문제 해결은 확인하지 못했습니다 |
| 팀 모드(여러 사람·여러 저장소 Construction)의 동작 | v2.12.0 릴리스 노트의 요약과 호환성 안내까지만 읽었습니다. 작업 방식 자체는 다루지 않았습니다 |
| 에이전트·모델 사용 비용 | README는 비용을 검토하라고만 하고 비용 수치나 산정 방법은 적지 않았습니다 |
| 블로그가 말하는 속도·품질 개선의 측정 결과 | 조회한 두 글에는 측정 수치가 없었습니다 |
| 이 문서 이후의 릴리스 | 2026년 12월 22일 이후 저장소가 바뀌었을 수 있습니다. 위의 명령과 수치는 v2.12.0 기준입니다 |

---

수고하셨습니다.
