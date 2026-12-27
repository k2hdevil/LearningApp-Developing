# Module 17: AI-Driven Development Life Cycle (AI-DLC) 🆕
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
## Developing on AWS
---
## Contents
1. [What Is AI-DLC](#1-what-is-ai-dlc)
2. [Phases, Stages, and Approval Gates](#2-phases-stages-and-approval-gates)
3. [Workflow Profiles](#3-workflow-profiles)
4. [Agents](#4-agents)
5. [Installing and Starting](#5-installing-and-starting)
6. [Example 1: Adding a Feature to PollyNote](#6-example-1-adding-a-feature-to-pollynote)
7. [Example 2: Building a New Three-Tier Web Application](#7-example-2-building-a-new-three-tier-web-application)
8. [Before You Approve](#8-before-you-approve)
9. [Changes from the Courseware](#9-changes-from-the-courseware)

> **Notation**
>
> - 🆕 Content that is not in the original instructor deck. Verified against AWS official documentation and a repository that AWS operates.
> - Verified on: December 28, 2026. The AI-DLC release consulted is **v2.12.0** (published December 9, 2026).
> - **This whole module is outside the courseware.** The original instructor deck has no matching module. Every H2 chapter therefore carries a source, and no sentence is included unless a source supports it.
> - The vibe coding explanation in Section 1.5 was written by this material without a basis in AWS documentation, so it has no source line.
> - The examples in Chapters 6 and 7 are scenarios that this material made up for explanation. The stage layout follows the AI-DLC documentation (v2.12.0). The features and checks are examples.
> - The contents of the AI-DLC repository change with each release. The commands, versions, and stage counts in this document are for v2.12.0. Before you use them, check the [release page](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0) and the current documentation in the repository.
---
## 1. What Is AI-DLC

### 1.1 The Definition and How It Proceeds
AI-DLC (AI-Driven Development Life Cycle) is a development methodology that puts AI into every development activity. The AI makes a plan and asks questions. Implementation starts only after a person answers and validates. The pattern repeats for requirements, design, implementation, testing, and deployment. Important decisions stay with people, because only people know the context of the business requirements.

One stage proceeds in this order.

1. The AI produces questions and a draft of the deliverable.
2. A person answers the questions and reviews the draft. The person requests changes where needed and approves when the draft is acceptable.
3. The deliverables and decisions are saved as files in the project repository.
4. The next stage uses the deliverables of the previous stage as its input.

The AWS DevOps Blog introduced the methodology, and the `awslabs/aidlc-workflows` repository implements it in a runnable form. The repository runs inside an AI coding tool. This document calls the AI coding tool that runs AI-DLC the **harness**. The supported harnesses are Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, and GitHub Copilot.

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 1.2 How It Differs from Other Ways of Developing
The AWS DevOps Blog describes existing development methods as long, human-driven processes. It says product owners, developers, and architects spend much of their time on planning, meetings, and other SDLC rituals. AI-DLC reworks this structure around AI. The activities stay the same, but who leads them and what they are called change.

| Item | Existing development | AI-DLC |
|---|---|---|
| Who leads | People plan and lead | The AI creates the work plan and asks questions, and people validate. People make the important decisions |
| Work cycle | Sprint | Bolt. A shorter cycle measured in hours or days instead of weeks |
| Unit of work | Epic | Unit of Work (Unit for short) |
| Team collaboration | Much of the work is done separately | While the AI handles routine tasks, the team gathers to validate the AI's questions and proposals (Mob) |

AI-DLC saves plans, requirements, and design artifacts in the project repository, so work continues across sessions.

The blog divides the existing ways of using AI into two approaches. AI-DLC starts from the judgment that both produced unsatisfactory results in speed and quality.

| Approach | Description |
|---|---|
| AI-assisted development | The AI helps with individual tasks such as documentation, code completion, and testing |
| AI-autonomous development | The AI is expected to generate an entire application from requirements alone, without human intervention |
| AI-DLC | The AI leads planning and questioning across the whole development process, and people validate before implementation |

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 1.3 Terms
AI-DLC renames some Agile terms. This table collects the terms that appear most often in this module.

| Term | Meaning |
|---|---|
| Intent | One piece of work that runs the life cycle once |
| Unit of Work (Unit) | The unit of work that replaces the epic. Construction builds Units one at a time |
| Bolt | The work cycle that replaces the sprint |
| Mob Elaboration | A ritual in Inception where the whole team validates the AI's questions and proposals |
| Mob Construction | A ritual in Construction where the team settles technical decisions and architecture choices on the spot |
| Approval gate | The point at the end of a stage where a person reviews the result and must approve before the next stage starts |
| Workflow profile (scope) | The setting that decides which stages run and at what depth. Workflow profile is the user-facing term and scope is the engine-side term |

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

### 1.4 The Benefits AWS Describes
The blog lists five expected benefits. The table below gives the blog's claims. The article we consulted contains no measured results or figures.

| Item | The blog's description |
|---|---|
| Velocity | The AI quickly generates and refines requirements, stories, designs, code, and tests, so work that took weeks can finish in hours or days |
| Innovation | The time freed by the AI doing the heavy lifting lets builders explore creative solutions |
| Quality | Continuous clarification means the team builds exactly what it intends, and the AI applies the organization's coding practices, design patterns, and security requirements consistently |
| Market Responsiveness | Short development cycles let the team respond quickly to the market and to user feedback |
| Developer Experience | The AI takes over repetitive tasks so developers can focus on core problem solving |

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 1.5 How It Differs from Vibe Coding
*This section is explained by this material without a basis in AWS documentation. The statements about vibe coding carry no source line (see Section 9.5).*

Vibe coding is a term that Andrej Karpathy introduced in February 2025. It refers to a way of developing where you describe what you want to the AI in words, accept the generated code without reading it closely, and, when an error appears, paste the message back in and repeat until it works. AI-DLC also has the AI write the code. The difference is where a person checks and what the person checks.

| Item | Vibe coding | AI-DLC |
|---|---|---|
| How it proceeds | You state what you want as a prompt and repeat while checking the result right away | You go through fixed stages in order. The AI asks first and drafts, and a person approves |
| Code review | If it runs, you may move on without reading the code closely | At each stage a person reviews and approves the deliverables and code before the next stage starts |
| Requirements | Settled on the fly during the conversation and kept only in the chat history | Written as a requirements document and approved before implementation |
| Handling errors | You paste the error message back in and repeat until it is fixed | You trace the cause against the requirements and test criteria and verify in the Build and Test stage |
| Testing | Often limited to running it yourself | The Build and Test stage writes and runs tests. The level depends on the test strategy of the profile |
| Records and traceability | Little remains beyond the chat history | Deliverables, decisions, and approval history remain as files in the repository |
| Best fit | Small prototypes, one-off scripts, exploring ideas | Software that several people build and maintain, and projects that must keep a record of their reasons |
| Speed and overhead | Quick to start, with almost no procedure | Approvals and documents take time. A profile can reduce the procedure |

The two are not opposing methods. Vibe coding is convenient for checking an idea quickly, and AI-DLC fits when a team has to understand and maintain the result. If you use AI-DLC but keep approving without reading the deliverables, saying "it works, so it is fine," you are in practice no different from vibe coding.

---

## 2. Phases, Stages, and Approval Gates

### 2.1 The Five Phases at a Glance
The blog presents three phases: Inception, Construction, and Operations. Repository v2.12.0 adds Initialization and Ideation in front and defines five phases and 33 stages.

| Phase | Numbers | Stages | What it does |
|---|---|---|---|
| Initialization | 0.1 to 0.3 | 3 | Prepares the workspace and initializes state. Passes automatically with no approval gate |
| Ideation | 1.1 to 1.7 | 7 | Captures the intent, checks feasibility, defines scope, and gets approval to proceed |
| Inception | 2.1 to 2.9 | 9 | Analyzes the codebase, organizes requirements, designs, splits the work into Units, and plans delivery |
| Construction | 3.1 to 3.7 | 7 | Builds design, implementation, and tests in slices that can be reviewed |
| Operation | 4.1 to 4.7 | 7 | Sets up the deployment pipeline, environments, observability, and the feedback loop |

The phases run in order. At each boundary (Ideation to Inception, Inception to Construction, Construction to Operation), a verification gate automatically checks traceability. It looks for missing links, deliverables that nothing uses, and content that does not match. If verification fails, AI-DLC asks the person whether to continue or go back and fix the problem. Approving the last Operation stage (4.7) ends the workflow.

> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 2.2 The 33 Stages
The names in the Lead column are short forms of `aidlc-<name>-agent`. Chapter 4 describes the agents (see [Chapter 4](#4-agents)). In the Runs column, `Conditional` means the stage can be skipped depending on the workflow profile, the project type, and the plan.

**Ideation**

| No. | Stage | Lead | Produces | Runs |
|---|---|---|---|---|
| 1.1 | Intent Capture & Framing | Product | Intent statement, stakeholder map | Always |
| 1.2 | Market Research | Product | Competitive analysis, build-versus-buy decision | Conditional |
| 1.3 | Feasibility & Constraints | Architect | Feasibility assessment, constraint register, RAID log | Conditional |
| 1.4 | Scope Definition | Product | Scope definition, intent backlog | Always |
| 1.5 | Team Formation | Delivery | Team assessment, mob formation plan | Conditional |
| 1.6 | Rough Mockups | Design | Wireframes, user flows | Conditional |
| 1.7 | Approval & Handoff | Delivery | Initiative brief, decision log | Always |

**Inception**

| No. | Stage | Lead | Produces | Runs |
|---|---|---|---|---|
| 2.1 | Reverse Engineering | Developer | 9 artifacts that analyze the existing code | Projects with existing code |
| 2.2 | Practices Discovery | Pipeline Deploy | The team's practices and rules, with evidence | Conditional |
| 2.3 | Requirements Analysis | Product | Requirements document | Always |
| 2.4 | User Stories | Product | User stories, personas | User-facing features |
| 2.5 | Refined Mockups | Design | High-fidelity mockups, interaction spec | UI projects |
| 2.6 | Domain Design | Architect | Component list, design decision records (ADRs) | Per the execution plan |
| 2.7 | Units Generation | Architect | Unit list, Unit dependency graph (DAG), Unit-to-story map | Always |
| 2.8 | Contract Design | Architect | Contract summary | Conditional |
| 2.9 | Delivery Planning | Delivery | Bolt plan, team allocation, risk and sequencing rationale, external dependency map | Always |

**Construction**

| No. | Stage | Lead | Produces | Runs |
|---|---|---|---|---|
| 3.1 | Functional Design | Architect | Entities, rules, functional spec | Per Unit, conditional |
| 3.2 | NFR Requirements | Architect | Performance, security, scalability, reliability, and observability non-functional requirements | Per Unit, conditional |
| 3.3 | NFR Design | Architect | Non-functional design specifications | Per Unit, conditional |
| 3.4 | Infrastructure Design | AWS Platform | Infrastructure specifications, IaC designs | Per Unit, conditional |
| 3.5 | Code Generation | Developer | Application code and code documentation | Per Unit, always |
| 3.6 | Build and Test | Quality | Test results, quality report | Always, once at the end |
| 3.7 | CI Pipeline | Pipeline Deploy | CI configuration, quality gates | Conditional, once at the end |

**Operation**

| No. | Stage | Lead | Produces | Runs |
|---|---|---|---|---|
| 4.1 | Deployment Pipeline | Pipeline Deploy | CD configuration, deployment strategy, rollback runbook | Conditional |
| 4.2 | Environment Provisioning | AWS Platform | Environment inventory, validation report | Conditional |
| 4.3 | Deployment Execution | Pipeline Deploy | Deployment log, smoke tests, health checks | Conditional |
| 4.4 | Observability Setup | Operations | Dashboards, alarms, SLO configuration | Conditional |
| 4.5 | Incident Response | Operations | SSM runbooks, incident plan, escalation matrix | Conditional |
| 4.6 | Performance Validation | Quality | Load test results, NFR validation matrix | Conditional |
| 4.7 | Feedback & Optimization | Operations | SLO report, cost analysis, feedback loop document | Conditional |

Construction repeats 3.1 to 3.5 for each Unit and runs 3.6 and 3.7 once after all Units are built. For new standalone work that has Units and produces source, the default is to build one Unit at a time in order. When a Unit finishes its design and code generation, a person approves it, and then the next Unit starts. A failure in Construction always stops the workflow, even in autonomous mode.

> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.3 Approval Gates and How to Answer Questions
Every stage except the three Initialization stages ends with an approval gate. The default choices are two.

| Choice | Behavior |
|---|---|
| Approve | Records the stage as complete and moves to the next stage |
| Request Changes | You write your feedback, the agent revises, and the gate appears again |

If you request changes three or more times on the same stage, an "Accept as-is" choice is added. It approves the document as it stands and moves on. When you approve, you can answer in plain words instead of typing the choice name exactly. A gate passes only when a real message from a person arrives. The agent cannot answer for you. In Construction, choosing "Continue automatically" lets the ordinary completion checkpoints pass on their own. Plan Approval and every failure still stay with the person.

When a stage needs input from a person, the agent writes its questions to a file and asks how you want to answer. Once you choose, later stages in the same piece of work reuse the choice.

| Mode | Description |
|---|---|
| Guide me | The agent asks the questions one at a time (or in groups) in conversation and records the answers |
| I'll edit the file | You open the question file, write the answers yourself, and say when you are done |
| Chat | You talk freely, and the agent extracts the decisions and writes them back into the question file |

> — Source: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.4 Where the Records Live
Everything AI-DLC creates collects under the `aidlc/` directory at the project root. It is separate from the harness engine directory (`.kiro/` for Kiro), and `aidlc/` is the place people open and read.

| Path | Content |
|---|---|
| `aidlc/spaces/<space>/memory/` | How the team works (rules). Meant to be committed |
| `aidlc/spaces/<space>/knowledge/` | Domain knowledge and standards that the agents read |
| `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/` | The record of one piece of work. Deliverables pile up in folders by phase |
| `aidlc-state.md` in the intent folder | Where this work stands in the life cycle |
| `audit/` in the intent folder | Decision history. Every decision is traced |

A space holds one team's intents, knowledge, and practices. Most teams use only `default`.

> — Source: [Spaces and Intents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/03-spaces-and-intents.md)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 3. Workflow Profiles

AI-DLC does not push every task through the same life cycle. It provides a workflow profile for each kind of work, such as a large feature, a quick bug fix, or an infrastructure change. The blog describes this design as the principle of avoiding a hard-wired fixed workflow. It gives the examples that a simple defect fix does not need elaborate requirements analysis, and an infrastructure migration does not need domain modeling.

### 3.1 The 11 Profiles
The stage count excludes the 3 Initialization stages, and the denominator 30 is everything that remains. A conditional stage is skipped when its condition does not hold.

| Profile | Use when | Stages | Depth | Start command |
|---|---|---|---|---|
| Feature | A production feature that uses the complete life cycle | 30 / 30 | Standard | `/aidlc feature` |
| Enterprise | Regulated or high-assurance work with full traceability | 30 / 30 | Comprehensive | `/aidlc enterprise` |
| MVP | A first product increment without Operation | 20 / 30 | Standard | `/aidlc mvp` |
| Classic | The previous version's procedure. Runs Inception and Construction and ends at Build and Test | 15 / 30 | Standard | `/aidlc classic` |
| Express | The lightest path from requirements to code and tests | 7 / 30 | Minimal | `/aidlc express` |
| Proof of concept | Testing feasibility with the smallest implementation | 5 / 30 | Minimal | `/aidlc poc` |
| Bugfix | A focused fix and regression test for a defect with a known cause | 6 / 30 | Minimal | `/aidlc bugfix` |
| Refactor | Internal improvement that does not change behavior | 7 / 30 | Minimal | `/aidlc refactor` |
| Infrastructure | Environments, IaC, deployment foundations, and cost work | 12 / 30 | Standard | `/aidlc infra` |
| Security patch | A CVE or a narrowly scoped vulnerability response | 7 / 30 | Minimal | `/aidlc security-patch` |
| Workshop | A facilitator-led training or group session. Tests are Minimal | 23 / 30 | Standard | `/aidlc workshop` |

Depth and test strategy each have three levels: `minimal`, `standard`, and `comprehensive`. The `--depth` and `--test-strategy` options adjust them separately within a profile. These adjustments do not turn one profile into another.

> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)

### 3.2 How to Choose a Profile
You do not need to memorize the profile names. Describe the work in words, and AI-DLC proposes a profile that fits and asks you to confirm the stage route before it starts. If no profile fits, it offers the adaptive composer. The composer proposes a tailored stage route and waits for approval.

```bash
# Type these in the harness chat input (they are not shell commands)
/aidlc Fix the login timeout bug
/aidlc Build a regulated payment approval service
/aidlc compose "harden the deployment pipeline and add observability"
```

The documentation recommends a small profile for a small change. For a small, well-understood change, start with `express` (or `bugfix` for a known bug) instead of a profile such as `feature` that runs every stage, and add only the one stage you want. A stage added with `--add` applies only to the plan of this piece of work.

The cautions the documentation gives for choosing a profile are as follows.

| Profile | The documentation's caution |
|---|---|
| Express | Do not choose it for work that is ambiguous, spans teams, is regulated, or is heavy on architecture. It is fast because it deliberately removes those decision points |
| Proof of concept | It is evidence for a later decision and is not a production-readiness profile |
| Refactor | If user-visible behavior changes, use Feature |
| Security patch | For a broader security or compliance program, use Enterprise |
| Classic | If the problem itself is unclear and needs market research or feasibility analysis, use Feature or Enterprise |

> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)

---

## 4. Agents

Instead of dozens of narrow specialists, AI-DLC uses 11 domain agents that work across many stages and phases. More narrow specialists would bring back waterfall-style handoff chains, and information leaks at every agent boundary. When one agent covers several stages, it carries the context forward unchanged. The documentation explains this as the same idea as a human mob, where 3 to 5 people cover a feature from start to finish. There are 14 agents in all.

| Group | Agent | Area |
|---|---|---|
| Domain expert | `aidlc-product-agent` | Requirements, user stories, scope, market research |
| Domain expert | `aidlc-design-agent` | UX/UI, wireframes, accessibility |
| Domain expert | `aidlc-delivery-agent` | Team formation, capacity planning, delivery sequencing |
| Domain expert | `aidlc-architect-agent` | Domain design, non-functional requirements, component decomposition. Involved in the most stages (10 across 3 phases) |
| Domain expert | `aidlc-aws-platform-agent` | AWS infrastructure, CDK/CloudFormation, cost optimization |
| Domain expert | `aidlc-compliance-agent` | Regulatory checks, data classification, risk assessment (support only) |
| Domain expert | `aidlc-devsecops-agent` | Threat modeling, security scanning, DevSecOps pipelines (support only) |
| Domain expert | `aidlc-developer-agent` | Code implementation, code analysis, data modeling |
| Domain expert | `aidlc-quality-agent` | Test strategy, test generation, performance validation |
| Domain expert | `aidlc-pipeline-deploy-agent` | CI/CD pipelines, deployment strategy, release execution |
| Domain expert | `aidlc-operations-agent` | Observability, incident response, SLO tracking, feedback loop |
| Reviewer | `aidlc-product-lead-agent` | Completeness, business alignment, and testability of requirements, stories, and UX deliverables |
| Reviewer | `aidlc-architecture-reviewer-agent` | Soundness and feasibility of technical design, broken cross-references, unreachable NFR targets |
| Composer | `aidlc-composer-agent` | Builds an adaptive workflow route (called only on request) |

Support-only agents take part only when the collaborators setting is on, and that setting is on by default only in `enterprise`. When it is off, each stage runs with its lead agent alone.

Reviewers do not produce deliverables. They review a stage's result in an independent subagent and leave a READY or NOT-READY verdict with findings. A reviewer does not fix the deliverable and does not block the workflow. A person always makes the final decision.

> — Source: [Agents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/06-agents.md)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 5. Installing and Starting

This chapter assumes Kiro as the harness. Kiro is an agentic development system from AWS, available as an IDE, a CLI, and an autonomous web agent. For a fuller introduction, see section 6.5 of Module 3.

### 5.1 Prerequisites

| Item | Content |
|---|---|
| Harness | Kiro IDE 1.1.70 or later (sign-in required) or Kiro CLI 2.24.1 or later (`kiro-cli --version`, sign-in required). This is the oldest build that the distribution has been confirmed on |
| Chat model | Claude Opus 5.5. The guide tells you to set the chat model to Opus 5.5 before you start a workflow. Problems with weaker models are in [Chapter 8](#8-before-you-approve) |
| Bun, Node.js | Not needed for the native install |

> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [AWS Overview: Kiro](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/machine-learning.html)

### 5.2 Installation
The one-line install command in the README pipes the install script straight into the shell. The Kiro guide shows a form that downloads the script first and then runs it. The block below is the latter.

```bash
# macOS, Linux, WSL: download the install script, then run it
tmp="$(mktemp -d)"
curl -fsSL \
  https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh \
  -o "$tmp/install.sh"
sh "$tmp/install.sh"
rm -rf "$tmp"
```

On Windows, run `irm https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.ps1 | iex` in PowerShell. Running it in an elevated PowerShell prints a warning, and the guide tells you to use a normal PowerShell window.

The installer installs the native `aidlc` command and all harness runtimes together. It verifies the release metadata, the executable, and the runtime archive against published SHA-256 checksums. If Kiro was open during installation (including an install from Kiro's own terminal), quit Kiro completely and open it again. Kiro keeps the PATH from when it started, so it cannot find `aidlc` otherwise.

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)

### 5.3 Project Setup and First Run
In the project folder, set the harness and check the status.

```bash
cd /path/to/your-project
aidlc config --harness kiro
aidlc doctor
```

The setup projects the `.kiro/` files for Kiro into the project. The steps below are for Kiro IDE.

1. Open the project folder in Kiro IDE, trust the folder, and reload the window.
2. In the chat panel, choose `aidlc` in the agent selector.
3. Describe what you want to build in words.

```bash
# Type this in the harness chat input (it is not a shell command)
/aidlc Build a REST API for inventory management
```

In Kiro CLI, run `kiro-cli --v3` inside the project, and it opens with the `aidlc` agent. After that, AI-DLC picks a workflow from the request, asks for the missing decisions, and stops at the approval gates.

> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 5.4 What to Know About Kiro

| Item | Content |
|---|---|
| Folder trust | If you run from Kiro IDE's built-in terminal in a folder you have not trusted, Kiro first asks whether to trust the folder. Choose **Trust Folder & Continue** only for your own project or a folder you checked yourself. Once you trust it, the `.kiro` hooks in that folder run commands on your computer |
| How gates look | Kiro shows choices as numbered prose. When a gate appears and what it asks are the same on every harness |
| `.kiro/` cannot be shared | The Kiro and Kiro CLI (V2) distributions cannot share `.kiro/`. Running `aidlc config --harness kiro` in a Kiro CLI (V2) project replaces `.kiro/` with this distribution. A terminal asks first |
| Updates | After you run `aidlc update`, each project catches up to the new release the next time you open it, and open work carries on |

Other harnesses such as Claude Code, Codex CLI, and Cursor are set up with `aidlc config --harness <name>`. Codex CLI uses `$aidlc` instead of `/aidlc`. For each harness's minimum version and how to invoke it, check the harness table in the [repository README](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md).

> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [AI-DLC v2.12.0 Release (Release notes)](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 6. Example 1: Adding a Feature to PollyNote

In Module 2, PollyNote is an application where users authenticate with Amazon Cognito, load the web UI from Amazon S3, create, edit, and delete notes through Amazon API Gateway and AWS Lambda, store them in Amazon DynamoDB, and have speech generated by Amazon Polly. Suppose you add one small feature to this working application with AI-DLC. The feature is **marking a note as a favorite and viewing only the favorite notes**.

### 6.1 Choosing the Profile
The requirements are clear and the change is small, so start with the lightest profile, `express`. This is the kind of work the documentation recommends `express` for. It is a path that goes through requirements, code generation, and tests to a conditional deploy, with no design stages and no reviewers.

```bash
# Type this in the harness chat input (it is not a shell command)
/aidlc express Add a favorite mark to notes and create a list that shows only the favorite notes
```

> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

### 6.2 Stages You Pass Through and What to Check Before Approving
The stages that `express` runs are Initialization, conditional Reverse Engineering, Requirements Analysis, Code Generation, Build and Test, and the conditional Deployment Pipeline, Deployment Execution, and Observability Setup. Code plan approval is off, so the plan is announced in one line and built as written. You can ask to review the plan first.

| Stage | What happens in PollyNote | What to check before approving |
|---|---|---|
| 0.1 to 0.3 Initialization | Prepares the workspace. Passes automatically with no approval | Nothing |
| 2.1 Reverse Engineering (conditional) | Reads the existing PollyNote code and organizes its structure and dependencies | Did it find every note-handling Lambda function, the DynamoDB table, and the web UI files |
| 2.3 Requirements Analysis | Writes the favorites requirements. This path has no design stages, so you settle the behavior and the completion criteria here | For marking, unmarking, and viewing the list, is there a criterion that separates pass from fail. Is there a condition that other users' notes cannot be changed |
| 3.5 Code Generation | Changes the Lambda functions, an attribute on the DynamoDB item, and the web UI | Did you read the generated code. Does it avoid colliding with creating, editing, and deleting notes. Are there no secret values in the code |
| 3.6 Build and Test | Creates and runs tests for the favorites feature | Are there both normal cases and failure cases. Can another person reproduce the same result |
| 4.1, 4.3, 4.4 (conditional) | Organizes the deployment steps, deploys, and sets up observability. PollyNote deploys with AWS SAM (Module 2) | Is the rollback method written down. After deployment, did a log of confirming the behavior remain |

Because there are no design stages or reviewers, a person has to check the requirements and the generated code more carefully.

> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

### 6.3 Lighter and Heavier
- If you want to keep a design document, add one stage to `express`. `--add` applies only to the plan of this piece of work and leaves the other settings as they are.

  ```bash
  # Type this in the harness chat input (it is not a shell command)
  /aidlc express --add functional-design Add a favorite mark to notes
  ```

- If the feature grows, change the profile. When a production feature such as note sharing needs the full life cycle, use `feature`.
- If it is an experiment you will build once and throw away, `poc` fits. Use it only as evidence for a later decision, and do not treat it as a production-readiness profile.

> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

---

## 7. Example 2: Building a New Three-Tier Web Application

Suppose you build a typical web application from scratch, split into a web tier (screens), an application tier (API and business rules), and a data tier (database). The example is a **library book loan management web application**.

### 7.1 Choosing the Profile
This is the first increment of a new product, so `mvp` fits. The documentation describes `mvp` as the profile for a real first product increment without the Operation phase. It goes through the whole design and build path of Inception and Construction at Standard depth.

```bash
# Type this in the harness chat input (it is not a shell command)
/aidlc mvp Build a library book loan management web application as three tiers: web, application, and database
```

This is a new project, so stage 2.1 Reverse Engineering, which analyzes existing code, is skipped.

> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)

### 7.2 Stages You Pass Through and What to Check Before Approving
`mvp` runs 4 of the 7 Ideation stages (1.1, 1.3, 1.4, 1.6) and all of Inception and Construction. The table below picks the stages most relevant to the three-tier structure.

| Stage | What happens in the three-tier application | What to check before approving |
|---|---|---|
| 1.1 Intent Capture & Framing | Organizes the problem to solve and the success criteria. Example: manage loan status on the web instead of a paper ledger | Is the problem written in one sentence. Is there a way to measure success |
| 1.4 Scope Definition | Decides what to build this time and what to leave out | Is the excluded scope written down |
| 1.6 Rough Mockups | Sketches screens such as the loan list and the loan request | Does the screen flow match the requirements |
| 2.3 Requirements Analysis | Organizes functional and non-functional requirements | Does each requirement have a criterion that separates pass from fail |
| 2.4 User Stories | Writes user stories and personas. Example: member, librarian | Is there a story for each role |
| 2.6 Domain Design | Splits the components into the web, application, and data tiers and records the design decisions | Are the boundaries between tiers clear. Are the alternatives compared and the reason for the choice written down |
| 2.7 Units Generation | Splits the work into Units. Example: member authentication, book management, loan management | Are there no circular dependencies between Units. Can each Unit be tested on its own |
| 2.8 Contract Design (conditional) | Organizes the contracts at the boundaries between Units. Example: the API that the web tier calls, and the form of requests the application tier makes to the data tier | Do the descriptions on the calling side and the receiving side match |
| 3.1 Functional Design | Designs entities and rules. Example: loan period, no duplicate loan of the same book | Do the rules match the requirements |
| 3.2, 3.3 NFR Requirements, NFR Design | Sets and designs the performance, security, and scalability goals | Do the goals have figures and a way to measure them |
| 3.4 Infrastructure Design | Designs AWS resources such as the network, the load balancer, compute, and the database | Are there reasons for choosing each service, a cost estimate, IAM permissions that grant only what is needed, and a way to delete the resources |
| 3.5 Code Generation | Generates code for each Unit | Did you read and understand the code. Are there no secret values in the code |
| 3.6 Build and Test | Creates and runs unit and integration tests | Are there both normal cases and failure cases |
| 3.7 CI Pipeline | Automates builds and tests | Is there a quality gate that blocks a merge when tests fail |

Construction runs 3.1 to 3.5 one Unit at a time, and a person approves each Unit when it finishes. The last two stages (3.6 and 3.7) run once after all Units are done.

### 7.3 To Go as Far as Deployment
`mvp` has no Operation phase, so the 4.x stages that create AWS environments and deploy do not run. The profile stops at the infrastructure design in 3.4. To use AI-DLC through deployment and operations, choose `feature`, which uses the full life cycle from the start. The documentation says to move to `feature` or `enterprise` when the product needs operations and the full feedback life cycle.

> — Source: [Scopes, Depth, and Test Strategy (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/05-scopes-and-depth.md)
> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

---

## 8. Before You Approve

### 8.1 Approval Means You Own the Content
In AI-DLC, a person reviews and approves the result at every stage. The README warns that generative AI can be wrong and tells you to review the generated results and the cost before acting on them. Do not approve a deliverable you do not understand. For the parts you do not know, ask the AI for its reasons and alternatives. If you keep approving without reading the deliverables, the premise of AI-DLC, that a person validates before implementation, is gone, and the work is no different from the vibe coding in [Section 1.5](#15-how-it-differs-from-vibe-coding).

Check the following before you press approve.

| Check | Question |
|---|---|
| Requirements | Is there a criterion (with figures) that separates pass from fail |
| Design | Are the reason for the choice and the alternatives that were compared written down |
| Cost | Is there a cost estimate, and is there a way to delete the resources you created after the exercise |
| Permissions | Does the IAM policy allow only the actions that the task needs |
| Secret values | Are there no access keys or passwords in the code or the deliverables. A workload that runs on AWS can use the temporary credentials of an IAM role |
| Reproducibility | Can another person follow the same steps and get the same result |

The AWS documentation tells you to grant only the permissions required to perform a task in IAM policies. It also explains that for a workload running on an AWS compute service (such as Amazon EC2 or AWS Lambda), the AWS SDK discovers and uses the temporary credentials of an IAM role, so you do not need to distribute the long-term credentials of an IAM user.

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

### 8.2 Limits to Know

| Caution | Content |
|---|---|
| Rituals shrink with weaker models | The Kiro guide says a model weaker than Opus 5.5 can skip the reviewer stages and the learning ritual and hurry through gates |
| It does not replace human approval | A gate passes only with a real message from a person. Automation with no person present must set `AIDLC_UNATTENDED=1`, and the approval gates then keep waiting |
| Code you edit by hand is not tracked | Editing application code yourself after Code Generation produces no warning. To get it reviewed again, go back to the earliest affected stage with `/aidlc --stage <name>` |
| Trusting a folder runs hooks | Follow the guidance in [Section 5.4](#54-what-to-know-about-kiro) |
| Many stages are skipped depending on the profile | Express skips Ideation, design, Unit decomposition, delivery planning, and CI. A skipped stage has no gate either |
| Teams must match versions | According to the v2.12.0 release notes, if team work across remotes or several repositories was started on 2.12, every computer and CI job that takes a Unit of that work or opens it must run AI-DLC 2.12 or later |

When something goes wrong, run `aidlc doctor` at the project root first. The typical symptoms in the README's troubleshooting table are as follows.

| Symptom | Action |
|---|---|
| `aidlc` not found | On Windows, reopen the terminal or IDE. On Unix, follow the PATH guidance the installer printed |
| Project and runtime versions do not match | Run `aidlc config` |
| Amazon Bedrock access fails | Enable the configured model and check your AWS credentials and Region |

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — Source: [AI-DLC v2.12.0 Release (Release notes)](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 9. Changes from the Courseware

**This module has no matching module in the courseware.** There are therefore no items where the courseware differs from fact, no changed behavior, and no discouraged or end-of-support items (9.1 to 9.3 are not included). This chapter holds only what this material adds (9.4) and what we could not verify (9.5).

### 9.4 Items This Material Adds

| Item | Where in this document |
|---|---|
| The definition of AI-DLC, how it differs from existing development and from vibe coding, its terms, and the benefits AWS describes | [Chapter 1](#1-what-is-ai-dlc) |
| Five phases with 33 stages, responsible agents, artifacts, verification gates, approval gates, question modes, and where records live | [Chapter 2](#2-phases-stages-and-approval-gates) |
| The 11 workflow profiles and how to choose one, and the 14 agents | [Chapter 3](#3-workflow-profiles) · [Chapter 4](#4-agents) |
| Installation, project setup, and how to use Kiro | [Chapter 5](#5-installing-and-starting) |
| Examples of adding a PollyNote feature and building a new three-tier web application | [Chapter 6](#6-example-1-adding-a-feature-to-pollynote) · [Chapter 7](#7-example-2-building-a-new-three-tier-web-application) |
| Checks before approving, limits, and troubleshooting | [Chapter 8](#8-before-you-approve) |

### 9.5 Items We Could Not Verify

| Item | Why we could not verify it |
|---|---|
| Vibe coding explanation | The AI-DLC documentation and the AWS blog do not define vibe coding or compare it with AI-DLC, and we could not find a definition in this project's allowed source domains. At the user's request, Section 1.5 explains it without a source. We confirmed in outlets outside AWS (MIT Technology Review, Britannica) that Karpathy introduced the term in February 2025, but they are outside the allowed list, so we did not cite them |
| The features and checks in the Chapter 6 and 7 examples | The favorites feature, the book loan management application, and the questions to ask before approving are scenarios this material made up for explanation. What we verified in the documentation is the stage layout of each profile |
| AI-DLC Method Definition Paper | The method definition document that the README links is at an address outside this project's allowed source domains, so we did not read or cite it. The principles of the methodology are limited to the AWS DevOps Blog and the repository guides |
| Official Kiro user documentation | A search of `docs.aws.amazon.com` found no Kiro page that covers the AI-DLC procedure. For the Kiro procedure we included only what is in the Kiro guide of the AI-DLC repository, and what Kiro is stays limited to one sentence from the AWS overview document |
| Individual guides for Claude Code, Codex CLI, Cursor, opencode, and GitHub Copilot | We did not read the per-harness guides. Section 5.4 gives only the form of the setup command for these harnesses, within the scope of the README |
| The rest of the Kiro guide | The Kiro guide is very long, and we read only the first part (requirements, installation, first run). We did not check the Kiro CLI (V2) section, the hook and settings details, or the troubleshooting |
| Behavior of team mode (multi-person, multi-repository Construction) | We read only as far as the summary and compatibility notes in the v2.12.0 release notes. We did not cover how the work proceeds |
| Cost of using the agents and models | The README only says to review the cost and gives no figures or estimation method |
| Measured results for the speed and quality gains the blog describes | The article we consulted contains no measured figures |
| Releases after this document | The repository may have changed after December 28, 2026. The commands and figures above are for v2.12.0. A pre-release (2.12.1 preview) was published in the repository the same day, and we did not read it |
