# Module 17: AI-Driven Development Life Cycle (AI-DLC) 🆕

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

## Developing on AWS

---

## Contents

1. [Overview of AI-DLC](#1-overview-of-ai-dlc)
2. [Phases and Approval Gates](#2-phases-and-approval-gates)
3. [Workflow Profiles](#3-workflow-profiles)
4. [Agents](#4-agents)
5. [Installing and Starting](#5-installing-and-starting)
6. [Using AI-DLC with Kiro](#6-using-ai-dlc-with-kiro)
7. [Stages That Touch AWS Work](#7-stages-that-touch-aws-work)
8. [Cautions and Limits](#8-cautions-and-limits)
9. [Changes from the Courseware](#9-changes-from-the-courseware)

> **Notation**
>
> - 🆕 Content that is not in the original instructor deck. Verified against AWS official documentation and a repository that AWS operates.
> - Verified on: December 22, 2026. The AI-DLC release consulted is **v2.12.0** (published December 9, 2026).
> - **This whole module is outside the courseware.** The original instructor deck has no matching module. Every H2 chapter therefore carries a source, and no sentence is included unless a source supports it.
> - The contents of the AI-DLC repository change with each release. The commands, versions, and stage counts in this document are for v2.12.0. Before you use them, check the [release page](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0) and the current documentation in the repository.

---

## 1. Overview of AI-DLC

### 1.1 What AI-DLC Is

AI-DLC (AI-Driven Development Life Cycle) is a methodology that structures AI-assisted software development into repeatable, traceable phases. It originated from the AWS AI-DLC methodology, and the `awslabs/aidlc-workflows` repository implements it. The repository keeps one harness-neutral core and runs it inside the AI coding tool a developer already uses. The supported tools are Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, and GitHub Copilot. This document calls the AI coding tool that runs AI-DLC the **harness**.

The AWS DevOps Blog describes the problem AI-DLC addresses as the limits of two existing approaches.

| Approach | Description |
|---|---|
| AI-assisted development | AI helps with individual tasks such as documentation, code completion, and testing |
| AI-autonomous development | AI is expected to generate an entire application from requirements with no human involvement |

The blog states that both approaches produced unsatisfactory results in speed and quality, and that AI-DLC targets this gap. The core principle works like this.

1. AI creates a plan, asks questions to gain context, and implements only after a human validates.
2. This pattern repeats for every development activity.
3. AI defers critical decisions to humans, because only humans have the context of the business requirements.

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 1.2 Terms

AI-DLC replaces some familiar Agile terms. This table collects the terms that the blog and the repository documentation use.

| Term | Meaning |
|---|---|
| Bolt | The work cycle that replaces the sprint. It is shorter and more intense, measured in hours or days rather than weeks |
| Unit of Work | The work unit that replaces the epic. Often shortened to Unit |
| Mob Elaboration | A ritual in Inception where the whole team validates the questions and proposals that AI raises |
| Mob Construction | A ritual in Construction where the team settles technical decisions and architectural choices on the spot |
| Approval gate | The point at the end of a stage where a human reviews and approves the result before the work moves on |
| Intent | One piece of work, which is one run of the life cycle |
| Space | A team's area for intents, knowledge, and practices. Most people use only `default` |
| Scope, workflow profile | The setting that decides which stages run and at what depth. Workflow profile is the user-facing term and scope is the engine term |
| Engine and conductor | The engine decides deterministically what happens next. The conductor (the `/aidlc` session) carries out that step and puts questions to the human |

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
> — Source: [Spaces and Intents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/03-spaces-and-intents.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

### 1.3 Benefits AWS Describes

The blog lists five expected benefits of AI-DLC. The table below reports the blog's claims. The article we consulted gives no measurements or figures.

| Item | The blog's description |
|---|---|
| Velocity | AI generates and refines requirements, stories, designs, code, and tests quickly, so work that took weeks can finish in hours or days |
| Innovation | The time that AI frees up lets builders explore creative solutions |
| Quality | Continuous clarification means teams build what they intend, and AI applies organization standards for coding, design patterns, and security consistently |
| Market Responsiveness | Short development cycles let teams respond quickly to the market and to user feedback |
| Developer Experience | AI takes over repetitive tasks, so developers focus on critical problem solving |

> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 1.4 What the Repository Says

The repository README presents AI-DLC as the answer to ad-hoc AI coding that loses context as a project grows. It says AI-DLC connects requirements, decisions, implementation, tests, and operational work in one audited life cycle. The size of v2.12.0 is as follows.

| Item | Value |
|---|---|
| Phases | 5 |
| Stages | 33 |
| Agents | 14 (11 domain experts, 2 reviewers, 1 adaptive composer) |
| Workflow profiles | 11 |
| Audit event types | 145 |

The implementation that the blog introduces consists of Amazon Q Developer Rules and Kiro Steering files. The blog describes these rules as "workflow scaffolds" that start from a simple statement of intent, assess context and complexity, and build a development path. The v2.12.0 repository that we consulted on December 22, 2026 consists of a harness-neutral core and the `aidlc` command.

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)
> — Source: [Open-Sourcing Adaptive Workflows for AI-Driven Development Life Cycle (AI-DLC)](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/)

---

## 2. Phases and Approval Gates

### 2.1 The Five Phases at a Glance

The blog introduces three phases: Inception, Construction, and Operations. Repository v2.12.0 adds Initialization and Ideation in front and defines five phases.

| Phase | Numbers | Stages | Purpose |
|---|---|---|---|
| Initialization | 0.1 to 0.3 | 3 | Prepares the workspace and initializes state. It passes automatically with no approval gate |
| Ideation | 1.1 to 1.7 | 7 | Captures the intent, assesses feasibility, defines scope, and secures approval to proceed |
| Inception | 2.1 to 2.9 | 9 | Analyzes the codebase, elicits requirements, designs, splits the work into units, and plans delivery |
| Construction | 3.1 to 3.7 | 7 | Builds the design, implementation, and tests in reviewable slices |
| Operation | 4.1 to 4.7 | 7 | Sets up deployment pipelines, environments, observability, and feedback loops |

The phases run in order. At each boundary (Ideation to Inception, Inception to Construction, Construction to Operation), a verification gate automatically checks traceability. It catches missing links, orphaned artifacts, and inconsistencies. If verification fails, the conductor reports the issues and asks whether to continue or go back and fix them. Approving the last Operation stage (4.7) completes the workflow.

> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — Source: [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)

### 2.2 Ideation and Inception Stages

[Chapter 4](#4-agents) explains the agent names in the table. A stage marked `Conditional` can be skipped depending on the selected workflow profile, the project type, or the plan.

| No. | Stage | Lead agent | Key artifacts | Runs |
|---|---|---|---|---|
| 1.1 | Intent Capture & Framing | `aidlc-product-agent` | Intent statement, stakeholder map | Always |
| 1.2 | Market Research | `aidlc-product-agent` | Competitive analysis, build-versus-buy decision | Conditional |
| 1.3 | Feasibility & Constraints | `aidlc-architect-agent` | Feasibility assessment, constraint register, RAID log | Conditional |
| 1.4 | Scope Definition | `aidlc-product-agent` | Scope definition, intent backlog | Always |
| 1.5 | Team Formation | `aidlc-delivery-agent` | Team assessment, mob composition plan | Conditional |
| 1.6 | Rough Mockups | `aidlc-design-agent` | Wireframes, user flows | Conditional |
| 1.7 | Approval & Handoff | `aidlc-delivery-agent` | Initiative brief, decision log | Always |
| 2.1 | Reverse Engineering | `aidlc-developer-agent` | 9 reverse-engineering artifacts | Projects with existing code (brownfield) |
| 2.2 | Practices Discovery | `aidlc-pipeline-deploy-agent` | `team-practices.md`, `discovered-rules.md`, `evidence.md` | Conditional |
| 2.3 | Requirements Analysis | `aidlc-product-agent` | `requirements.md` | Always |
| 2.4 | User Stories | `aidlc-product-agent` | `stories.md`, `personas.md` | User-facing features |
| 2.5 | Refined Mockups | `aidlc-design-agent` | High-fidelity mockups, interaction spec | UI projects |
| 2.6 | Domain Design | `aidlc-architect-agent` | `components.md`, `decisions.md` (ADRs) | Per the execution plan |
| 2.7 | Units Generation | `aidlc-architect-agent` | `unit-of-work.md`, `unit-of-work-dependency.md` (DAG), `unit-of-work-story-map.md` | Always |
| 2.8 | Contract Design | `aidlc-architect-agent` | `contract-summary.md` | Conditional |
| 2.9 | Delivery Planning | `aidlc-delivery-agent` | `bolt-plan.md`, `team-allocation.md`, `risk-and-sequencing-rationale.md`, `external-dependency-map.md` | Always |

The profiles that run all of Ideation (seven stages) are `enterprise` and `feature`. `mvp` runs four stages (Intent Capture, Feasibility & Constraints, Scope Definition, Rough Mockups), and `poc` runs only Intent Capture. The other profiles skip Ideation.

> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.3 Construction and Operation Stages

| No. | Stage | Lead agent | Key artifacts | Runs |
|---|---|---|---|---|
| 3.1 | Functional Design | `aidlc-architect-agent` | `entities.md`, `rules.md`, `functional-spec.md` | Per Unit, conditional |
| 3.2 | NFR Requirements | `aidlc-architect-agent` | Performance, security, scalability, reliability, and observability non-functional requirements | Per Unit, conditional |
| 3.3 | NFR Design | `aidlc-architect-agent` | Non-functional design specifications | Per Unit, conditional |
| 3.4 | Infrastructure Design | `aidlc-aws-platform-agent` | Infrastructure specifications, IaC designs | Per Unit, conditional |
| 3.5 | Code Generation | `aidlc-developer-agent` | Application code and code documentation | Per Unit, always |
| 3.6 | Build and Test | `aidlc-quality-agent` | Test results, quality report | Always, once at the end |
| 3.7 | CI Pipeline | `aidlc-pipeline-deploy-agent` | CI configuration, quality gates | Conditional, once at the end |
| 4.1 | Deployment Pipeline | `aidlc-pipeline-deploy-agent` | CD configuration, deployment strategy, rollback runbook | Conditional |
| 4.2 | Environment Provisioning | `aidlc-aws-platform-agent` | Environment inventory, validation report | Conditional |
| 4.3 | Deployment Execution | `aidlc-pipeline-deploy-agent` | Deployment log, smoke tests, health checks | Conditional |
| 4.4 | Observability Setup | `aidlc-operations-agent` | Dashboards, alarms, SLO configuration | Conditional |
| 4.5 | Incident Response | `aidlc-operations-agent` | SSM runbooks, incident plan, escalation matrix | Conditional |
| 4.6 | Performance Validation | `aidlc-quality-agent` | Load test results, NFR validation matrix | Conditional |
| 4.7 | Feedback & Optimization | `aidlc-operations-agent` | SLO report, cost analysis, feedback loop document | Conditional |

All seven Operation stages are conditional, and the `classic`, `mvp`, and `poc` profiles run none of them ([Chapter 3](#3-workflow-profiles)).

Construction repeats stages 3.1 to 3.5 for each Unit. For new solo work that has Units and produces source, the default is **unit-major, serial** execution. One Unit finishes its design and code generation, a human approves it at a verified Unit checkpoint, and then the next Unit starts. When the walking skeleton is on, the first Unit is the smallest working integrated slice, and a human must approve it after a real integration check runs before the next Unit starts. If you explicitly choose stage-major order and swarm execution, Units that do not depend on each other can be built together in parallel as one batch.

A failure in Construction always stops the work, even in autonomous mode. If a Unit's code generation fails, you choose among retry, skip, and abort.

> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.4 Approval Gates

Every stage except the three Initialization stages ends with an approval gate. The gate shows two options by default.

| Option | Behavior |
|---|---|
| Approve | Records the stage as complete, updates the state file, and moves to the next stage |
| Request Changes | You write revision feedback, the agent revises, and the gate comes back |

If you request changes three or more times on the same stage, an "Accept as-is" option appears. It approves the documents as they are and moves on, which prevents endless revision loops. You do not have to type the option name when you approve. You can answer in your own words, and the agent reads your reply and acts on it. A gate passes only when a real message from you is on record. The agent cannot answer for you.

In Construction, gates can come per Unit, and choosing "Continue automatically" lets the ordinary completion checkpoints pass. Plan Approval, verification command selection, and every failure still stay with the human.

> — Source: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)

### 2.5 Three Ways to Answer Questions

When a stage needs your input, the agent writes its questions to a file and asks how you want to answer. You choose once per piece of work, and later stages reuse the choice.

| Mode | Description |
|---|---|
| Guide me | The agent asks the questions one at a time (or in batches) in conversation and records the answers |
| I'll edit the file | You open the questions file, write the answers, and say you are done |
| Chat | You talk freely, and the agent extracts the decisions and writes them back to the questions file |

All three modes treat the questions file as the source of truth. Switching modes in the middle of a stage does not lose the answers already written.

> — Source: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)

### 2.6 Where the Records Live

Everything AI-DLC produces collects under the `aidlc/` directory at the project root. It is separate from the harness engine directory (`.kiro/` for Kiro), and `aidlc/` is the place people open and read.

| Path | Contents |
|---|---|
| `aidlc/spaces/<space>/memory/` | How the team works (the method). Committed to the repository |
| `aidlc/spaces/<space>/knowledge/` | Domain knowledge and standards that agents read |
| `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/` | The record of one piece of work. Artifacts accumulate in folders by stage |
| `aidlc-state.md` inside the intent folder | Where this work stands in the life cycle |
| `audit/` inside the intent folder | The decision trail, which tracks every decision |

> — Source: [Spaces and Intents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/03-spaces-and-intents.md)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 3. Workflow Profiles

AI-DLC does not push every task through the same life cycle. It provides a workflow profile for each kind of work, such as a large feature, a quick bug fix, or an infrastructure change. The blog explains this design as the principle of avoiding hard-wired, fixed workflows. Its examples are that a simple defect fix does not need elaborate requirements analysis, and an infrastructure porting project does not need domain modeling.

### 3.1 The 11 Profiles

The stage count is the number of stages on the static route after the three Initialization stages, and the denominator of 30 is all of those remaining stages. A conditional stage can still be skipped when its condition does not apply.

| Profile | Use it for | Stages | Depth | Test strategy | Start with |
|---|---|---|---|---|---|
| Classic | Version-1 style ceremony through Inception and Construction, ending at Build and Test | 15 / 30 | Standard | Standard | `/aidlc classic` |
| Express | The lightest path from requirements to code and tests | 7 / 30 | Minimal | Minimal | `/aidlc express` |
| Feature | A production feature that uses the complete life cycle | 30 / 30 | Standard | Standard | `/aidlc feature` |
| Enterprise | Regulated or high-assurance work with full traceability | 30 / 30 | Comprehensive | Comprehensive | `/aidlc enterprise` |
| MVP | A first product increment without the Operation phase | 20 / 30 | Standard | Standard | `/aidlc mvp` |
| Proof of concept | Testing feasibility with the smallest implementation | 5 / 30 | Minimal | Minimal | `/aidlc poc` |
| Bugfix | A focused fix and regression test for a known defect | 6 / 30 | Minimal | Minimal | `/aidlc bugfix` |
| Refactor | Internal improvement without changing behavior | 7 / 30 | Minimal | Minimal | `/aidlc refactor` |
| Infrastructure | Environments, IaC, deployment foundations, and cost work | 12 / 30 | Standard | Standard | `/aidlc infra` |
| Security patch | A CVE or a narrowly scoped vulnerability response | 7 / 30 | Minimal | Minimal | `/aidlc security-patch` |
| Workshop | A facilitated training or group session | 23 / 30 | Standard | Minimal | `/aidlc workshop` |

Depth and test strategy each have three levels: `minimal`, `standard`, and `comprehensive`. You can adjust them separately within a profile with the `--depth` and `--test-strategy` options. These adjustments do not turn one profile into another.

> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [Open-Sourcing Adaptive Workflows for AI-Driven Development Life Cycle (AI-DLC)](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/)

### 3.2 How to Choose a Profile

You do not need to memorize profile names. If you describe the work in words, AI-DLC proposes a matching profile and asks you to confirm the stage route before it starts. When no profile fits, it offers the adaptive composer. The composer proposes a tailored stage route and waits for your approval.

```bash
# Type these into the harness chat input (they are not shell commands)
/aidlc Fix the login timeout bug
/aidlc Build a regulated payment approval service
/aidlc compose "harden the deployment pipeline and add observability"
```

The documentation gives these cautions for choosing a profile.

| Profile | The documentation's caution |
|---|---|
| Express | Do not choose it for ambiguous, cross-team, regulated, or architecture-heavy work. It is fast because it removes decision surfaces on purpose |
| Proof of concept | It is evidence for a later decision, not a production-readiness profile |
| Refactor | Use Feature instead if the work changes user-visible behavior |
| Security patch | Use Enterprise for a broader security or compliance program |
| Classic | If the problem itself is unclear and needs market research or feasibility analysis, choose Feature or Enterprise |

> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)

---

## 4. Agents

### 4.1 "Small Mob, Broad Agents"

Instead of dozens of narrow specialists, AI-DLC uses 11 domain agents that each work across many stages and phases. More narrow specialists would recreate waterfall-style handoff chains, and information can leak at every agent boundary. When one agent covers several stages, it carries context forward. The documentation explains this as the same idea as a human mob of 3 to 5 people who cover a feature from start to finish.

### 4.2 The 14 Agents

| Kind | Agent | Domain | Role |
|---|---|---|---|
| Domain expert | `aidlc-product-agent` | Requirements, user stories, scope, market research | Lead |
| Domain expert | `aidlc-design-agent` | UX/UI, wireframes, accessibility | Lead |
| Domain expert | `aidlc-delivery-agent` | Team formation, capacity planning, delivery sequencing | Lead |
| Domain expert | `aidlc-architect-agent` | Domain design, non-functional requirements, component decomposition | Lead. Takes part in the most stages (10 across 3 phases) |
| Domain expert | `aidlc-aws-platform-agent` | AWS infrastructure, CDK/CloudFormation, cost optimization | Lead. Has Bash access to run `aws` and `cdk` commands |
| Domain expert | `aidlc-compliance-agent` | Regulatory scanning, data classification, risk assessment | Support only |
| Domain expert | `aidlc-devsecops-agent` | Threat modeling, security scanning, DevSecOps pipelines | Support only |
| Domain expert | `aidlc-developer-agent` | Code implementation, code analysis, data modeling | Lead |
| Domain expert | `aidlc-quality-agent` | Test strategy, test generation, performance validation | Lead |
| Domain expert | `aidlc-pipeline-deploy-agent` | CI/CD pipelines, deployment strategy, release execution | Lead |
| Domain expert | `aidlc-operations-agent` | Observability, incident response, SLO tracking, feedback loops | Lead. Feeds operational insights back to the product agent |
| Reviewer | `aidlc-product-lead-agent` | Completeness, business alignment, and testability of requirements, stories, and UX artifacts | Review only |
| Reviewer | `aidlc-architecture-reviewer-agent` | Soundness and implementability of technical design, broken cross-references, unachievable NFR targets | Review only |
| Composer | `aidlc-composer-agent` | Builds an adaptive workflow route | Called only on request |

Support agents take part only when the collaborators setting is on, and that setting is on by default only in `enterprise`. When it is off, each stage runs with its lead agent alone.

### 4.3 Reviewers Do Not Block

Reviewers do not produce artifacts. They review the result of a stage in an independent sub-agent and leave a READY or NOT-READY verdict with findings. A reviewer never edits the artifact it reviews, and the human always has the final say. Ideation and Inception prose stages get one review pass, and the findings appear at the approval gate as decision support. Construction design and build stages loop on NOT-READY, with up to two fix-and-recheck rounds by default.

> — Source: [Agents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/06-agents.md)
> — Source: [What is AI-DLC? (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/00-introduction.md)

---

## 5. Installing and Starting

### 5.1 Prerequisites

| Item | Details |
|---|---|
| Harness | One AI coding tool, installed and signed in |
| Minimum harness versions | Codex CLI 0.145.0, GitHub Copilot CLI 1.0.74, and Kiro CLI 2.6.0 (Kiro CLI (V2)) or 2.24.1 (Kiro). `aidlc doctor` checks the version of these tools |
| Git | Needed for Codex CLI and Cursor. Codex CLI finds a project's hooks only inside a Git repository, so in a new folder run `git init` before `aidlc config` |
| Bun, Node.js | Not needed for the native install. Only the manual-copy path needs Bun |

> — Source: [Getting Started (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/01-getting-started.md)
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

### 5.2 Installation

The one-line install command in the README pipes the install script at the `releases/latest` address straight into the shell. The Kiro guide shows a form that downloads the script first and then runs it. The block below uses the second form.

```bash
# macOS, Linux, WSL: download the install script, then run it
tmp="$(mktemp -d)"
curl -fsSL \
  https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh \
  -o "$tmp/install.sh"
sh "$tmp/install.sh"
rm -rf "$tmp"
```

On Windows, run `irm https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.ps1 | iex` in PowerShell. A PowerShell window opened as administrator shows a warning, and the guide says to run it from a normal PowerShell window.

The installer sets up the native `aidlc` command and every harness runtime together. It verifies the release metadata, the executable, and the runtime archive against the published SHA-256 checksums. If `aidlc` is not found after installation, follow the PATH instruction that the installer prints on macOS, Linux, and WSL. On Windows, quit the terminal or IDE completely and reopen it, because a window that was already open keeps the PATH it started with.

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [Getting Started (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/01-getting-started.md)

### 5.3 Project Setup and First Run

From the project root, set up the harness you use and check its state.

```bash
cd /path/to/your-project
aidlc config --harness claude   # replace claude with kiro, kiro-v2, codex, cursor, opencode, or copilot
aidlc doctor
```

If you run `aidlc config` without `--harness`, an interactive setup starts in a terminal. After setup, open the harness and describe in words what you want to build.

```bash
# Type this into the harness chat input (it is not a shell command)
/aidlc Build a REST API for inventory management
```

Codex CLI uses `$aidlc` instead of `/aidlc`. AI-DLC picks a workflow from the request, asks for missing decisions, and stops at approval gates.

### 5.4 Setup and Invocation by Harness

| Harness | Setup command | Open | Invoke |
|---|---|---|---|
| Claude Code | `aidlc config --harness claude` | `claude` | `/aidlc` |
| Kiro (Kiro IDE 1.1.70 or later / Kiro CLI 2.24.1 or later, v3 engine) | `aidlc config --harness kiro` | Open the project in Kiro IDE and choose `aidlc` in the chat panel's agent picker, or run `kiro-cli --v3` | `/aidlc` |
| Kiro CLI (V2) 2.6 or later | `aidlc config --harness kiro-v2` | `kiro-cli --v2` | `/aidlc` |
| Codex CLI 0.145.0 or later | `aidlc config --harness codex` | `codex` | `$aidlc` |
| Cursor | `aidlc config --harness cursor` | Open Cursor or run `agent` | `/aidlc` |
| opencode 1.18.29 or later | `aidlc config --harness opencode` | `opencode` | `/aidlc` |
| GitHub Copilot (CLI 1.0.74 or later / VS Code 1.130 or later) | `aidlc config --harness copilot` | Copilot CLI or VS Code | `/aidlc` |

### 5.5 Model and Provider

The harness owns model-provider setup. The shipped project configuration keeps the provider and model the user already selected. `aidlc config providers` can apply Amazon Bedrock settings on supported project surfaces, and for other harnesses it records a manual setup. Kiro CLI and Kiro IDE need no provider answer because model access comes with Kiro. The methodology itself is independent of the provider.

The model that the README recommends is Claude Opus 5.5 (as of v2.12.0, consulted December 22, 2026). The README says AI-DLC works best with capable reasoning models. If Amazon Bedrock access fails, enable the configured models and check your AWS credentials and Region.

### 5.6 Updating

```bash
aidlc update
```

After an update, each project catches up to the new release the next time you open it, and work in progress carries on. Running `aidlc doctor` inside a project shows whether that project is on the current release.

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [Getting Started (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/01-getting-started.md)
> — Source: [AI-DLC v2.12.0 Release Notes](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 6. Using AI-DLC with Kiro

### 6.1 What Kiro Is

Kiro is an agentic development system from AWS. It manages intent, completes long-running tasks across large codebases, and validates code correctness with advanced agents that learn from every session. It is available as an IDE, a CLI, and an autonomous web agent.

> — Source: [AWS Overview: Kiro](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/machine-learning.html)

### 6.2 Requirements

| Item | Details |
|---|---|
| Version | Kiro IDE 1.1.70 or later (signed in) or Kiro CLI 2.24.1 or later (`kiro-cli --version`, signed in). These are the oldest builds on which this distribution has been checked |
| Chat model | Claude Opus 5.5. The documentation warns that weaker models skip optional steps such as the reviewer pass and the learnings ritual, and may rush gates. It says to set the chat model to Opus 5.5 before you start a workflow |
| Bun | Needed only to use the `dist/` projection generated from source or the versioned manual-copy runtime. The native install does not need it |

### 6.3 From Installation to First Run

1. Run the install script from section 5.2. If you run it in Kiro IDE's own terminal in a folder you have not trusted, Kiro first asks whether you trust the folder. Choose **Trust Folder & Continue** only for your own project or a folder you have checked, because trusting lets the folder's `.kiro` hooks run commands on your machine.
2. In the project folder, run `aidlc config --harness kiro` and `aidlc doctor`. The setup projects the `.kiro/` files for Kiro into the project.
3. In Kiro IDE, open `your-project/`, trust the folder, and reload the window. Choose `aidlc` in the chat panel's agent picker and run `/aidlc --doctor`.
4. In Kiro CLI, run `kiro-cli --v3` inside the project. It opens on the `aidlc` agent. Kiro CLI 2.33.0 or later asks on first use whether you trust the workspace. If you know what is in the folder, choose **Trust, continue** (Don't trust exits).

If Kiro was open during installation, including when you installed from Kiro's own terminal, quit Kiro completely and reopen it. Kiro keeps the PATH it started with, so its hooks, agent, and other terminals cannot find `aidlc`. `Developer: Reload Window` is not enough.

### 6.4 What Differs on Kiro

| Item | Details |
|---|---|
| Approval gates and questions | Kiro shows numbered prose options. When a gate fires, what it asks, and the fact that you stay in control are the same on every harness |
| Harness names | Releases 2.11.3 and earlier, and the 2.11.4 previews (2026-11-04 and 2026-11-05), read the two Kiro names the other way. On those releases Kiro was `--harness kiro-ide` and Kiro CLI (V2) was `--harness kiro`, and they do not know `kiro-v2`. `--harness kiro-ide` names Kiro on those releases and on v2.12.0 |
| `.kiro/` cannot be shared | The Kiro and Kiro CLI (V2) distributions cannot share `.kiro/`. Running `aidlc config --harness kiro` in a Kiro CLI (V2) project switches `.kiro/` to this distribution. At a terminal it asks first, and with `--yes` it switches right away |
| Manual copy | Use it only when you cannot install the native `aidlc`. For Kiro it copies `runtime/kiro-ide/` |

> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)

---

## 7. Stages That Touch AWS Work

AI-DLC is not a methodology only for AWS services. Still, some stages that the repository defines deal directly with AWS infrastructure and operations. This chapter copies only what the repository records as each stage's artifacts and responsible agents. The repository documentation does not map this course's modules to AI-DLC stages. The last column is a pointer added by this material.

| Stage | Responsible | Artifacts the documentation lists | Related module in this material |
|---|---|---|---|
| 1.3 Feasibility & Constraints | `aidlc-architect-agent` (support: `aidlc-aws-platform-agent`, `aidlc-compliance-agent`) | Feasibility assessment, constraint register, RAID log | None |
| 3.4 Infrastructure Design | `aidlc-aws-platform-agent` (support: `aidlc-devsecops-agent`, `aidlc-compliance-agent`) | Infrastructure specifications, IaC designs | None |
| 4.1 Deployment Pipeline | `aidlc-pipeline-deploy-agent` | CD configuration, deployment strategy, rollback runbook | Module 13 |
| 4.2 Environment Provisioning | `aidlc-aws-platform-agent` (support: `aidlc-devsecops-agent`, `aidlc-compliance-agent`) | Environment inventory, validation report | Module 13 |
| 4.3 Deployment Execution | `aidlc-pipeline-deploy-agent` (support: `aidlc-developer-agent`) | Deployment log, smoke tests, health checks | Module 13 |
| 4.4 Observability Setup | `aidlc-operations-agent` | Dashboards, alarms, SLO configuration | Module 14 |
| 4.5 Incident Response | `aidlc-operations-agent` | SSM runbooks, incident plan, escalation matrix | None |
| 4.7 Feedback & Optimization | `aidlc-operations-agent` (support: `aidlc-aws-platform-agent`) | SLO report, cost analysis, feedback loop document | None |

The `Infrastructure` profile is the route built for this kind of work. It runs 12 stages at Standard depth, removes user-facing product ceremony, and concentrates on requirements, non-functional requirements, infrastructure design, CI/CD, deployment, and observability. Code Generation writes the IaC under Plan Approval, and Build and Test runs checks such as `terraform validate` or `cdk synth` before Environment Provisioning applies that IaC.

> — Source: [Phases and Stages (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/04-phases-and-stages.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [Agents (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/06-agents.md)

---

## 8. Cautions and Limits

| Caution | Details |
|---|---|
| Generative AI can make mistakes | The README warns you to review generated output and costs before you act on them |
| The ritual shrinks with weaker models | The Kiro guide says that models weaker than Opus 5.5 can skip the reviewer pass and the learnings ritual and rush gates |
| It does not replace human approval | A gate passes only with a real message from a person. Automation that runs without a person must set `AIDLC_UNATTENDED=1`, and then approval gates keep waiting. A setting that lowers this check exists (`AIDLC_SKIP_HUMAN_PRESENCE_GUARD=1`), and AI-DLC tells you while it is on |
| Code you edit by hand is not tracked | Editing application code by hand after Code Generation raises no warning. To have it checked again, go back to the earliest affected stage with `/aidlc --stage <name>`. Work without Units (for example bugfix and refactor) has no source manifest, so you must check hand-edited code yourself before you approve |
| Trusting a folder runs hooks | In Kiro, trusting a folder lets its `.kiro` hooks run commands. Trust only folders you have checked |
| Many stages are skipped in some profiles | Express skips Ideation, design, Unit decomposition, delivery planning, and CI. PoC runs only 5 stages. A skipped stage has no gate either |
| Teams must match versions | According to the v2.12.0 release notes, if team work across a remote or several repositories was set up on 2.12, every computer and CI job that takes a Unit of that work or opens it needs AI-DLC 2.12 or later. The release is marked as breaking for scripts |
| It changes with each release | The figures and commands in this document are for v2.12.0 |

If something goes wrong, run `aidlc doctor` from the project root first. These are the typical symptoms that the README troubleshooting table covers.

| Symptom | Fix |
|---|---|
| `aidlc` is not found | On Windows, reopen the terminal or IDE. On Unix, follow the PATH instruction the installer printed |
| Project and runtime versions differ | Run `aidlc config` |
| Amazon Bedrock access fails | Enable the configured models and check your AWS credentials and Region |
| Plugin stages disappear after a refresh | Run `/aidlc plugin sync` |
| Refreshed skills do not take effect | Start a new harness session |

> — Source: [AI-DLC README (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/README.md)
> — Source: [Running AI-DLC on Kiro (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md)
> — Source: [Interaction Modes (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/07-interaction-modes.md)
> — Source: [Workflow Profiles (v2.12.0)](https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/workflow-profiles.md)
> — Source: [AI-DLC v2.12.0 Release Notes](https://github.com/awslabs/aidlc-workflows/releases/tag/v2.12.0)

---

## 9. Changes from the Courseware

**This module has no matching module in the courseware.** There are therefore no items where the courseware differs from fact, no changed behavior, and no discouraged or end-of-support items (9.1 to 9.3 are not included). This chapter holds only what this material adds (9.4) and what we could not verify (9.5).

### 9.4 Items This Material Adds

| Item | Where in this document |
|---|---|
| The definition of AI-DLC, its terms, and the benefits AWS describes | [Chapter 1](#1-overview-of-ai-dlc) |
| Five phases with 33 stages, responsible agents, artifacts, and verification gates | [Section 2.1](#21-the-five-phases-at-a-glance) · [Section 2.2](#22-ideation-and-inception-stages) · [Section 2.3](#23-construction-and-operation-stages) |
| Approval gates, question modes, and where records live | [Section 2.4](#24-approval-gates) · [Section 2.5](#25-three-ways-to-answer-questions) · [Section 2.6](#26-where-the-records-live) |
| The 11 workflow profiles and how to choose one | [Chapter 3](#3-workflow-profiles) |
| The 14 agents | [Chapter 4](#4-agents) |
| Installation, project setup, invocation by harness, and updates | [Chapter 5](#5-installing-and-starting) |
| How to use Kiro | [Chapter 6](#6-using-ai-dlc-with-kiro) |
| Stages for AWS infrastructure and operations | [Chapter 7](#7-stages-that-touch-aws-work) |
| Cautions and troubleshooting | [Chapter 8](#8-cautions-and-limits) |

### 9.5 Items We Could Not Verify

| Item | Why we could not verify it |
|---|---|
| The AI-DLC Method Definition Paper | The method definition that the README links is at an address outside this project's allowed source-domain list, so we did not read or cite it. We limited the methodology principles to two AWS DevOps Blog posts and the repository guides |
| Official Kiro user documentation | A search of `docs.aws.amazon.com` found no Kiro page that covers AI-DLC usage. We included only the Kiro steps from the AI-DLC repository's Kiro guide, and limited what Kiro is to one sentence in the AWS overview document |
| Individual guides for Claude Code, Codex CLI, Cursor, opencode, and GitHub Copilot | We did not read the per-harness guides. The table in section 5.4 stays within the README's harness table |
| The rest of the Kiro guide | The Kiro guide is very long, and we read only the opening parts (requirements, installation, first run). We could not check the Kiro CLI (V2) section, the hook and settings details, or troubleshooting |
| How team mode works (Construction by several people or repositories) | We read only the v2.12.0 release notes summary and the compatibility notice. We did not cover the working method itself |
| Cost of agent and model use | The README only says to review costs, and gives no cost figures or estimation method |
| Measured speed and quality gains that the blog describes | The two articles we consulted contain no measured figures |
| Releases after this document | The repository may have changed after December 22, 2026. The commands and figures above are for v2.12.0 |

---

Well done.
