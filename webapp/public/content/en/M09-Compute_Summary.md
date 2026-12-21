# Module 9: Processing Your Application Logic

## Developing on AWS

---

## Contents

1. [Module Overview](#1-module-overview)
2. [Compute Services](#2-compute-services)
3. [How AWS Lambda Works](#3-how-aws-lambda-works)
4. [AWS Lambda Invocation Models](#4-aws-lambda-invocation-models)
5. [Permissions](#5-permissions)
6. [Development](#6-development)
7. [Testing](#7-testing)
8. [Deployment](#8-deployment)
9. [Demo and Lab 4](#9-demo-and-lab-4)
10. [Changes from the Courseware](#10-changes-from-the-courseware)

> **Notation**
>
> - 🆕 Material the class did not cover, added after verifying it against official AWS documentation.
> - 🔄 Material that has changed since the class and has been corrected here. See [Section 10](#10-changes-from-the-courseware) for what changed and how.
> - Verified on: December 22, 2026. Documentation may change after this date, so check the linked sources before relying on this for exams or production work.
> - This is the module with the largest gap between then and now in this course. Lambda's quotas, runtime list, SnapStart coverage, and asynchronous payload limit have all changed considerably since.

---

## 1. Module Overview

### Module Objectives

After completing this module, you should be able to do the following:

- Explore how AWS Lambda works
- Develop AWS Lambda functions using the SDKs
- Configure triggers and permissions for Lambda functions
- Test, deploy, and monitor Lambda functions

### Where This Module Sits

| Item | Content |
|---|---|
| Module 8 | Processing your database operations |
| **Module 9** | **Processing your application logic** — Compute service comparison, how Lambda works, invocation models, permissions, development, testing, deployment |
| Lab 4 | Developing a solution with AWS Lambda |
| Module 10 | API management |
| Lab 5 | Developing a solution with Amazon API Gateway |

So far you have stored data and hosted a website with Amazon S3 (Modules 5 and 6), and stored notes in Amazon DynamoDB keyed by `userId` (Modules 7 and 8). In this module you **process application logic with AWS Lambda**.

### Sections in This Module

| Section | This document |
|---|---|
| Compute services | [Section 2](#2-compute-services) |
| How AWS Lambda works | [Section 3](#3-how-aws-lambda-works) |
| AWS Lambda invocation models | [Section 4](#4-aws-lambda-invocation-models) |
| Permissions | [Section 5](#5-permissions) |
| Development | [Section 6](#6-development) |
| Testing | [Section 7](#7-testing) |
| Deployment | [Section 8](#8-deployment) |
| Demo, Lab 4 | [Section 9](#9-demo-and-lab-4) |

---

## 2. Compute Services

### 2.1 Compute Services Overview

AWS offers three types of compute, arranged so that the **level of abstraction** increases from instances to serverless.

| Type | Service | Description |
|---|---|---|
| Instances | Amazon EC2 | Scalable compute capacity |
| Containers | Amazon ECS | Fully managed container orchestration |
| Containers | Amazon EKS | Fully managed container orchestration using Kubernetes |
| Serverless | AWS Lambda | Event-driven serverless compute |

| Type | Details |
|---|---|
| Instances | The traditional way of thinking about infrastructure. You have full control over compute resources with deep access and customization. With Amazon EC2 you control the physical server instances, so you need a load balancer to distribute traffic, and you might have to start or stop instances based on traffic or demand |
| Containers | A container virtualization system is smaller, more portable, and easier to manage than a full virtual management system. A container is a software package that includes the application, code, configuration, and dependencies, and a cluster is a logical grouping of tasks and services that use one or more containers. ECS and EKS clusters can run on EC2 instances, and when a container fails and the failure is detected it can be replaced with another container |
| Serverless | You don't have to provision servers to run backend code and you don't have to worry about an infrastructure model for your application. AWS Lambda is an event-driven compute service, an event is a signal that system state has changed, and events invoke and run Lambda functions. Lambda runs on demand and you don't have to worry about infrastructure, load balancing, or scaling |

### 2.2 How Current Documentation Classifies Compute Services 🆕

The three-way split (instances / containers / serverless) matches the current decision guide. What has widened is the **breadth of the choices**.

| Category | Services in current documentation |
|---|---|
| Amazon EC2 family | Amazon EC2 (including Graviton5 and Graviton4 families, Trn3, Trn2, P6-B200, and G6f instances), EC2 Auto Scaling, EC2 Image Builder, AWS Elastic Beanstalk, Amazon Lightsail |
| Containers | Amazon ECS, Amazon ECS Anywhere, Amazon ECS Express Mode, Amazon ECS Managed Instances, Amazon EKS, EKS Auto Mode, EKS Hybrid Nodes, Amazon EKS Anywhere, Amazon ECR, AWS Batch |
| Serverless | **AWS Fargate**, **AWS Lambda** (three form factors: Event Functions, Web Functions, MicroVMs) |

🆕 Current documentation **classifies Fargate as serverless compute alongside Lambda**. You can run containers on EC2 instances you manage, or on Fargate, which is AWS managed compute. Fargate is a serverless compute engine for containers that you use with Amazon ECS, Amazon EKS, and AWS Batch.

> — Source: [Choosing an AWS compute service](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-compute-service.html)

The Amazon EKS User Guide has a topic on running Kubernetes pods on Fargate, and Fargate profiles control which pods start on Fargate. Each pod that runs on Fargate has its own compute boundary and does not share the kernel, CPU, memory, or elastic network interface with another pod.

> — Source: [Simplify compute management with AWS Fargate (Amazon EKS)](https://docs.aws.amazon.com/eks/latest/userguide/fargate.html)

### 2.3 Compute Service Comparison

A side-by-side comparison of the three compute types.

| Category | EC2 | ECS/EKS | Lambda |
|---|---|---|---|
| Abstraction | Hardware | Operating system | Runtime |
| Packaging | Amazon Machine Image (AMI) | Container | Function code |
| Pricing model | Based on infrastructure consumption | Based on infrastructure consumption | Pay per request |
| Scalability and concurrency | Full control over configuration and scaling | You control the number and size of instances | Implicit scaling |

Additional notes:

- The Lambda pricing model charges per invocation, execution time, and memory usage.
- Amazon EC2 — You can provision additional instances and increase AMI size.
- Amazon EKS and ECS — Increase instance size, add instances, add replicas, configure load balancing, configure auto scaling.

### 2.4 Fargate Compared with Lambda 🆕

Beyond comparing containers with serverless, it helps to compare the two **serverless** options directly. Here is the comparison from the current decision guide.

| Item | AWS Fargate | AWS Lambda |
|---|---|---|
| Execution model | Container-based serverless compute | Event-driven serverless functions (with optional durable orchestration) |
| Supported languages | Any language that can run in a container | Node.js, Python, Java, C#, Go, Ruby, **PowerShell** + custom runtimes |
| Execution time limit | No hard limit | **Up to 30 minutes (1,800 seconds) per invocation.** This guide says 15 minutes (see the note below). Durable functions run workflows up to 1 year |
| Memory | Up to 244 GiB | Up to 10 GiB |
| CPU | Up to 32 vCPU | Proportional to memory, up to 6 vCPU |
| State management | Can maintain in-memory state while running | Stateless by design (state must be managed externally) |
| Deployment strategies | Native blue/green, canary, and linear | **Weighted aliases** |
| Concurrency limit | Based on cluster capacity | 1,000 by default (can be increased) |
| Package size | Container size bound to configured ephemeral storage (200 GiB maximum) | 250 MB unzipped including layers, 10 GB for container images |
| Cold start mitigation | SOCI lazy loading | Provisioned concurrency, SnapStart (Java, Python, .NET), Lambda Managed Instances |

Benefits both services share: reduced operational overhead, pay-per-use pricing, faster deployment, built-in high availability, simplified compliance, and focus on code.

**The documents disagree.** The serverless service decision guide that this comparison comes from (updated August 21, 2026) states Lambda's execution time limit as 15 minutes per invocation. The Lambda configuration, quotas, and overview documents state the maximum timeout for Event Functions as 1,800 seconds (30 minutes). For Lambda Managed Instances functions, asynchronous and event source mapping invocations (except Amazon MQ and Amazon DocumentDB) allow up to 90 minutes. This material follows the Lambda documents' 30 minutes, and we could not determine which document's update accounts for the difference ([Section 10.5](#105-items-we-could-not-verify)). The PowerShell entry in the supported languages row is also this guide's wording, and the Lambda supported runtimes table ([Section 3.4](#34-supported-runtimes)) has no PowerShell managed runtime.

Selection guidance from current documentation: consider Lambda functions for event-driven tasks, unpredictable workloads, or wait-heavy orchestration workflows; consider Lambda Managed Instances for steady-state or predictable workloads that benefit from EC2 pricing and specialized compute; consider Fargate for containerized applications with specific resource needs or persistent processes.

> — Source: [AWS Fargate or AWS Lambda?](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/fargate-or-lambda.html)

> — Source: [Configure Lambda Event Function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html)

### 2.5 Lambda Pricing Structure 🔄

Beyond "per invocation, execution time, and memory usage," here is the structure on the current pricing page.

| Item | Content |
|---|---|
| Billing basis | **Number of requests** served + the **duration** your code runs, measured in **GB-seconds**. You choose the memory allocated and get proportional CPU and resources |
| Free tier | 1 million requests + 400,000 GB-seconds per month |
| Per-architecture pricing 🆕 | **x86 and Arm have separate price tables.** Each architecture applies tiered pricing based on its aggregate monthly usage, and the first tier runs up to 6 billion GB-seconds per month (US East (Ohio) example). For the later tier boundaries, see [Section 10.5](#105-items-we-could-not-verify) |
| Ephemeral storage 🆕 | No additional cost up to 512 MB. Beyond that, billed per GB-second |
| Provisioned concurrency 🆕 | Billed separately for the amount of concurrency you configure and the period you configure it. When enabled and executed, request and duration charges also apply |
| SnapStart 🆕 | Snapshot caching is billed over the period the function version is active, for a **minimum of 3 hours** |
| Lambda MicroVMs and Web Functions 🆕 | MicroVMs are priced per instance-second, and Web Functions per request plus active CPU time (the pricing page has three tabs: Event Functions, MicroVMs, and Web Functions) |

> — Source: [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/)

---

## 3. How AWS Lambda Works

### 3.1 Using Lambda

As data flows through your application, Lambda can run code in response to observable events. Lambda runs when an event triggers it.

The overall flow: an event source invokes Lambda, the function code runs, and the code interacts with other AWS services or the internet before optionally returning a response.

```text
  ┌──────────────┐  invoke  ┌────────────────────────┐  ──────▶  services
  │  event source  │ ───────▶ │  AWS Lambda (function    │  ──────▶  internet
  │  (S3, DynamoDB, │          │   code)                 │  ◀──────  optional response
  │   API GW ...)   │          └────────────────────────┘
  └──────────────┘
```

| Event source type | Examples |
|---|---|
| Data or resource state change | A new message in a log file, a data change in an Amazon S3 bucket or an Amazon DynamoDB table |
| HTTP request to an endpoint | Using Amazon API Gateway |
| API call through an SDK | Created using the AWS SDKs |

The code that AWS Lambda runs is a **Lambda function**. Lambda functions are **stateless**, which is what lets them scale quickly with the rate of incoming events. The programming model is stateless, but your code can access stateful data by calling other web services such as Amazon S3 or Amazon DynamoDB.

Lambda provides **three compute primitives**, each designed for different workload patterns. **Lambda Event Functions** is the name for the type that used to be called simply a Lambda function, and the Lambda console labels it **Event function**. The underlying resource is unchanged, so the API operations (such as `CreateFunction` and `Invoke`), the AWS SDKs, the AWS CLI, the `AWS::Lambda::Function` resource type, and ARNs continue to use `function`. You don't need to change code, infrastructure templates, or IAM permissions. **In this module, "Lambda function" means an Event Function**, and this course's lab uses that path.

| Primitive | How it runs | Time limit |
|---|---|---|
| Lambda Event Functions 🆕 | Runs a handler function in response to events or API calls. By default one execution environment handles one request at a time (with Lambda Managed Instances, one execution environment handles several requests concurrently) | Up to 30 minutes per invocation. Up to 90 minutes for asynchronous and event source mapping invocations on Managed Instances. Multi-step workflows lasting up to 1 year with Durable Functions |
| Lambda Web Functions 🆕 | Runs web applications and API backends as HTTP servers. Your Node.js code listens on a port, and you use web frameworks such as Express without adapters. One execution environment serves several concurrent requests | Up to 15 minutes per HTTP request (default 30 seconds) |
| Lambda MicroVMs 🆕 | Provides an isolated compute environment for each user or job. Runs from a customer-provided MicroVM image, and you create, suspend, resume, and terminate it through the API | Up to 8 hours per session (running and suspended time combined) |

The three primitives share a common foundation: no server management, pay-per-use billing, managed networking, and Firecracker virtualization. The detailed behavior of Web Functions and MicroVMs is outside this module's scope, so only their existence and characteristics are covered ([Section 10.5](#105-items-we-could-not-verify)).

> — Source: [What is AWS Lambda?](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)

### 3.2 Event Sources That Invoke Lambda 🆕

Event sources can be grouped as follows (this is not an exhaustive list).

| Category | Examples |
|---|---|
| Data stores | Amazon S3, Amazon DynamoDB, Amazon Kinesis, Amazon Cognito |
| Endpoints | Amazon API Gateway, AWS IoT, AWS Step Functions |
| Development and management tools | AWS CloudFormation, AWS CodePipeline, Amazon CloudWatch |
| Event and message services | Amazon EventBridge, Amazon SES, Amazon SNS |

The current "Services that can invoke Lambda functions" table has **28 entries** and states the invocation method for each.

| Invocation method | Services |
|---|---|
| Event source mapping | Amazon MSK, self-managed Apache Kafka, Amazon DocumentDB, Amazon DynamoDB, Amazon Kinesis, Amazon MQ, Amazon SQS |
| Event-driven, **synchronous** | Amazon API Gateway, Amazon Cognito, Connect Customer, Application Load Balancer, Amazon Data Firehose, Amazon Lex, Amazon S3 Batch, Amazon VPC Lattice |
| Event-driven, **asynchronous** | AWS CloudFormation, Amazon CloudWatch Logs, AWS CodeCommit, AWS CodePipeline, AWS Config, AWS IoT, Amazon SES, Amazon SNS, Amazon S3, Amazon EventBridge Scheduler (time based) |
| Synchronous or asynchronous | Amazon EventBridge (asynchronous for event buses and rules, synchronous or asynchronous for pipes), AWS Step Functions |
| Secret rotation | AWS Secrets Manager |

How the grouping above differs from the current table:

- 🆕 **Amazon Alexa** and **AWS CloudTrail** are not in the current table. Absence from the table does not mean invocation is impossible, so we do not assert that (the `AddPermission` API still has an `EventSourceToken` parameter documented "for Alexa Smart Home functions").
- 🆕 "Amazon CloudWatch" became **Amazon CloudWatch Logs** in the table.
- 🆕 Table entries that are not among the category examples above: Amazon DocumentDB, Amazon MQ, Amazon MSK, self-managed Apache Kafka, Application Load Balancer, Amazon EventBridge Scheduler, Amazon Data Firehose, Amazon Lex, Amazon S3 Batch, Amazon VPC Lattice, Connect Customer, AWS Config, AWS CodeCommit.
- 🆕 Beyond event-driven invocation, you can also use Lambda with Amazon EC2, self-managed Apache Kafka, and Kubernetes.
- 🆕 A function can have **multiple triggers**. Each trigger acts as an independent client, and each event Lambda passes to your function has data from **only one trigger**. Triggers are stored and managed by **the service that generates the events**, not by Lambda.

> — Source: [Invoking Lambda with events from other AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html)

### 3.3 Anatomy of a Lambda Function

A Lambda function is made up of: **trigger + access permissions + code (handler function, other) + runtime + layers + configuration (concurrency, memory, timeout)**.

| Component | Description |
|---|---|
| Code | Contains the handler function and other code. The handler function runs whenever an event occurs |
| Runtime | Lambda supports runtimes for language-specific environments, and you can also create your own custom runtime |
| Layers | Provide shared code or a custom runtime |
| Permissions | A Lambda function needs permissions that define what it can interact with |
| Trigger | An AWS service configured to invoke the function, or an event source mapping resource within Lambda that reads items from a stream or queue and invokes the function |
| Configuration | Concurrency, memory allocation, timeout, and so on |

What the runtime is responsible for:

- Running the function's setup code
- Reading the handler name from an environment variable
- Reading invocation events from the Lambda runtime API
- Passing event data to the function handler
- Posting the handler's response back to Lambda

Current documentation also defines the runtime as "a language-specific environment that relays invocation events, context information, and responses between Lambda and the function."

### 3.4 Supported Runtimes 🔄

The runtimes are sometimes listed as **"Node.js, Java, Python, .NET Core, Go, Ruby,"** but **this list differs from current reality.** The `.NET Core` family (`dotnetcore1.0`, `2.0`, `2.1`, `3.1`) reached end of support between May 2019 and April 2023, and `go1.x` on January 8, 2024. For new code, use `.NET 10`, and run Go on an OS-only runtime (`provided.al2023`).

Each major language release has a unique **runtime identifier** such as `nodejs24.x` or `python3.14`, and changing the major version means changing the identifier yourself (AWS cannot guarantee backward compatibility between major versions, so this is a customer-driven operation).

Here is the current supported runtimes table (21 rows, as of December 22, 2026). **The projected deprecation dates are for planning purposes and are subject to change.**

| Name | Identifier | Operating system | Projected deprecation |
|---|---|---|---|
| Node.js 26 | `nodejs26.x` | Amazon Linux 2023 | 2029-04-30 |
| Node.js 24 | `nodejs24.x` | Amazon Linux 2023 | 2028-04-30 |
| Node.js 22 | `nodejs22.x` | Amazon Linux 2023 | 2027-05-30 |
| Python 3.15 | `python3.15` | Amazon Linux 2023 | 2029-06-30 |
| Python 3.14 | `python3.14` | Amazon Linux 2023 | 2029-06-30 |
| Python 3.13 | `python3.13` | Amazon Linux 2023 | 2029-06-30 |
| Python 3.12 | `python3.12` | Amazon Linux 2023 | 2028-10-31 |
| Python 3.11 | `python3.11` | Amazon Linux 2 | 2027-06-30 |
| Java 25 | `java25` | Amazon Linux 2023 | 2029-06-30 |
| Java 21 | `java21` | Amazon Linux 2023 | 2029-06-30 |
| Java 17 | `java17.al2023` | Amazon Linux 2023 | 2029-06-30 |
| Java 11 | `java11.al2023` | Amazon Linux 2023 | 2029-06-30 |
| Java 8 | `java8.al2023` | Amazon Linux 2023 | 2029-06-30 |
| Java 17 | `java17` | Amazon Linux 2 | 2027-06-30 |
| Java 11 | `java11` | Amazon Linux 2 | 2027-06-30 |
| Java 8 | `java8.al2` | Amazon Linux 2 | 2027-06-30 |
| .NET 10 | `dotnet10` | Amazon Linux 2023 | 2028-11-14 |
| Ruby 4.0 | `ruby4.0` | Amazon Linux 2023 | 2029-03-31 |
| Ruby 3.4 | `ruby3.4` | Amazon Linux 2023 | 2028-03-31 |
| Ruby 3.3 | `ruby3.3` | Amazon Linux 2023 | 2027-03-31 |
| OS-only runtime | `provided.al2023` | Amazon Linux 2023 | 2029-06-30 |

A few things to note:

- 🆕 **Amazon Linux 2 reached its end of life on June 30, 2026.** AL2-based runtimes (`java8.al2`, `java11`, `java17`, `python3.11`) receive patches for critical and selected important AL2 security issues, in addition to language runtime patches, until the deprecation dates in the table. AWS recommends upgrading to an AL2023-based runtime as soon as possible, and provides AL2023-based Java 8, 11, and 17 runtimes for customers who cannot change their Java version.
- 🆕 **All supported runtimes support both x86_64 and arm64** (see [Section 6.13](#613-arm64-aws-graviton-architecture)).
- 🆕 Go and Rust run on an **OS-only runtime** (`provided.al2023`). For other languages or language versions, you can create a **customer-managed runtime**, which the documentation recommends, or put the language runtime in the function package or a layer and run it on an OS-only runtime (BYOL).
- 🆕 Lambda provides managed runtimes for a new language version only when the release reaches the **long-term support (LTS)** phase, and does not provide managed runtimes for versions that are not scheduled for LTS. The target launch months for upcoming runtimes are Ruby 4.1 (March 2027), Java 29 (October 2027), Node.js 27 (November 2027), Python 3.16 (November 2027), and .NET 12 (December 2027), and they can change.

**Runtimes that have already been deprecated (excerpt, as of December 22, 2026)** 🆕

The runtimes below are past their deprecation dates. `python3.10`, `dotnet8`, `dotnet9`, `provided.al2`, and `nodejs20.x` were deprecated in 2026 and moved from the supported runtimes table to the deprecated table, while `python3.8` (used in the Lab 4 example command), `go1.x`, and the `.NET Core` family (names from older runtime lists) were deprecated much earlier. After deprecation you can still invoke functions, but security patches and technical support stop. Do not use these for new functions, and upgrade to a supported runtime.

| Name | Identifier | Deprecation date | Block function create | Block function update |
|---|---|---|---|---|
| .NET 8 | `dotnet8` | 2026-11-10 | 2027-07-29 | 2027-08-31 |
| .NET 9 (container only) | `dotnet9` | 2026-11-10 | N/A | N/A |
| Python 3.10 | `python3.10` | 2026-10-31 | 2027-07-29 | 2027-08-31 |
| OS-only runtime (Amazon Linux 2) | `provided.al2` | 2026-07-31 | 2027-07-29 | 2027-08-31 |
| Node.js 20 | `nodejs20.x` | 2026-04-30 | 2027-07-29 | 2027-08-31 |
| Python 3.9 | `python3.9` | 2025-12-15 | 2027-07-29 | 2027-08-31 |
| Python 3.8 | `python3.8` | 2024-10-14 | 2027-07-29 | 2027-08-31 |
| Go 1.x | `go1.x` | 2024-01-08 | 2024-02-08 | 2027-08-31 |
| .NET Core 3.1 | `dotnetcore3.1` | 2023-04-03 | 2023-04-03 | 2023-05-03 |

`dotnetcore1.0` (2019-06-27), `dotnetcore2.0` (2019-05-30), `dotnetcore2.1` (2022-01-05), and other deprecated runtimes are in the same deprecated table. Some block dates in the table are set later than the usual 30 and 60 days ([Section 3.5](#35-runtime-deprecation-policy-and-timeline)).

> — Source: [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

> — Source: [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html)

### 3.5 Runtime Deprecation Policy and Timeline 🆕

Runtime deprecation is one of the most frequently encountered topics in practice, so here it is.

The standard deprecation policy is to deprecate a runtime when any major component of it (usually the language runtime, sometimes the operating system) reaches the end of community LTS and security updates are no longer available. After deprecation you **can still invoke your functions indefinitely**, but security patches and technical support stop.

| Phase | When | What happens |
|---|---|---|
| Deprecation notice period | At least **180 days** before deprecation | Email and Health Dashboard notifications. Affected functions are listed in the Health Dashboard Scheduled changes tab and in the Trusted Advisor check |
| Deprecation | Deprecation date | Security updates stop and functions are no longer eligible for technical support. **You can no longer create or update functions in the console**, but the AWS CLI, AWS SAM, and CloudFormation still work |
| Block function create | At least **30 days** after deprecation | Creation of new functions is blocked. You can still update code and configuration for existing functions through the CLI, SAM, or CloudFormation |
| Block function update | At least **60 days** after deprecation | Code and configuration updates for existing functions are blocked. You can still upgrade to a supported runtime, but rolling back to the deprecated runtime may be blocked |

Shared responsibility: Lambda curates and publishes security updates for supported managed runtimes and container base images, and applies them automatically by default. For functions deployed as container images, **you are responsible for rebuilding from the latest base image and redeploying**, and **deprecation notifications are not available** for container image functions. In all cases, updating your function code and its dependencies is your responsibility.

🆕 For some runtimes, Lambda delays the block-function-create and block-function-update dates beyond the minimum 30 and 60 days above, and it does not start blocking before the dates in the Section 3.4 tables. For a customer-managed runtime, the runtime publisher sets the deprecation schedule, and Lambda doesn't send deprecation notifications.

🆕 For new Regions, Lambda does not support runtimes that are set to be deprecated within the next 6 months.

> — Source: [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html)

> — Source: [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

### 3.6 The AWS SDK Included in the Runtime 🔄

The statement "the runtimes for Python and Node.js include the SDK, so you don't need to bundle these SDKs with your code" has a **correct premise but a conclusion that is the opposite of current guidance.**

| Item | Content |
|---|---|
| Fact | The Node.js, Python, and **Ruby** runtimes include a version of the AWS SDK |
| Current guidance 🔄 | To maintain full control of your dependencies and to **maximize backward compatibility** during automatic runtime updates, documentation recommends that you **always include the SDK modules your code uses (along with any dependencies) in your deployment package or in a Lambda layer** |
| When to use the included SDK | Only when you can't include additional packages in your deployment — for example when you create your function using the **Lambda console code editor** or using **inline function code in a CloudFormation template** |
| Updates | Lambda periodically updates the versions of the AWS SDKs included in these runtimes, and these updates can cause subtle changes in function behavior |

🆕 A concrete case where this matters in practice: **recursive loop detection** (see [Section 6.7](#67-recursive-loop-detection)) requires a minimum SDK version (Python `boto3` 1.24.46 and `botocore` 1.27.46 or higher), so detection does not work if the version included in the runtime is lower.

> — Source: [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

---

## 4. AWS Lambda Invocation Models

### 4.1 Three Invocation Models

There are three invocation models.

| Model | Shape | Example sources |
|---|---|---|
| Synchronous (direct invocation) | `/order` → Amazon API Gateway → Lambda function | Amazon API Gateway |
| Asynchronous (push) | Event queue → Lambda function → destination | Amazon SNS, Amazon S3 |
| ESM — event source mapping (polling) | Source stream / source batch → event source mapping → Lambda function → destination | Amazon DynamoDB, Amazon Kinesis |

#### Synchronous Invocation (Direct Invocation)

Lambda runs the function and waits for a response. The function runs as soon as it is invoked. When the function finishes, Lambda returns the response from the function's code along with additional data such as the status code and the version of the function that ran. **This invocation model has no built-in retry.** You can invoke synchronously from the console, the AWS CLI, or the AWS SDKs, and many AWS services such as Amazon Cognito and Amazon API Gateway invoke Lambda functions synchronously.

Synchronous is the default. The `Invoke` API `InvocationType` defaults to `RequestResponse` and the response status code is 200.

#### Asynchronous Invocation (Push) 🔄

Lambda places the event in a queue, and a separate process reads events from the queue and runs the function. When the event is added to the queue, Lambda returns one of the following.

- A success response with no additional information (status code **202**)
- An error indicating that the event could not be added to the event queue

To invoke asynchronously from the CLI or an SDK, set `InvocationType` to `Event`.

```bash
# AWS CLI v2 requires the --cli-binary-format option
aws lambda invoke \
  --function-name my-function \
  --invocation-type Event \
  --cli-binary-format raw-in-base64-out \
  --payload '{ "key": "value" }' response.json
```

🔄 A common `invoke` example passes a JSON string directly to `--payload`. **AWS CLI version 2 requires `--cli-binary-format raw-in-base64-out`.** To make it the default, run `aws configure set cli-binary-format raw-in-base64-out`. The output file contains no information but is still created when you run the command, and if Lambda can't add the event to the queue the error message appears in the command output.

> — Source: [Invoking a Lambda function asynchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html)

#### ESM — Event Source Mapping (Polling) 🆕

An event source mapping is a **Lambda resource** that reads items from stream and queue-based services and invokes a function with batches of records. It is generally designed for services that do not invoke Lambda functions directly. Resources called **event pollers** inside the ESM actively poll for new messages.

Seven services use ESM.

| Service |
|---|
| Amazon DynamoDB |
| Amazon DocumentDB (with MongoDB compatibility) |
| Amazon Kinesis |
| Amazon MQ |
| Amazon Managed Streaming for Apache Kafka (Amazon MSK) |
| Self-managed Apache Kafka |
| Amazon SQS |

🆕 It helps to know the **batching behavior**. Lambda invokes your function when one of these three criteria is met.

| Criterion | Content |
|---|---|
| The batching window reaches its maximum | `MaximumBatchingWindowInSeconds` (0–300 seconds). The default is **0 seconds** for Kinesis, DynamoDB, and SQS, and **500 ms** for MSK, self-managed Kafka, Amazon MQ, and DocumentDB |
| The batch size is met | `BatchSize`. The minimum is 1; the default and maximum depend on the event source |
| The payload size reaches **6 MB** | You cannot modify this limit |

🆕 ESM processes each event **at least once** and duplicate processing can occur, so documentation strongly recommends making your function code **idempotent**. By default, if your function returns an error the ESM reprocesses the entire batch and pauses processing for the affected shard to ensure in-order processing. For stream sources (DynamoDB and Kinesis) you can configure the maximum number of retries, and you can also configure the ESM to send an invocation record to a destination when it discards a batch.

🆕 **Provisioned mode** is available for Amazon MSK, self-managed Kafka, and Amazon SQS. It lets you define minimum and maximum limits for dedicated polling resources, which auto-scale 3 times faster and provide 16 times higher capacity. Using provisioned mode incurs additional costs.

> — Source: [How Lambda processes records from stream and queue-based event sources](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html)

#### DynamoDB Stream Polling Rate

Lambda polls the stream for new records **at a base rate of 4 times per second.**

🆕 Additional details:

- `ParallelizationFactor` (1–10, default 1) lets you process one shard with more than one concurrent Lambda invocation, and **in-order processing is still ensured at the item (partition and sort key) level**.
- Stream polling during ESM creation and updates is **eventually consistent**, so specifying `LATEST` as the starting position could miss events during creation or updates. Specify `TRIM_HORIZON` to ensure no events are missed.
- For single-Region tables you can design for up to **two** Lambda functions to read from the same DynamoDB Streams shard at the same time; for global tables the recommendation is **one**.

> — Source: [Using AWS Lambda with Amazon DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html)

### 4.2 Function Invocation and Retries

Retry behavior differs by invocation model.

| Invocation | Retries |
|---|---|
| Synchronous | No retries (the service may retry depending on the error) |
| Asynchronous | Built-in retries (2) |
| Poll-based | Depends on the event source |

Supplementary detail from current documentation:

- Synchronous — When you invoke a function directly, Lambda does not automatically retry errors related to your function code and you decide the retry strategy. When an AWS service invokes synchronously, that service decides whether to retry. For example, Amazon S3 batch operations retries when the function returns a `TemporaryFailure` response code, and **API Gateway always relays the error response back to the requester**.
- Poll-based — ESMs that read from streams retry the **entire batch** of items, and repeated errors block processing of the affected shard, so monitor the `IteratorAge` metric to detect stalled shards. For ESMs that read from a queue, the **visibility timeout and redrive policy on the source queue** determine the time between retries and the destination for failed events.

### 4.3 Asynchronous Retry Behavior and Configuration 🔄

For asynchronous invocation, **what is configurable is the number of retries and the maximum event age; there is no parameter for the retry interval itself.**

| Situation | Behavior |
|---|---|
| The function returns an error | By default Lambda **retries twice more**, waiting **one minute** between the first two attempts and **two minutes** between the second and third. Function errors include errors returned by the function's code and runtime errors **such as timeouts** |
| Throttling (429) and system errors (500-series) | Lambda returns the event to the queue and retries for up to **6 hours by default**. The retry interval increases exponentially from 1 second after the first attempt to a maximum of 5 minutes. If the queue contains many entries, Lambda increases the retry interval and reduces the rate at which it reads events |
| When the queue is very long | New events might age out before Lambda sends them to your function. Events that expire or fail all processing attempts are **discarded** |
| Even without errors | The queue itself is **eventually consistent**, so your function might receive the same event multiple times. If the function can't keep up with incoming events, events might also be deleted from the queue without being sent to the function |

The two configurable settings:

| Setting | Content |
|---|---|
| `MaximumEventAgeInSeconds` | The maximum time Lambda keeps an event in the asynchronous event queue. In the console this is "Maximum age of event," **up to 6 hours** |
| `MaximumRetryAttempts` | The maximum number of times Lambda retries when the function returns an error. In the console this is "Retry attempts," **between 0 and 2** |

You configure these on a function, version, or alias. `put-function-event-invoke-config` **overwrites** any existing configuration, so use `update-function-event-invoke-config` to change only some options.

```bash
# Maximum event age of 1 hour and no retries
aws lambda put-function-event-invoke-config \
  --function-name error \
  --maximum-event-age-in-seconds 3600 \
  --maximum-retry-attempts 0
```

> — Source: [How Lambda handles errors and retries with asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html)

### 4.4 Invocation Record Destinations and the DLQ 🔄

There are **five** invocation record destinations, and the primary path for asynchronous failure handling is an on-failure destination rather than a DLQ (see below).

| Destination | Required execution role permission | Notes |
|---|---|---|
| Amazon SQS standard queue | `sqs:SendMessage` | Lambda passes the invocation record as the `Message` |
| Amazon SNS standard topic | `sns:Publish` | Passed as the `Message`. Amazon SNS has a 256 KB maximum message size, so delivery can fail when an asynchronous payload approaches 1 MB |
| **Amazon S3 bucket** 🆕 | `s3:PutObject`, `s3:ListBucket` | **On failure only.** Stored as a JSON object using the naming convention `aws/lambda/async/<function-name>/YYYY/MM/DD/...` |
| AWS Lambda function | `lambda:InvokeFunction` | The invocation record is passed as the payload |
| Amazon EventBridge event bus | `events:PutEvents` | Passed as the `detail`. `source` is `lambda` and `detail-type` is either "Lambda Function Invocation Result - Success" or "- Failure" |

You can configure separate destinations for successful and failed events. On failure sends a record when the event fails all processing attempts or exceeds the maximum age; On success sends a record when the function successfully processes an asynchronous invocation.

How the DLQ relates to on-failure destinations 🔄:

| Item | On-failure destination | DLQ |
|---|---|---|
| Position in current documentation | The primary path | An **alternative** to an on-failure destination |
| Configuration scope | Function, version, alias | **Function level only** |
| What it sends | An invocation record including details about the function's response | **Only the content of the event** (no response details) |
| Supported targets | SQS, SNS, S3, Lambda, EventBridge | SQS standard queue, SNS standard topic (FIFO not supported) |

The DLQ message attributes are `RequestID`, `ErrorCode` (the HTTP status code), and `ErrorMessage` (the first 1 KB of the error message). If Lambda can't send a message to the DLQ, it deletes the event and emits the `DeadLetterErrors` metric.

🆕 **If you're using Amazon SQS as an event source, configure a dead-letter queue on the Amazon SQS queue itself and not on the Lambda function.**

🆕 To prevent a function from triggering, you can set reserved concurrency to zero, but for an asynchronously invoked function that makes Lambda send new events to the configured DLQ or on-failure destination **without any retries**. To process the events that were sent during that time, you must consume them from the queue or destination.

> — Source: [Capturing records of Lambda asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html)

### 4.5 Execution Environment Lifecycle 🔄

The execution environment moves through these stages. The first two are the **cold start** and the invoke stage is the **warm start**.

```text
  download code
      │
      ▼
  initialize environment      ┐
  (extensions, bootstrap       │ cold start
   runtime, function init)     ┘
      │
      ▼
  invoke (run function handler)  ← warm start (environment reused)
      │
      ▼
  shut down (notify extensions, remove environment)
```

Here are the current phase names and details.

| Phase | Content |
|---|---|
| `Init` | Start all extensions (Extension init) → bootstrap the runtime (Runtime init) → run the function's static code (Function init) → (SnapStart only) before-checkpoint runtime hooks. 🆕 **The `Init` phase is limited to 10 seconds**, and if all three tasks do not complete within 10 seconds Lambda retries `Init` at the time of the first invocation using the configured function timeout (a suppressed init) |
| `Restore` 🆕 | **SnapStart only.** Resumes the execution environment from the persisted snapshot and runs any after-restore runtime hooks. If the runtime load and hooks do not complete within the 10-second limit, you get a `SnapStartTimeoutException` |
| `Invoke` | Runs the function handler. **The function's timeout setting limits the duration of the entire `Invoke` phase.** For example, with a 360-second timeout the function and all extensions must complete within 360 seconds. There is no independent post-invoke phase |
| `Shutdown` | Notifies extensions and removes the environment |

🆕 Each phase starts with an event that Lambda sends to the runtime and all registered extensions, and the runtime and each extension indicate completion with a `Next` API request. When all have completed and there are no pending events, Lambda **freezes** the execution environment.

🆕 The 10-second `Init` limit does not apply to functions using provisioned concurrency, SnapStart, or Lambda Managed Instances; their initialization code can run for up to 15 minutes (the limit is **130 seconds or the configured function timeout, whichever is higher**, up to 900 seconds).

🆕 If the function crashes or times out during the `Invoke` phase, Lambda resets the execution environment. The reset behaves like a `Shutdown` event and **does not clear the `/tmp` directory content before the next `Init` phase.** If a crash or timeout occurs during `Init`, Lambda emits error information in the `INIT_REPORT` log.

> — Source: [Understanding the Lambda execution environment lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html)

On code storage, Lambda always provides at-rest encryption, but the storage location is not a single place. 🔄 Lambda always provides at-rest encryption for environment variables, files you upload (including deployment packages and layer archives), event source mapping filter criteria objects, and durable execution data. The storage location defaults to **Lambda-managed storage** (300 GB unzipped per account per Region), with **self-managed S3 code storage** using your own S3 bucket as an option. With self-managed storage, Lambda does not store a copy of your source code and encryption at rest is managed by your S3 bucket configuration.

> — Source: [Data encryption at rest for AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/security-encryption-at-rest.html)

### 4.6 Cold Starts and Warm Starts 🆕

Beyond defining both terms, it helps to know **how often and how long** they happen.

| Item | Content |
|---|---|
| Cold start | The two steps of downloading code and setting up the environment. **You are charged for this time** and it adds latency to your overall invocation duration |
| Warm start | After the invocation completes the execution environment is frozen and Lambda retains it for a period of time. During that time, another request for the same function can reuse the environment |
| Frequency 🆕 | **Under 1% of invocations** |
| Duration 🆕 | **From under 100 ms to over 1 second** |
| Where it is common 🆕 | More common in **development and test functions**, which are invoked less frequently, than in production workloads |

🆕 Factors that affect static initialization (code outside the handler) latency are the size of the function package (imported libraries, dependencies, and **layers**), the amount of code and initialization work, and the performance of libraries and services in setting up connections. Documentation suggests importing only the libraries you need, lazily loading variables in the global scope when objects are used only in certain execution paths, and moving global variables used only for the lifetime of a single invocation into handler-local scope.

> — Source: [Understanding the Lambda execution environment lifecycle — Cold starts and latency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html)

### 4.7 Concurrency 🔄

Here is how execution environments handle requests.

- New invocation requests are handled by an available execution environment. If none is available or environments are busy, a new one is created to handle the request, and **this new environment does not share resources with other execution environments.**
- A runtime may be unavailable if it was terminated after a period without events.
- A function's **default timeout is 3 seconds**, and you can set it in 1-second increments up to **1,800 seconds (30 minutes)**. For Lambda Managed Instances functions, asynchronous invocations and event source mapping invocations (except Amazon MQ and Amazon DocumentDB) allow up to 5,400 seconds (90 minutes). Duration is counted from when the code starts running until it returns or otherwise ends, rounded up to the nearest millisecond.
- The serverless service decision guide states this maximum as 15 minutes, so the documents disagree ([Section 2.4](#24-fargate-compared-with-lambda)).
- A service that invokes your function synchronously might stop waiting before the function finishes. The function keeps running until it returns or reaches its timeout, and you are charged for that duration. How long callers wait: API Gateway REST APIs 29 seconds by default, API Gateway HTTP APIs 30 seconds at most, and Amazon Cognito user pool triggers 5 seconds.

> — Source: [Configure Lambda Event Function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html)

> — Source: [Invoking Lambda with events from other AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html)

🆕 The current concurrency definition and formula:

```text
Concurrency = (average requests per second) * (average request duration in seconds)
```

For example, a function averaging 200 ms that receives 5,000 requests per second at peak has a concurrency of `5,000 * 0.2 = 1,000`. The total concurrency limit per Region per account is **1,000 by default** and can be increased on request.

#### Reserved Concurrency and Provisioned Concurrency 🔄

There are two ways to control concurrency, and **they serve different purposes.**

| Item | Reserved concurrency | Provisioned concurrency |
|---|---|---|
| What it sets | **Both the maximum and minimum** number of concurrent instances allocated to the function | The number of **pre-initialized** execution environment instances |
| Purpose | Guarantee concurrency for critical functions and prevent overwhelming downstream resources such as database connections | **Reduce cold start latency.** Designed for double-digit millisecond responses |
| Effect on other functions | Reserved concurrency cannot be used by any other function. The rest is shared from the unreserved pool | Reduces the unreserved pool (even when unused) |
| Charges | **No additional charge** | **Additional charges apply** |
| Applies to | The function | **Not `$LATEST`.** Only published versions or aliases pointing to versions |
| Upper bound | Counts toward the account concurrency limit | Unreserved account concurrency **minus 100** (the remaining 100 is for functions that aren't using reserved concurrency) |

You can allocate both for the same function, but **provisioned concurrency cannot exceed reserved concurrency.** With provisioned concurrency, Lambda runs initialization code at allocation time, so move as much initialization as possible outside the handler. Documentation recommends adding a **10% buffer** on top of the concurrency your function typically needs (220 for a peak of 200).

Configuration APIs: `PutProvisionedConcurrencyConfig`, `GetProvisionedConcurrencyConfig`, `ListProvisionedConcurrencyConfigs`, `DeleteProvisionedConcurrencyConfig`.

```bash
# Allocate 100 units of provisioned concurrency to the BLUE alias of my-function
aws lambda put-provisioned-concurrency-config --function-name my-function \
  --qualifier BLUE \
  --provisioned-concurrent-executions 100
```

> — Source: [Configuring provisioned concurrency for a function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html)

#### Concurrency Scaling Rate 🔄

This item was once called **"burst concurrency"** with a value of "up to 1,000 concurrent executions per 10 seconds per function." The value is unchanged; the name changed.

| Item | Content |
|---|---|
| Current name | **Concurrency scaling rate.** In the quota table it is the concurrency scaling limit |
| Value | For **each function** in each Region, 1,000 execution environment instances every 10 seconds (equivalently, 10,000 requests per second every 10 seconds) |
| Nature | A **function-level** limit, distinct from the account-level concurrency limit. Each function scales independently |
| Refill | Lambda makes a best attempt to refill the rate **continuously over time** rather than in one refill every 10 seconds |
| Accrual | **Unused portions do not accrue.** At any instant the rate is at most 1,000; not using it in one 10-second interval does not give you 2,000 in the next |
| When exceeded | If requests come in faster than the scaling rate or the function is at maximum concurrency, additional requests fail with a **throttling error (429)** |

> — Source: [Lambda scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html)

### 4.8 Minimizing Cold Starts 1/2

There are two ways to reduce cold starts.

| Approach | Description |
|---|---|
| Schedule a Lambda function | Create a schedule to run the function at a specific interval. A time-based invocation from EventBridge Scheduler keeps the function warm in advance |
| Provisioned concurrency | Pre-initialize a specified number of Lambda execution environments so they wait for events in a warm-start state |

EventBridge scheduled rules are a legacy feature. The documentation recommends using **EventBridge Scheduler** to invoke targets on a schedule, and Scheduler invokes Lambda functions asynchronously. Running a function on a schedule is covered here.

> — Source: [Tutorial: Schedule a AWS Lambda function](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-run-lambda-schedule.html)

> — Source: [Invoke a Lambda Event Function on a schedule](https://docs.aws.amazon.com/lambda/latest/dg/with-eventbridge-scheduler.html)

The current definition and constraints of provisioned concurrency are in [Section 4.7](#47-concurrency). The constraint that **it cannot be applied to `$LATEST`** trips people up most often in labs. If your function has an event source, make sure that event source points to the alias or version that has provisioned concurrency configured; otherwise your function won't use the provisioned environments.

### 4.9 Minimizing Cold Starts 2/2 — Lambda SnapStart 🆕

The second way to reduce cold starts is Lambda SnapStart. The essentials:

- Significantly improves startup performance
- Initializes the function when a new version is published
- Resumes the execution environment from a cached snapshot

Here is how it works. When you publish a function version, Lambda initializes the function, takes a **Firecracker MicroVM snapshot** of the memory and disk state of the initialized execution environment, encrypts it, and caches it for low-latency access. On the first invocation of the version and as invocations scale up, Lambda resumes new execution environments from the cached snapshot instead of initializing from scratch. Lambda maintains several copies of each snapshot for resiliency and automatically patches them with the latest runtime and security updates.

Here is the current baseline for SnapStart's coverage and pricing.

| Item | Current |
|---|---|
| Supported runtimes 🆕 | **Java 11 and later, Python 3.12 and later, .NET 8 and later.** Supported with the Lambda base images for those runtimes in both ZIP and container image deployment formats |
| Performance wording 🆕 | **"As low as sub-second startup performance"** |
| Pricing 🆕 | **No additional cost for Java managed runtimes only.** Otherwise, snapshot caching charges (minimum 3 hours) and restoration charges apply |

🆕 Constraints to keep in mind:

- Other managed runtimes (for example `nodejs24.x`, `ruby4.0`) and **OS-only runtimes are not supported.** The SnapStart documentation states the .NET support range as ".NET 8 and later." `.NET 8` was deprecated on November 10, 2026 ([Section 3.4](#34-supported-runtimes)).
- **Provisioned concurrency, Amazon EFS, Amazon S3 Files, and ephemeral storage greater than 512 MB are not supported.**
- You can use SnapStart **only on published function versions and aliases that point to versions**, not on `$LATEST`.
- It works best with function invocations at scale; **functions that are invoked infrequently might not experience the same improvements.**
- Applications that depend on **uniqueness of state** must verify that function code is resilient to snapshot operations. If initialization code generates unique IDs, secrets, or entropy that gets included in the snapshot, that content will not be unique across execution environments. The state of connections established during initialization is not guaranteed either, so validate and re-establish them as needed.
- If strict cold start latency requirements can't be met by SnapStart, documentation directs you to **provisioned concurrency**.

> — Source: [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html)

---

## 5. Permissions

### 5.1 The Two Categories of Permissions

Lambda permissions fall into two broad categories.

| Permission type | What it is for |
|---|---|
| Invocation permission | The permissions an event source needs to communicate with the Lambda function. Depending on the invocation model (push or pull), you grant these using the execution role or a resource-based policy. A resource-based policy is managed either by adding statements with the `AddPermission` API or with a full JSON policy |
| Execution permission | The permissions a Lambda function needs to access other AWS resources in your account. You grant these by creating an IAM role (the **execution role**) |

The same content, organized by who is accessing what:

| Category | Description |
|---|---|
| Permissions the function needs | Defined in a special IAM role called the **execution role**. **Every Lambda function must have an execution role** and at a minimum it needs CloudWatch access (the `AWSLambdaBasicExecutionRole` managed policy) |
| Permissions others need to access the function | **Identity-based policies**, **resource-based policies**, or **ABAC** (attribute-based access control) using tags 🆕 |

🆕 Evaluation rule: when a user tries to access a Lambda resource, Lambda considers **both the user's identity-based policies and the resource's resource-based policy**. When an **AWS service** such as Amazon S3 calls your function, Lambda considers **only the resource-based policy**.

> — Source: [Managing permissions in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html)

The permission model document path is now `lambda-permissions.html`.

### 5.2 Invocation Permission Is Required Even in the Same Account 🔄

A caller must have permission to invoke a function regardless of the account relationship. Contrary to the common belief that "no explicit permission is needed in the same account," an IAM user or role in the same account still needs permission to invoke the function. From the invocation troubleshooting document:

> Your user, or the role that you assume, must have permission to invoke a function. This requirement also applies to Lambda functions and other compute resources that invoke functions.

Without the permission you get this error:

```text
User: arn:aws:iam::123456789012:user/developer is not authorized to perform:
lambda:InvokeFunction on resource: my-function
```

The fix is to add the AWS managed policy **`AWSLambdaRole`** to your user, or add a custom policy that allows the `lambda:InvokeFunction` action on the target function. The IAM action name `lambda:InvokeFunction` refers to the `Invoke` Lambda API operation.

To summarize:

| Caller | What is required |
|---|---|
| An IAM user or role in the same account | `lambda:InvokeFunction` in an **identity-based policy**. A resource-based policy is not required |
| An IAM principal in a different account | Both — an identity-based policy plus the function's resource-based policy |
| An AWS service (S3, SNS, and so on) | The function's **resource-based policy** (Lambda evaluates only the resource-based policy in this case) |

In the same account you may not need to add a separate resource-based policy, but you still cannot omit the `lambda:InvokeFunction` permission in an identity-based policy.

> — Source: [Troubleshoot invocation issues in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-invocation.html)

### 5.3 Push or Direct Invocation Model

In the push model, an event source pushes the event to Lambda or invokes the function directly. Three permission elements are involved in this path.

```text
event source ──(1. push event / direct invoke)──▶ [resource-based policy] ──▶ Lambda
                                                                              │
                                            (2. process the event)           │
   services ◀──── [IAM execution role + permissions policy] ◀────────────────┘
```

| Element | Role |
|---|---|
| Resource-based policy | Grants other accounts and AWS services permission to use Lambda resources |
| IAM execution role | Grants the function permission to access AWS services and resources |
| Permissions policy | Grants the execution role the required resource permissions |

Using an Amazon S3 trigger as the example: to invoke your function, Amazon S3 needs permission from the function's **resource-based policy**. When you configure an Amazon S3 trigger in the Lambda console, the console modifies the resource-based policy to allow Amazon S3 to invoke the function if the bucket name and account ID match. If you configure the notification in Amazon S3 instead, you use the Lambda API to update the policy. If your function uses the AWS SDK to manage Amazon S3 resources, it also needs **Amazon S3 permissions in its execution role**.

🆕 When you create a trigger in the console, Lambda **automatically adds** the required permissions to the function's resource-based policy.

> — Source: [Process Amazon S3 event notifications with Lambda](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html)

### 5.4 Ways to Configure a Resource-Based Policy 🆕

There are **two methods** for granting invocation permission, and the full JSON policy is currently recommended.

| Method | Tools | Characteristics |
|---|---|---|
| **Full JSON policy** 🆕 (recommended) | Console, CLI `put-resource-policy`, `PutResourcePolicy` API | You can use the **complete range** of IAM global condition keys, add multiple statements with multiple principals, and create explicit **`Deny`** statements. Maximum size **20 KB** |
| Individual permissions | Console, `AddPermission` API | Adds a single `Allow` statement. Condition keys are limited to `aws:SourceArn`, `aws:SourceAccount`, and `aws:PrincipalOrgID` |

A resource-based policy is a JSON document that defines `Principal` (the entity you grant permissions to), `Action` (the API actions to allow or deny), `Effect` (allow or deny), and `Resource` (the function, version, or alias). Optional elements include `Sid` and `Condition`.

🆕 **Overwrite warning**: `put-resource-policy` **replaces the entire** existing resource-based policy, including permissions created with `add-permission`. Conversely, `add-permission` appends a statement to the existing policy. To avoid unintentional overwrites, retrieve the existing policy and its `RevisionId` with `get-resource-policy` first and pass it via `--revision-id`.

```bash
# Retrieve the existing policy and its RevisionId
aws lambda get-resource-policy \
  --resource-arn arn:aws:lambda:us-east-2:123456789012:function:my-function

# Replace the policy, passing the RevisionId you retrieved
aws lambda put-resource-policy \
  --resource-arn arn:aws:lambda:us-east-2:123456789012:function:my-function \
  --policy file://policy.json \
  --revision-id a1b2c3d4-5678-90ab-cdef-EXAMPLE11111
```

🆕 Existing policies created with `AddPermission` continue to work without modification, and no changes to your function code are required.

Required IAM permissions:

| API action | Required permissions |
|---|---|
| `PutResourcePolicy` | `lambda:PutResourcePolicy`, `lambda:AddPermission`, `lambda:RemovePermission` |
| `GetResourcePolicy` | `lambda:GetResourcePolicy`, `lambda:GetPolicy` |
| `DeleteResourcePolicy` | `lambda:DeleteResourcePolicy`, `lambda:RemovePermission` |

> — Source: [Working with resource-based policies in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html)

### 5.5 The `AddPermission` API 🆕

Here are the parameters of `AddPermission`.

| Parameter | Required | Content |
|---|---|---|
| `FunctionName` (URI) | Yes | Function name (`my-function`), with alias (`my-function:v1`), function ARN, or partial ARN. Limited to 64 characters if you specify only the name |
| `Action` | Yes | The action the principal can use, for example `lambda:InvokeFunction` or `lambda:GetFunction` |
| `Principal` | Yes | The AWS service, AWS account, IAM user, or IAM role that invokes the function. For a service, narrow the scope with `SourceArn` or `SourceAccount` |
| `StatementId` | Yes | A statement identifier that differentiates the statement from others in the same policy (1–100 characters) |
| `Qualifier` (URI) | No | Add permissions to a published version or alias |
| `SourceArn` | No | The ARN of the AWS resource that invokes the function. Lambda configures the comparison using the `StringLike` operator |
| `SourceAccount` | No | The ID of the account that owns the resource. An S3 bucket can be deleted by its owner and recreated by another account, so use this together with `SourceArn` |
| `PrincipalOrgID` | No | Your AWS Organizations organization ID, to grant permissions to all accounts in the organization |
| `FunctionUrlAuthType` / `InvokedViaFunctionUrl` 🆕 | No | Related to function URLs (see [Section 6.14](#614-function-urls)) |
| `EventSourceToken` | No | A token for Alexa Smart Home functions |
| `RevisionId` | No | Update the policy only if the revision ID matches |

🆕 An important constraint: **Lambda does not support adding policies to version `$LATEST`.** Also, if you grant permission to a service principal without specifying the source, **other accounts could configure resources in their account to invoke your function**, so you must restrict it with `SourceArn` or `SourceAccount`.

On success the API returns HTTP 201 and the statement that was added. Key errors: `PolicyLengthExceededException` (the policy is too large), `PublicPolicyException` (the policy would grant public access), and `PreconditionFailedException` (`RevisionId` mismatch).

> — Source: [AddPermission (Lambda API Reference)](https://docs.aws.amazon.com/lambda/latest/api/API_AddPermission.html)

### 5.6 The Execution Role 🆕

The execution role is an IAM role that grants the function permission to access other AWS resources. The details:

| Item | Content |
|---|---|
| Definition | An IAM role that grants the function permission to access AWS services and resources |
| Assumption | Lambda **automatically** assumes the execution role when it invokes your function. You should avoid calling `sts:AssumeRole` in your function code. Only if the role must assume itself do you include the role itself as a trusted principal in its trust policy |
| Trust policy | Must specify the Lambda service principal **`lambda.amazonaws.com`** as a trusted service |
| Default | When you create a function in the console, Lambda creates a minimal-permission execution role that includes `AWSLambdaBasicExecutionRole` (logging events to CloudWatch Logs) |
| Least privilege | Before publishing to production, adjust the policy to include only the required permissions. **IAM Access Analyzer** reviews your CloudTrail logs over a date range you specify and generates a policy template with only the permissions the function actually used |

```bash
# Create the execution role with a trust policy
aws iam create-role \
  --role-name lambda-ex \
  --assume-role-policy-document file://trust-policy.json

# Attach basic execution permissions
aws iam attach-role-policy --role-name lambda-ex \
  --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": { "Service": "lambda.amazonaws.com" },
      "Action": "sts:AssumeRole"
    }
  ]
}
```

> — Source: [Defining Lambda function permissions with an execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html)

### 5.7 The ESM (Polling) Invocation Model and Managed Policies 🆕

In the pull model, Lambda polls the event source to fetch events and sends processing results to other services. An **IAM execution role** is involved in both directions.

```text
Lambda ──(1. poll the event source)──▶ event source
   │
   └──(2. process the event)──▶ services
   ▲
   └── IAM execution role (required on both sides)
```

When you use an event source mapping to invoke your function, Lambda uses the **execution role to read event data.** So you must grant the execution role permission to read from the stream or queue.

🆕 Here are the AWS managed policy names used for this.

| Managed policy | Permissions granted |
|---|---|
| `AWSLambdaDynamoDBExecutionRole` | Read records from a DynamoDB stream and write to CloudWatch Logs |
| `AWSLambdaKinesisExecutionRole` | Read events from a Kinesis data stream and write to CloudWatch Logs |
| `AWSLambdaSQSQueueExecutionRole` | Read a message from an SQS queue and write to CloudWatch Logs |
| `AWSLambdaMSKExecutionRole` | Read and access records from an MSK cluster, manage ENIs, and write to CloudWatch Logs |
| `AWSLambdaBasicExecutionRole` | Upload logs to CloudWatch |
| `AWSLambdaVPCAccessExecutionRole` | Manage ENIs within an Amazon VPC and write to CloudWatch Logs |
| `AWSXRayDaemonWriteAccess` | Upload trace data to X-Ray |
| `CloudWatchLambdaInsightsExecutionRolePolicy` | Write runtime metrics to CloudWatch Lambda Insights |

🆕 For some features the Lambda console attempts to add missing permissions to your execution role in a customer managed policy, and these policies can become numerous, so **attach the relevant AWS managed policies before enabling features.** When a service assumes a role in your account, you can include the `aws:SourceAccount` and `aws:SourceArn` global condition context keys in the role trust policy to limit access to requests generated by expected resources (cross-service confused deputy prevention).

> — Source: [Working with AWS managed policies in the execution role](https://docs.aws.amazon.com/lambda/latest/dg/permissions-managed-policies.html)

---

## 6. Development

### 6.1 Development Options 🔄

You access Lambda through the **AWS Management Console / AWS CLI / AWS SDKs / development tools**. Here are the tools the current Lambda development tools document presents.

| Category | Content |
|---|---|
| Local development | **AWS Toolkit for VS Code** — local function development, debugging, and testing with direct deployment to Lambda |
| IaC | **AWS SAM, AWS CDK, CloudFormation** |
| CI/CD 🆕 | **GitHub Actions** — automate Lambda deployments from your repository. The Deploy Lambda function action offers a declarative YAML interface and handles credentials through OIDC |
| Libraries 🆕 | **Powertools for AWS Lambda** — an open-source developer toolkit for Python, TypeScript/Node.js, Java, and .NET. Structured logging, tracing, metrics, parameter retrieval, secrets management, and idempotency patterns |
| Workflows and events 🆕 | Lambda **durable functions**, AWS Step Functions, Amazon EventBridge |

> — Source: [Development tools for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html)

The PyCharm toolkit is now part of the **AWS Toolkit for JetBrains**. The JetBrains toolkit includes toolkits for CLion (C and C++), GoLand (Go), IntelliJ (Java), WebStorm (Node.js), Rider (.NET), PhpStorm (PHP), PyCharm (Python), RubyMine (Ruby), and DataGrip (database management), and lets you create, update, run, and debug Lambda functions remotely and locally.

> — Source: [Working with the AWS Toolkit for JetBrains](https://docs.aws.amazon.com/toolkit-for-jetbrains/latest/userguide/welcome.html)

### 6.2 The Lambda Console Code Editor 🔄

You can upload your code as a Lambda function or write it directly in the Lambda console code editor. The old "inline editing in the console: 3 MB" limit is a thing of the past, and **there is no 3 MB item in the current quota table.** The conditions for using the code editor are these two:

| Condition | Content |
|---|---|
| Runtime | The function must use one of the **interpreted language runtimes** (Python, Node.js, or Ruby) |
| Size | The deployment package must be smaller than **50 MB (unzipped)** |

**Function code for functions with container image deployment packages cannot be edited directly in the console.** The console creates a Lambda function with a single source file, and for scripting languages you can edit that file and add more files. When you save your code the console creates a .zip file archive deployment package, and you apply the edits by choosing **Deploy** in the **DEPLOY** section.

🆕 Using layers reduces your package size and can unlock usage of the code editor (see [Section 6.11](#611-layers)).

> — Source: [Creating and updating Python Lambda functions using .zip files](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html)

### 6.3 Planning a Lambda Function — Programming Model

Three dimensions to consider when planning a function.

| Item | Content |
|---|---|
| Programming model | You can use processes, threads, `/tmp`, and sockets, and you use the AWS SDKs |
| Stateless | Persist data in external storage, and assume no affinity with or access to the underlying infrastructure |
| Monitoring and logging | Use request, error, and throttle metrics, built-in logs to Amazon CloudWatch Logs, and AWS X-Ray integration |

Recommendations for the planning stage:

- You can use common languages and operating system features such as creating additional threads and processes.
- Instead of creating metrics inside your function code, use **Lambda metrics and CloudWatch alarms**. You can configure alarms based on the expected runtime.
- Use logging libraries and Lambda metrics and dimensions to identify application errors (ERR, ERROR, WARNING).

The runtime's bundled SDK needs care regarding freshness, so it is covered separately in [Section 3.6](#36-the-aws-sdk-included-in-the-runtime).

### 6.4 AWS X-Ray Integration 🆕

Here are the details of the X-Ray integration.

| Item | Content |
|---|---|
| Tracing modes | **`Active`** — Lambda automatically creates trace segments for function invocations and sends them to X-Ray. **`PassThrough`** — propagates only the tracing context to downstream services |
| Permissions | When you activate tracing in the console, Lambda adds the required permissions to the execution role. Otherwise, attach the **`AWSXRayDaemonWriteAccess`** policy to the execution role |
| Sampling | X-Ray doesn't trace all requests. The sampling rate is **1 request per second plus 5 percent of additional requests**, and you can't configure it per function |
| Segments | **2 segments per trace**: `AWS::Lambda` (preparing the execution environment — scheduling the MicroVM, creating or unfreezing an environment, downloading code and layers) and `AWS::Lambda::Function` (the work done by the function). An error on the `AWS::Lambda` segment means a Lambda service issue; an error on `AWS::Lambda::Function` means a function issue |
| Subsegments | Under the function segment: `Initialization`, `Invocation`, `Overhead` (plus `Restore` for SnapStart). You can extend the `Invocation` subsegment with the X-Ray SDK, but you can't access the function segment directly or record work done outside the handler invocation scope |
| Not supported | Functions with MSK, self-managed Apache Kafka, Amazon MQ (ActiveMQ and RabbitMQ), or Amazon DocumentDB **event source mappings do not currently support X-Ray tracing** |

> — Source: [Visualize Lambda function invocations using AWS X-Ray](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html)

### 6.5 Lambda Function: The Handler

The handler has three parts: the **handler function** (the function to run on invocation), the **event object** (the data sent on invocation), and the **context object** (provides information about the current runtime environment).

The handler is a specific code method (Java, C#) or function (Node.js, Python) that you create and include in your package. You specify the handler when you create the Lambda function, and each supported language has its own requirements for defining and referencing the handler. The handler takes two arguments: the **event object** and the **context object (optional)**.

| Argument | Description |
|---|---|
| Event object | Structure and content vary by event source. An event generated by API Gateway includes the path, query string, and request body, while an event Amazon S3 generates when a new object is created includes bucket and new object details |
| Context object | Content and structure vary by language runtime, but at a minimum it includes AWS RequestId, Timeout (time remaining), and Logging (CloudWatch Logs stream information) |

Best practices:

- **Separate the Lambda handler (entry point) from your core logic.** This makes the function more unit-testable.
- **Don't use recursive code.** Recursive code can lead to unintended invocation volume and escalated costs (see [Section 6.7](#67-recursive-loop-detection)).

### 6.6 Example: Amazon S3 Event

Here is the JSON structure of the event Amazon S3 sends to your function. In the example below, only the `principalId` value is replaced with a placeholder. An IAM principal unique ID is not a secret, but it has the same shape as an access key and trips secret scanners. Every other value is as documented.

```json
{
  "Records": [
    {
      "eventVersion": "2.1",
      "eventSource": "aws:s3",
      "awsRegion": "us-east-2",
      "eventTime": "2019-09-03T19:37:27.192Z",
      "eventName": "ObjectCreated:Put",
      "userIdentity": { "principalId": "AWS:AIDA_EXAMPLE_PRINCIPAL_ID" },
      "requestParameters": { "sourceIPAddress": "205.255.255.255" },
      "responseElements": {
        "x-amz-request-id": "D82B88E5F771F645",
        "x-amz-id-2": "vlR7PnpV2Ce81l0PRw6jlUpck7Jo5ZsQjryTjKlc5aLWGVHPZLj5NeC6qMa0emYBDXOo6QBU0Wo="
      },
      "s3": {
        "s3SchemaVersion": "1.0",
        "configurationId": "828aa6fc-f7b5-4305-8584-487c791949c1",
        "bucket": {
          "name": "amzn-s3-demo-bucket",
          "ownerIdentity": { "principalId": "A3I5XTEXAMAI3E" },
          "arn": "arn:aws:s3:::lambda-artifacts-deafc19498e3f2df"
        },
        "object": {
          "key": "b21b84d653bb07b05b1e6b33684dc11b",
          "size": 1305107,
          "eTag": "b21b84d653bb07b05b1e6b33684dc11b",
          "sequencer": "0C0F6F405D6ED209E1"
        }
      }
    }
  ]
}
```

🆕 A caution to keep in mind: **if your function writes to the same bucket that triggers it, it can run in an infinite loop.** Use two buckets, or configure the trigger to apply only to a prefix used for incoming objects. Also, `s3.object.key` contains a **URL-encoded** object key name, so processing it as plain text throws a `NoSuchKey` error for names with spaces (`james beswick.jpg`).

> — Source: [Process Amazon S3 event notifications with Lambda](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html)

> — Source: [Troubleshoot execution issues in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-execution.html)

### 6.7 Recursive Loop Detection 🆕

The traditional response to recursive code was "immediately set the function's concurrent execution limit to 0 to throttle all invocations while you fix the code." **Lambda now detects certain types of recursive loops and stops them automatically.**

| Item | Content |
|---|---|
| Default behavior | When Lambda detects a recursive loop, it **stops your function being invoked and notifies you.** If your design intentionally uses recursive patterns, you can change the function configuration to allow recursive invocation |
| Detection method | Uses **AWS X-Ray tracing headers** to track events. It works without turning on X-Ray active tracing, is on by default for all AWS customers, and is **free** |
| Threshold | A sequence of invocations caused by the same triggering event is a **chain of requests**. If your function is invoked approximately **16 times** in the same chain, Lambda stops the next invocation in that chain. Invocations from other triggers are unaffected |
| Detection scope | Loops between your functions and **Amazon SQS, Amazon S3, Amazon SNS, and Amazon EventBridge custom event buses**, plus **loops comprised only of Lambda functions** (invoking each other synchronously or asynchronously). When another service such as Amazon DynamoDB forms part of the loop, Lambda **can't currently detect and stop it** |
| SDK requirement | Detection requires a minimum SDK version: Python `boto3` 1.24.46 and `botocore` 1.27.46, Node.js SDK v2 2.1147.0 and v3 3.105.0, Java 8 and 11 2.17.135, Java 17 2.20.81, Java 21 2.21.24, .NET 3.7.293.0, Ruby 3.134.0, PHP 3.232.0, Go V2 SDK 1.57.0, or higher |
| Notifications | Health Dashboard (it can take up to 3.5 hours to appear) and email. CloudWatch metrics let you monitor the number of recursive invocations Lambda stopped |
| Stopped events | If you have an on-failure destination or DLQ configured, Lambda also sends the event from the stopped invocation there. Using **the same resource that invokes your function** as the destination creates another loop |

**The manual measure above is still valid.** Loops involving services like DynamoDB are not detected, so documentation recommends combining setting reserved concurrency to zero with CloudWatch alarms, billing alarms, and AWS Cost Anomaly Detection.

> — Source: [Use Lambda recursive loop detection to prevent infinite loops](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html)

### 6.8 The Context Object 🔄

The context object provides an item that returns the "time remaining" in all three languages. All three context documents describe it only as returning **"the number of milliseconds left before the execution times out"** and **do not set a fixed default.** The value is calculated against the timeout configured for the function, so there is no per-language default. The function timeout itself defaults to 3 seconds with a maximum of 1,800 seconds (30 minutes).

Here are the context members for the three languages.

| Python | Java | .NET (C#) |
|---|---|---|
| `get_remaining_time_in_millis` (method) | `getRemainingTimeInMillis()` | `RemainingTime` (`TimeSpan`) |
| `function_name` | `getFunctionName()` | `FunctionName` |
| `function_version` | `getFunctionVersion()` | `FunctionVersion` |
| `invoked_function_arn` | `getInvokedFunctionArn()` | `InvokedFunctionArn` |
| `memory_limit_in_mb` | `getMemoryLimitInMB()` | `MemoryLimitInMB` |
| `aws_request_id` | `getAwsRequestId()` | `AwsRequestId` |
| `log_group_name` | `getLogGroupName()` | `LogGroupName` |
| `log_stream_name` | `getLogStreamName()` | `LogStreamName` |
| `identity` (mobile apps) 🆕 | `getIdentity()` (mobile apps) | `Identity` (mobile apps) |
| `client_context` (mobile apps) 🆕 | `getClientContext()` (mobile apps) | `ClientContext` (mobile apps) |
| — | `getLogger()` | `Logger` |

🆕 The Python context **also has `identity` and `client_context`.** `identity` contains `cognito_identity_id` and `cognito_identity_pool_id`, and `client_context` contains `client.installation_id`, `client.app_title`, `client.app_version_name`, `client.app_version_code`, `client.app_package_name`, `custom`, and `env`.

🆕 The Java context object interface is in the **`aws-lambda-java-core`** library, and you can implement it to create a context class for testing. The Python context object is a class defined in the **Lambda runtime interface client**, and Powertools for AWS Lambda (Python) provides an interface definition for type hints.

```python
import time

def lambda_handler(event, context):
    # Log invocation and environment information from the context object
    print("Lambda function ARN:", context.invoked_function_arn)
    print("CloudWatch log stream name:", context.log_stream_name)
    print("CloudWatch log group name:", context.log_group_name)
    print("Lambda Request ID:", context.aws_request_id)
    print("Lambda function memory limits in MB:", context.memory_limit_in_mb)
    # Add a 1 second delay so you can see the time remaining decrease
    time.sleep(1)
    print("Lambda time remaining in MS:", context.get_remaining_time_in_millis())
```

> — Source: [Using the Lambda context object to retrieve Python function information](https://docs.aws.amazon.com/lambda/latest/dg/python-context.html)

> — Source: [Using the Lambda context object to retrieve Java function information](https://docs.aws.amazon.com/lambda/latest/dg/java-context.html)

### 6.9 Example: Function Handlers

#### Python

The syntax and example for a Python handler.

```python
def handler_name(event, context):
    ...
    return some_value
```

```python
def my_handler(event, context):
    # Build a message from the data in the input event and return it
    message = 'Hello {} {}!'.format(event['first_name'],
                                   event['last_name'])
    return {
        'message': message
    }
```

🆕 The handler naming rule current documentation states: the handler name is derived from **the name of the file the handler function is in and the name of the function**. If the file is `lambda_function.py` and the function is `lambda_handler`, the handler is **`lambda_function.lambda_handler`**, which is the default handler name for functions created in the console.

🆕 JSON to Python type conversion: object→`dict`, array→`list`, number→`int` or `float`, string→`str`, Boolean→`bool`, null→`NoneType`.

> — Source: [Define Lambda function handler in Python](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html)

#### Java

The syntax and example for a Java handler.

```text
MyOutput output handlerName(MyEvent event, Context context)
{
    ...
}
```

```java
package example;

import com.amazonaws.services.lambda.runtime.Context;
import com.amazonaws.services.lambda.runtime.RequestHandler;

public class Hello implements RequestHandler<Integer, String> {
    // The input type is an integer and the output type is a string
    public String myHandler(int myCount, Context context) {
        return String.valueOf(myCount);
    }
}
```

When you package this code with its dependencies and create the Lambda function, specify **`example.Hello::myHandler`** (`package.class::method-reference`) as the handler. The first handler parameter can be event data (published by an event source such as S3) or custom input that you supply.

The `com.amazonaws.services.lambda.runtime` package is the **`aws-lambda-java-core`** library, not AWS SDK for Java v1, and **current official examples use the same imports.**

#### C#

The syntax and example for a C# handler.

```text
myOutput HandlerName(MyEvent event, ILambdaContext context) {
    ...
}
```

```csharp
using Amazon.Lambda.Core;

// Specify the JSON serializer at the assembly level
[assembly: LambdaSerializer(typeof(Amazon.Lambda.Serialization.SystemTextJson.DefaultLambdaJsonSerializer))]

namespace SimpleLambda
{
    public class Function
    {
        public string FunctionHandler(string input, ILambdaContext context)
        {
            return $"Hello {input}!";
        }
    }
}
```

You define the Lambda function handler as an instance or static method in a class. To access the Lambda context object, define a parameter of type `ILambdaContext`. This interface gives you access to the current function's name, memory limit, remaining runtime, and logging information.

**`DefaultLambdaJsonSerializer` (SystemTextJson) is still used in the current official context documentation example.**

> — Source: [Define Lambda function handler in C#](https://docs.aws.amazon.com/lambda/latest/dg/csharp-handler.html)

### 6.10 Example: Lambda Function (Python) — Lab Code 🔄

The lab code that converts a note to speech.

```python
# Initialize outside the handler so the function is easier to unit test
dynamoDBResource = boto3.resource('dynamodb')
pollyClient = boto3.client('polly')
s3Client = boto3.client('s3')

def lambda_handler(event, context):
    # Pull user parameters from the event and the environment
    userId = event['userId']
    noteId = event['noteId']
    voiceId = event['voiceId']
    mp3Bucket = os.environ['MP3_BUCKET_NAME']
    ddbTable = os.environ['Notes_Table']
    # Get the note text from the database
    text = getNote(dynamoDBResource, ddbTable, userId, noteId)
    # Save an MP3 file locally using the output from Polly
    filePath = createMP3File(pollyClient, text, voiceId, noteId)
    # Host the file on S3, accessed through a presigned URL
    signedURL = hostFileOnS3(s3Client, filePath, mp3Bucket, userId, noteId)
    return signedURL
```

This code shows three patterns: it pulls information from the event, reads configuration from environment variables, and separates the handler from the core logic.

**Initializing outside the handler is still the recommended pattern.** The current official Python example also initializes the SDK client and logger outside the handler, and documentation explains that this takes advantage of execution environment reuse to improve performance.

🔄 The first line, `boto3.resource('dynamodb')`, needs a caveat. The Resources page in the Boto3 documentation states:

> The AWS Python SDK team does not intend to add new features to the resources interface in boto3. Existing interfaces will continue to operate during boto3's lifecycle. Customers can find access to newer service features through the client interface.

Existing code keeps working, so **this is not a problem for the lab.** For new code, `boto3.client('dynamodb')` is the safer choice. Also, resource instances are **not thread safe** and should not be shared across threads or processes; create a new one per thread.

> — Source: [Boto3 Resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html)

### 6.11 Layers

The essential properties of layers.

| Item | Content |
|---|---|
| Format | A **.zip file archive** containing code other than business logic, such as libraries, custom runtimes, and other dependencies |
| Purpose | Share code across multiple versions of the same function or across functions. Reduces storage usage and keeps deployment packages small so they download faster during a cold start |
| Versions | **A deployed layer is an immutable version.** Creating a new layer produces version 1 and each published update increments the number. Each layer version is identified by a unique ARN and you must **specify the exact layer version** when adding it to a function |
| Count | **Up to 5 per function**, counting toward the standard Lambda deployment size limit |
| Sharing | Zipping dependencies into the build makes it hard to share them with other functions, accounts, or third parties or to propagate changes. Separating them into a layer makes this sharing easier |

🆕 Items to keep in mind:

- When you add a layer, Lambda extracts the layer contents into the **`/opt` directory** in the execution environment. All natively supported runtimes include paths to specific directories within `/opt`.
- **Layers work only with functions deployed as a .zip file archive.** For functions defined as a container image, you do not use layers; you package your preferred runtime and all dependencies in the image.
- A fifth reason to use layers: **locking an embedded SDK version.** The embedded SDKs might change without notice, so a layer with a specific version means the function always uses the layer version.
- **Layers are not recommended for Go and Rust functions.** Including dependencies with the compiled executable avoids loading additional assemblies during initialization, which is better for cold starts.

Layers come in **AWS managed layers** and **partner or third-party layers**. Their specific names are outside what could be verified, so this document does not add them (see [Section 10.5](#105-items-we-could-not-verify)).

> — Source: [Managing Lambda dependencies with layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html)

### 6.12 Environment Variables 🔄

The basic properties of environment variables and how to set them.

| Item | Content |
|---|---|
| Purpose | Adjust the function's behavior without updating code |
| Storage | Stored in the function's **version-specific configuration** and made available to the function / **Encrypted at rest** |

```bash
aws lambda update-function-configuration --function-name my-function \
  --environment "Variables={BUCKET=my-bucket,KEY=file.txt}"
```

In addition, here is what to keep in mind.

| Item | Content |
|---|---|
| Total size limit 🆕 | **4 KB** for all environment variables associated with the function, in aggregate |
| Key rules 🆕 | Start with a letter and be at least two characters. Only letters, numbers, and the underscore (`_`). Names reserved by Lambda are not allowed |
| Version locking | You define them on the unpublished version, and when you publish a version they are **locked** for that version |
| Evaluation 🆕 | Environment variables are **not evaluated before invocation.** Any value you define is treated as a literal string, so perform variable evaluation in your function code |
| **Overwrite warning** 🆕 | When you apply environment variables with `update-function-configuration`, the **entire contents of the `Variables` structure is replaced.** To retain existing variables when adding a new one, include all existing values in your request |
| Sensitive information 🆕 | For database credentials, API keys, and authorization tokens, documentation recommends **AWS Secrets Manager** instead of environment variables |

🔄 **The overwrite warning directly affects the lab scenario.** If you set `TABLE_NAME` when creating the function and then a later configuration update specifies only `MP3_BUCKET_NAME` and `Notes_Table`, `TABLE_NAME` **disappears.** To retain existing values, read the current configuration with `get-function-configuration` and pass them all, and pass the `RevisionId` from that output to `update-function-configuration` to ensure values don't change between when you read and when you update.

Details on encryption at rest 🆕:

| Item | Content |
|---|---|
| Default (server-side) | Lambda **always** provides at-rest encryption with an AWS KMS key. The default is an **AWS managed key** that Lambda creates in your account and manages permissions for, and **you are not charged to use it** |
| Customer managed key | Choose this to control rotation of the KMS key or to meet your organization's requirements. Then **only users in your account with access to that KMS key** can view or manage the function's environment variables, and standard AWS KMS charges apply |
| In transit (client-side) | Enabling helpers for encryption in transit encrypts environment variables client-side. The function needs the `kms:Decrypt` permission |
| Required KMS permissions | `kms:ListAliases` to view keys in the console, `kms:CreateGrant` and `kms:Encrypt` to configure a customer managed key on a function, `kms:Decrypt` to view and manage encrypted environment variables |

> — Source: [Working with Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html)

> — Source: [Securing Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars-encryption.html)

### 6.13 arm64 (AWS Graviton) Architecture 🆕

You can select an instruction set architecture when you create a function. **All supported runtimes now support both x86_64 and arm64.**

| Item | Content |
|---|---|
| Choices | **arm64** (64-bit ARM for AWS Graviton processors), **x86_64** |
| Benefits | arm64 functions can achieve **significantly better price and performance** than the equivalent x86_64 function. Consider it for compute-intensive workloads such as high-performance computing, video encoding, and simulation. Lambda manages the underlying hardware and does not guarantee a specific processor generation, so your function might run on different Graviton generations depending on regional hardware availability, and your code only needs to be compatible with arm64 (AArch64), not a specific chipset. All Graviton generations provide a larger L2 cache per vCPU, which improves latency for web and mobile backends, microservices, and data processing systems, and improved encryption performance through Arm cryptographic extensions |
| Migration requirements | The deployment package must contain only open-source components and source code you control, and each third-party library or package must provide an **arm64 version** |
| Code compatibility | Code added through the embedded code editor probably runs on either architecture without modification. Uploaded code must be replaced with code compatible with the target architecture, and you must **check each layer and extension** for compatibility. Container image functions require a new image |
| Deployment approach | Documentation recommends using alias routing configuration (weighted aliases) to split traffic between the x86 and arm64 versions and compare performance and latency |
| Default | If you don't specify `Architectures` in `CreateFunction`, the default is **`x86_64`** |

> — Source: [Selecting and configuring an instruction set architecture for your Lambda function](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html)

### 6.14 Function URLs 🆕

There are two ways to invoke Lambda over HTTP: placing Amazon API Gateway in front, or attaching a function URL directly to the function.

| Item | Content |
|---|---|
| Definition | A dedicated HTTP(S) endpoint for your Lambda function |
| Format | `https://<url-id>.lambda-url.<region>.on.aws`. Once created, the **endpoint never changes** |
| Networking | Dual stack-enabled, supporting IPv4 and IPv6. Accessible **only through the public internet**; AWS PrivateLink is not supported |
| Security | Uses **resource-based policies** for access control and supports CORS. The auth type is `AWS_IAM` or `NONE` |
| Applies to | Any function **alias** or the `$LATEST` unpublished version. You can't add a function URL to any other function version |
| Configuration | CLI `create-function-url-config`, CloudFormation `AWS::Lambda::Url` resource |

```bash
# Add an IAM-authenticated function URL to the prod alias
aws lambda create-function-url-config \
    --function-name my-function \
    --qualifier prod \
    --auth-type AWS_IAM
```

Setting the auth type to `NONE` bypasses IAM authentication and creates a **public endpoint that anyone can invoke**. Unless this is a lab or demo, use `AWS_IAM`, and when you do use `NONE`, be sure you know what you are exposing.

> — Source: [Creating and managing Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html)

### 6.15 Response Streaming 🆕

Here are the details of response streaming, where a function sends its result incrementally.

| Item | Content |
|---|---|
| Paths | Lambda function URLs, the `InvokeWithResponseStream` API (SDK or direct API calls), and the Amazon API Gateway proxy integration |
| Payload | Streaming responses can return payloads up to **200 MB**, compared to the 6 MB maximum for buffered responses |
| Bandwidth | The first **6 MB is uncapped**; beyond that, a maximum of **2 MBps** |
| Benefits | Improves **time to first byte (TTFB)**. Your function doesn't need to fit the entire response in memory, which for very large responses can reduce the memory you need to configure |
| Supported runtimes | Among managed runtimes, **Node.js only**. For other languages including Python, use a custom runtime with a custom Runtime API integration or the Lambda Web Adapter |
| Caution | Streaming responses incur cost and **are not interrupted or stopped when the invoking client connection is broken.** You are billed for the full function duration, so be careful configuring long timeouts |
| Console testing | When testing through the console you'll **always see responses as buffered** |
| VPC | In a VPC environment, function URLs do not support response streaming; use the `InvokeWithResponseStream` API with an interface VPC endpoint for Lambda |

> — Source: [Response streaming for Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html)

### 6.16 Using the Lambda API

The four core APIs for working with functions.

| API | Description |
|---|---|
| `CreateFunction` | Creates a Lambda function from a deployment package. The package type can be **ZIP or a container image** |
| `UpdateFunctionCode` | Updates the Lambda function's code. **After you create a version, you can't modify code that is already deployed** |
| `UpdateFunctionConfiguration` | Modifies the **version-specific settings** of a Lambda function |
| `Invoke` | Invokes a Lambda function synchronously or asynchronously |

🆕 Current details on `CreateFunction`:

| Item | Content |
|---|---|
| Required parameters | `Code`, `FunctionName`, `Role` |
| Container image | Set `PackageType` to `Image` and specify the Amazon ECR image URI in `Code`. **You do not need to specify `Handler` or `Runtime`** |
| .zip archive | Set `PackageType` to `Zip`, specify the .zip location in `Code`, and **you must specify `Handler` and `Runtime`** |
| Architecture | The deployment package code must be compatible with the target architecture, and if `Architectures` is omitted the default is `x86_64` |
| Function state | When you create a function, Lambda provisions an instance and supporting resources. If the function connects to a VPC this can take a minute or so, during which you can't invoke or modify it. Check `State`, `StateReason`, and `StateReasonCode` in the `GetFunctionConfiguration` response |
| Other parameters | `Environment`, `EphemeralStorage`, `Layers`, `MemorySize`, `Timeout`, `SnapStart`, `TracingConfig`, `VpcConfig`, `LoggingConfig`, `CodeSigningConfigArn`, `DurableConfig`, `CapacityProviderConfig`, `TenancyConfig`, and more |
| Code signing | You can use code signing with .zip deployment packages. If you specify a code-signing configuration ARN, Lambda checks for a valid signature from a trusted publisher on `UpdateFunctionCode` |

> — Source: [CreateFunction (Lambda API Reference)](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html)

### 6.17 Creating a Lambda Function (AWS CLI) 🔄

When reading a command that creates a .zip function with the CLI, there are two common pitfalls. Here is a form that contains them.

```bash
# A form containing the pitfalls (fails if used as-is)
aws lambda create-function --function-name dictate-function --handler app.lambda_handler \
  --runtime python3.8 -–role arn:aws:iam::111122223333:role/lambdaPollyRole \
  --environment Variables={TABLE_NAME=$notesTable} --zip-file fileb://dictate-function.zip
```

| Pitfall | Content |
|---|---|
| 🔄 `-–role` | Easily typeset with a **single hyphen plus an en dash (`–`)** instead of two hyphens, so the shell won't recognize it if you copy it verbatim. Every flag must use two hyphens |
| 🔄 `python3.8` | **Reached end of support on October 14, 2024.** Function creation is blocked from July 29, 2027, and function updates from August 31, 2027. Use a supported runtime for new code |

The account ID in the role ARN above is written as the documentation example `111122223333`. This is unrelated to the `--role` and `--runtime` pitfalls and does not affect how the command behaves.

The corrected form:

```bash
# Corrected: --role with two hyphens and a currently supported runtime
aws lambda create-function --function-name dictate-function \
  --handler app.lambda_handler \
  --runtime python3.13 \
  --role arn:aws:iam::111122223333:role/lambdaPollyRole \
  --environment Variables={TABLE_NAME=$notesTable} \
  --zip-file fileb://dictate-function.zip
```

**What you must specify to create a .zip function with the CLI** (current documentation):

| Parameter | Content |
|---|---|
| `--function-name` | The name of your function |
| `--runtime` | Your function's runtime |
| `--role` | The ARN of your function's execution role |
| `--handler` | The name of the handler method in your function code |
| .zip location | Locally, `--zip-file fileb://myFunction.zip`; from S3, `--code S3Bucket=...,S3Key=...,S3ObjectVersion=...` |

In the AWS CLI, the string `fileb://` indicates that the file data is a **binary object**.

🆕 **If your .zip file is smaller than 50 MB you can upload it from your local build machine; for larger files you must upload from an Amazon S3 bucket.** If you upload from S3 using the CLI, the bucket must be in the **same Region** as your function. For reference, the current official example uses `python3.14`.

The `"MemorySize": 128` you see in the function creation response is still the default memory value. 128 MB is the **lowest possible and default setting**, recommended only for simple functions that transform and route events (see [Section 7.2](#72-testing-goals-and-the-memory-cpu-relationship)).

> — Source: [Creating and updating Python Lambda functions using .zip files](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html)

### 6.18 Updating Function Configuration (AWS CLI)

The command that changes a function's configuration.

```bash
aws lambda update-function-configuration --function-name dictate-function \
  --environment Variables="{MP3_BUCKET_NAME=$apiBucket,Notes_Table=$notesTable}"
```

With `update-function-configuration` you can change configuration details such as memory, timeout, and environment variables. Here is what current documentation covers with this command, at a minimum.

| Target | Option |
|---|---|
| Memory | `--memory-size 1024` |
| Ephemeral storage | `--ephemeral-storage '{"Size": 1024}'` |
| Environment variables | `--environment "Variables={...}"` |
| Encryption key | `--kms-key-arn arn:aws:kms:...` |
| DLQ | `--dead-letter-config TargetArn=arn:aws:sns:...` |

**Remember that the environment variable structure is replaced in its entirety** (see [Section 6.12](#612-environment-variables)).

### 6.19 Versions and Aliases 🔄

Using aliases together with versions, you can switch which version is invoked through API Gateway stage variables. For example, with two aliases `Prod` and `Test`, configuring `...:dictate-function:${stageVariables.useAlias}` on the API Gateway side substitutes the stage variable `stageVariables.useAlias` with the alias name at runtime.

The basic concepts of versions and aliases:

- Publishing a new version increments the version number and preserves the previous version. Each version has a unique ARN.
- An alias is like a pointer to a specific function version and can be updated to point to a different version.
- Aliases let you avoid hard-coding a specific version into your application.

```bash
# Publish a new version
aws lambda publish-version --function-name my-function

# Create an alias that points to a specific version
aws lambda create-alias --function-name my-function --name alias-name \
  --function-version version-number --description " "
```

🔄 Notation note: the exact spelling of the unpublished version is **`$LATEST`** (uppercase).

🆕 The exact scope of version immutability:

| Item | Content |
|---|---|
| Immutable | The published version's **code, runtime, architecture, memory, layers, and most other configuration settings** |
| Configurable even on a published version | **Triggers, destinations, provisioned concurrency, asynchronous invocation settings, and database connections and proxies** |
| Version numbers | Lambda assigns **monotonically increasing** sequence numbers and **never reuses** them, even after you delete and recreate a function |
| Publishing condition | A new version is published **only if the code has never been published or has changed** from the last published version. If nothing changed, the version stays at the last published one |
| ARNs | A **qualified ARN** (with a version suffix) and an **unqualified ARN** (without). You **can't create an alias** from an unqualified ARN, and invoking with an unqualified ARN implicitly invokes `$LATEST` |
| Changes that qualify for version publication | Function code, environment variables, runtime, handler, layers, memory size, timeout, VPC configuration, DLQ configuration, IAM role, description, architecture, ephemeral storage size, package type, code storage mode, logging configuration, file system configuration, SnapStart, tracing configuration. **Operational settings such as reserved concurrency don't trigger publication** |

> — Source: [Manage Lambda function versions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html)

### 6.20 Weighted Aliases and Canary Deployments 🆕

An alias is not limited to pointing at a single version. **A single alias can split traffic between two versions.**

| Item | Content |
|---|---|
| Purpose | Expose a new version to only a portion of traffic and roll back quickly if needed — a **canary deployment**. Unlike blue/green, traffic is not switched all at once |
| Constraints | An alias can point to a **maximum of two** function versions. Both versions must have the **same execution role**, the **same DLQ configuration or none**, and **both must be published** (`$LATEST` is not allowed) |
| Setting weights | In the console, the weight (%) you give the additional version leaves the residual weight for the first version (10% for the additional version means 90% for the first) |
| Distribution | Lambda uses a **simple probabilistic model**, so at low traffic levels you might see a high variance between configured and actual percentages. Functions using provisioned concurrency can avoid spillover invocations by configuring more instances while alias routing is active |
| Determining the invoked version | The `START` log entry in CloudWatch Logs (`Version: 2`) and the **`x-amz-executed-version`** header on synchronous responses. For alias invocations, filter metrics by the `ExecutedVersion` dimension |

```bash
# Create an alias pointing to version 1 and send 3% of traffic to version 2
aws lambda create-alias \
  --name routing-alias \
  --function-name my-function \
  --function-version 1 \
  --routing-config AdditionalVersionWeights={"2"=0.03}

# Increase traffic to version 2 to 5%
aws lambda update-alias \
  --name routing-alias \
  --function-name my-function \
  --routing-config AdditionalVersionWeights={"2"=0.05}

# Shift all traffic. This also resets the routing configuration
aws lambda update-alias \
  --name routing-alias \
  --function-name my-function \
  --function-version 2 \
  --routing-config AdditionalVersionWeights={}
```

🆕 You can automate a **rolling deployment** with AWS CodeDeploy and AWS SAM. AWS SAM creates the alias (`AutoPublishAlias`), detects new code and publishes a version, and CodeDeploy shifts traffic according to `DeploymentPreference` (for example `Linear10PercentEvery2Minutes`, which shifts an additional 10 percent every 2 minutes) and rolls back if needed.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Resources:
  myDateTimeFunction:
    Type: AWS::Serverless::Function
    Properties:
      Handler: myDateTimeFunction.handler
      Runtime: nodejs24.x
      # Creates a live alias and automatically publishes a new version on code changes
      AutoPublishAlias: live
      DeploymentPreference:
        Type: Linear10PercentEvery2Minutes
```

> — Source: [Implement Lambda canary deployments using a weighted alias](https://docs.aws.amazon.com/lambda/latest/dg/configuring-alias-routing.html)

---

## 7. Testing

### 7.1 Testing and Debugging

Separating the dependencies you want to share out of the deployment package (function code) and uploading them as layers lets you test and debug your function code more effectively.

### 7.2 Testing Goals and the Memory-CPU Relationship

Testing has three goals.

- **Performance test** the function's memory
- **Load test** the function's timeout
- Understand Lambda **quotas**

The key point is that **increasing memory increases CPU capacity proportionally.**

| Item | Content |
|---|---|
| Proportional relationship | Lambda allocates CPU power **in proportion to the memory configured** |
| Reference point 🆕 | **At 1,769 MB a function has the equivalent of one vCPU** (one vCPU-second of credits per second) |
| Range | 128 MB to 10,240 MB in **1-MB increments** |
| Default | **128 MB.** The lowest possible setting, recommended only for simple functions that transform and route events |
| When to increase | Functions that use imported libraries, Lambda layers, Amazon S3, or Amazon EFS can perform better with more memory. If a function is CPU, network, or memory-bound, increasing memory can dramatically improve performance |
| How to find the right value 🆕 | Monitor with CloudWatch and set alarms when memory consumption approaches the configured maximum. For CPU-bound and IO-bound functions, monitor duration as well. You can also use the open-source **AWS Lambda Power Tuning** tool (which uses Step Functions to run concurrent versions at different memory allocations and measure performance) or **AWS Compute Optimizer** memory recommendations (x86_64 functions only) |

A function's memory usage is determined per invocation and visible in CloudWatch Logs. Analyze how long the function runs to determine the optimal timeout value, which matters especially when the function makes network calls to resources that may not handle Lambda's scaling.

> — Source: [Configure Lambda function memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html)

### 7.3 Ways to Test a Lambda Function 🔄

There are four ways to test a function.

| Method | Content |
|---|---|
| AWS Management Console | Event templates / custom payloads / use CloudWatch Logs (log group or log stream) |
| AWS CLI | Invoke a function or a specific function version / monitor through CloudWatch Logs |
| AWS SDKs | AWS Toolkits and IDEs. **Run the function locally or remotely. Running it locally requires configuring a runtime environment** |
| AWS SAM | Use AWS SAM with AWS Toolkits and a debugger to test and debug locally / provision resources consistently across environments |

#### Console Test Events 🆕

When you run a test in the console, Lambda invokes your function **synchronously** with the test event. If your function doesn't require input, use an empty document `{}`. There are two kinds of test event.

| Kind | Content |
|---|---|
| Private | Available **only to the event creator** and requires no additional permissions. You can save up to **10 per function** |
| Shareable 🆕 | Can be **shared with other users in the same AWS account**, who can edit them and invoke your function with them. Saved as schemas in an Amazon EventBridge schema registry named `lambda-testevent-schemas`, so you need permissions for **all** the relevant EventBridge schema registry API operations |

Choosing **Test** before saving creates an unsaved test event that Lambda preserves only for the duration of the session. For the Node.js, Python, and Ruby runtimes you can also create and run tests from the **TEST EVENTS** section on the **Code** tab. AWS SAM's `sam remote test-event` can invoke shareable test events.

🆕 Saving edits to a shareable test event **overwrites** that event. Deleting a function does not delete its associated shareable test event schemas, so clean those up manually from the EventBridge console.

> — Source: [Testing Lambda functions in the console](https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html)

#### AWS SAM Local Testing 🆕

Using AWS SAM with AWS Toolkits and a debugger, you can test and debug functions locally. `sam local` has four subcommands.

| Subcommand | Purpose |
|---|---|
| `sam local generate-event` | Generate AWS service events for local testing |
| `sam local invoke` | Initiate a **one-time** invocation of a Lambda function locally |
| `sam local start-api` | Run your Lambda functions using a local HTTP server |
| `sam local start-lambda` | Run your Lambda functions using a local HTTP server for use with the AWS CLI or SDKs |

Before using `sam local` you need the AWS SAM prerequisites and the AWS SAM CLI installed, and a basic understanding of `sam init`, `sam build`, and `sam deploy` is recommended.

> — Source: [Introduction to testing with the sam local command](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.html)

### 7.4 Invoking a Lambda Function (CLI) 🔄

The CLI syntax of `aws lambda invoke`.

```text
invoke
--function-name <value>
[--invocation-type <value>]
[--log-type <value>]
[--client-context <value>]
[--payload <value>]
[--qualifier <value>]
<outfile>
```

Here are the details of each parameter.

| Parameter | Content |
|---|---|
| `--function-name` | Function name (`my-function`), with alias (`my-function:v1`), function ARN, or partial ARN (`123456789012:function:my-function`). Limited to 64 characters if you specify only the name |
| `--invocation-type` | `RequestResponse` (**default**, synchronous) / `Event` (asynchronous) / `DryRun` (validates parameter values and verifies invoke permission without running the function) |
| `--log-type` | `None` or `Tail`. `Tail` includes the execution log in the response and **applies to synchronously invoked functions only.** The `X-Amz-Log-Result` response header contains the **last 4 KB of the execution log, base64-encoded** |
| `--client-context` | Information about the invoking client. Up to **3,583 bytes of base64-encoded data**, and Lambda passes the object to your function **only for synchronous invocations** 🆕 |
| `--payload` | The JSON input to your function. Enter it directly as `'{ "key": "value" }'` or give a file path as `file://payload.json`. **Maximum 6 MB synchronous, 1 MB asynchronous** 🔄 |
| `--qualifier` | A version number or alias. To invoke the latest version, qualify the ARN with `$LATEST` or leave it unqualified |
| `<outfile>` | The name of the file to save the output to |

Response status codes 🆕: `RequestResponse` **200**, `Event` **202**, `DryRun` **204**.

Response headers:

| Header | Content |
|---|---|
| `X-Amz-Function-Error` | If present, indicates that **an error occurred during function execution**, with details in the response payload |
| `X-Amz-Log-Result` | The last 4 KB of the execution log, base64-encoded |
| `X-Amz-Executed-Version` | The version of the function that executed. When you invoke with an alias, this indicates which version the alias resolved to |

This operation requires the **`lambda:InvokeFunction`** permission.

> — Source: [Invoke (Lambda API Reference)](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html)

### 7.5 Example: Invoking a Function 🔄

The command and output for invoking a function.

```bash
# AWS CLI v2 needs one more option
aws lambda invoke --function-name dictate-function \
  --payload '{"UserId": "newbie","NoteId": "2","VoiceId": "Joey"}' response.txt
```

```json
{
  "ExecutedVersion": "$LATEST",
  "StatusCode": 200
}
```

The response is captured in a file, and `response.txt` holds the location of the MP3 file.

🔄 **AWS CLI version 2 requires `--cli-binary-format raw-in-base64-out`.**

```bash
# Corrected: add the binary format option for CLI v2
aws lambda invoke --function-name dictate-function \
  --cli-binary-format raw-in-base64-out \
  --payload '{"UserId": "newbie","NoteId": "2","VoiceId": "Joey"}' response.txt
```

You can make it the default with `aws configure set cli-binary-format raw-in-base64-out`.

> — Source: [Invoking a Lambda function asynchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html)

### 7.6 Error Handling 🆕

Lambda errors fall into two categories.

| Category | Content |
|---|---|
| Invocation errors | Response error codes: **400 or 500 series**. Common error types — request (too large or invalid) / caller (not authorized) / account (maximum function instances reached, too many requests — concurrent execution limit of 1,000) |
| Function errors | Response header: **`X-Amz-Function-Error`**. Function error (determines your error handling strategy) / runtime error (timeout, syntax error) |

🆕 An easy fact to miss: **when your function code or the Lambda runtime returns an error, the status code in the response is still 200 OK.** The presence of an error is indicated only by the `X-Amz-Function-Error` header. The 400 and 500-series status codes are **reserved for invocation errors**. In other words, judging success by a 200 status code alone will miss function errors.

Where to find errors:

| Invocation method | Where errors appear |
|---|---|
| Direct invocation | In the response from Lambda |
| Asynchronous, ESM, or through another service | **Logs, a dead-letter queue, or an on-failure destination** |

🆕 The concurrent execution limit of 1,000 is still the **default quota**, and there are two more things to know.

- You can **request an increase** to tens of thousands.
- **New AWS accounts start with reduced concurrency and memory quotas** that AWS raises automatically based on your usage.

If your system relies on retries, your **code must be idempotent.** The ESM documentation states that event source mappings process each event at least once and duplicate processing can occur, so making function code idempotent is **strongly recommended**.

🆕 Two invocation errors you'll see often:

| Error | Cause and response |
|---|---|
| `Sandbox.Timedout` (Init phase timeout) | When the `Init` phase times out, Lambda re-runs `Init` on the next invocation request (a suppressed init). With a short timeout such as 3 seconds, `Init` can time out again or leave too little time for `Invoke`. Extend the timeout, increase memory (which increases CPU proportionally), or optimize initialization code |
| `lambda:InvokeFunction not authorized` | The caller lacks the `lambda:InvokeFunction` permission (see [Section 5.2](#52-invocation-permission-is-required-even-in-the-same-account)) |

> — Source: [Troubleshoot execution issues in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-execution.html)

---

## 8. Deployment

### 8.1 Packaging Considerations

Follow three principles when building a deployment package.

- Control the dependencies in your function's deployment package.
- Minimize the deployment package size to its runtime necessities.
- Minimize the complexity of your dependencies.

Lambda supports two types of deployment package: **container images** and **.zip file archives**.

Details for each principle:

| Principle | Content |
|---|---|
| Control dependencies | The Lambda runtime environment includes a number of libraries such as the AWS SDK for the Node.js and Python runtimes. Lambda **updates these libraries periodically** and these updates can introduce **subtle changes** in function behavior, so to have full control over your dependencies, package all of them in your deployment package |
| Minimize size | Reducing size shortens the time to download and unpack the package before invocation. For functions written in Java or .NET, don't upload the entire AWS SDK library; instead selectively depend on the modules you need (DynamoDB, Amazon S3 SDK modules, Lambda core libraries) |
| Minimize complexity | Aim for simpler frameworks that load quickly on execution context startup. For example, use a simpler Java dependency injection (IoC) framework such as Dagger or Guice rather than Spring Framework |

**The dependency control principle points in the same direction as current guidance** (see [Section 3.6](#36-the-aws-sdk-included-in-the-runtime)). Current documentation presents it as the default recommendation rather than the exception, and also offers **Lambda layers** as an alternative to the deployment package.

### 8.2 Deploying .zip File Archives

.zip deployment by language.

| .zip deployment by language | Node.js, Python, Ruby | Java | .NET Core |
|---|---|---|---|
| Target | A ZIP archive of code and dependencies | A ZIP file with all code and dependencies, or a standalone `.jar` | A ZIP file with all code or dependencies, or a standalone `.dll` |
| How | Install libraries using npm, pip, or other build/packaging tools | Use Maven, the Eclipse IDE plugin, or other build/packaging tools | Use Nuget, the Visual Studio plugin, or other build/packaging tools |
| Location | All dependencies must be at the **root level** | Compiled classes and resource files at the root level, required jars in the **`/lib` directory** | **All assemblies (`.dll`) at the root level** |

🔄 The **".NET Core"** label in the table above is no longer a current runtime name (see [Section 3.4](#34-supported-runtimes)). The currently supported managed runtime is `.NET 10` (`dotnet10`), and `.NET 8` and `.NET 9` were deprecated on November 10, 2026.

Language-specific notes:

- **Node.js, Ruby, and Python** — Create a .zip archive of your code and dependencies and set appropriate security permissions. **Zip the contents of the directory, not the directory itself.** The contents of the zip file are available as your Lambda function's current working directory.
- **Java** — Decide whether the deployment package is a .zip file or a standalone jar.
- **C#** — The deployment package is a .zip file with the function's compiled assembly and all assembly dependencies. It also includes `proj.deps.json` (which signals the function's dependencies to the runtime) and `proj.runtimeconfig.json` (which configures the runtime). Because Lambda projects are typically class libraries, `proj.runtimeconfig.json` is not included by default, so add the following to the publish command.

```text
/p:GenerateRuntimeConfigurationFiles=true
```

🆕 Upload path by size: **if your .zip file is smaller than 50 MB you can upload it from your local build machine**; for larger files you must upload from an **Amazon S3 bucket**. If you upload from S3 using the CLI, the bucket must be in the same Region as your function. A .zip generated from inline code in CloudFormation (`Code.ZipFile`) **cannot exceed 4 MB** and can't include external dependencies, so it must use the runtime's included SDK.

> — Source: [Creating and updating Python Lambda functions using .zip files](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html)

### 8.3 Deploying with Containers

Deploying with a container image follows four steps.

```text
1. Create the project and code
2. Build the container using an AWS base image (Lambda runtime interface client)
3. Upload the container to Amazon ECR (up to 10 GB uncompressed)
4. Create the Lambda function using the container image
```

Here are the core facts.

| Item | Content |
|---|---|
| Manifest formats | **Docker image manifest V2, schema 2** (Docker 1.10 and newer) and the **OCI Specifications v1.0.0 and up** |
| Size | **Maximum uncompressed image size of 10 GB, including all layers** |
| Runtime API | To use Lambda, the image must implement the **Lambda runtime API**, and AWS provides a **runtime interface client** for all supported runtimes. The implementations use an open-source license, are shared with the community, and are available through native package managers |
| Layers | **Container images do not use layers.** You package the required runtime, libraries, and dependencies into the image |

🆕 Items to keep in mind:

| Item | Content |
|---|---|
| Three kinds of base image | **AWS base images** (preloaded with a language runtime, a runtime interface client, and a **runtime interface emulator** for local testing), **AWS OS-only base images** (an Amazon Linux distribution plus the emulator, commonly used for compiled languages such as Go and Rust and for versions Lambda doesn't provide a base image for), and **non-AWS base images** (Alpine, Debian, and so on, which must include a runtime interface client for your language) |
| Changing the package type | **You cannot change the deployment package type (.zip ↔ container image) for an existing function.** You must create a new function |
| File system | The image must be able to run on a **read-only file system**, and your function code can access a writable `/tmp` directory of between 512 MB and 10,240 MB |
| Default user | Lambda defines a default Linux user with least-privileged permissions, so you don't need to specify `USER` in your Dockerfile. That user must be able to read all the files required to run your function |
| Architecture | Lambda provides multi-architecture base images, but **the image you build for your function must target only one architecture**, and Lambda does not support functions that use multi-architecture container images |
| Operating system | Linux-based container images only |
| AL2023 transition | The Node.js 20, Python 3.12, Java 21, .NET 8, Ruby 3.3, and later base images are based on the **Amazon Linux 2023 minimal container image**; earlier base images use Amazon Linux 2. AL2023 images use `microdnf` (symlinked as `dnf`) instead of `yum`. To run AL2023-based images locally, including with AWS SAM, you need **Docker version 20.10.10 or later** |
| ECR | The repository must be in the **same Region** as the Lambda function. You can create a function using an image in a different account as long as the image is in the same Region. Lambda **does not support Amazon ECR FIPS endpoints** for container images |
| Manifest size | For optimal performance, keep the image manifest size under 25,400 bytes (the quota table lists container image settings size as 16 KB) |

> — Source: [Create a Lambda function using a container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html)

### 8.4 Lambda Function Quotas 🔄

Several Lambda quotas have changed since 2021. The table below shows current values alongside the values that were commonly cited earlier.

| Resource | Earlier value (around September 2021) | Current | Verdict |
|---|---|---|---|
| Memory allocation | 128–10,240 MB | 128 MB to 10,240 MB, in **1-MB increments**. 1 vCPU at 1,769 MB | Unchanged |
| Maximum runtime (timeout) | 15 minutes | **1,800 seconds (30 minutes).** Up to 5,400 seconds (90 minutes) for asynchronous and ESM invocations on Lambda Managed Instances. The serverless service decision guide states 15 minutes, so the documents disagree | 🔄 **Maximum changed** |
| Burst concurrency | Up to 1,000 concurrent executions per 10 seconds per function | **1,000 execution environments every 10 seconds** per function per Region. Now called the **concurrency scaling limit** | 🔄 Name changed |
| Invocation payload | Synchronous 6 MB / **asynchronous 256 KB** | Synchronous 6 MB each for request and response / **asynchronous 1 MB** / streamed response 200 MB / 1 MB for the total combined size of request line and header values | 🔄 **Asynchronous limit changed** |
| Deployment package | Zip 50 MB, unzipped 250 MB, **console inline editing 3 MB**, container image 10 GB | 50 MB zipped through the Lambda API or SDKs, **50 MB through the console**, 250 MB unzipped including layers and custom runtimes, container image 10 GB | 🔄 **Console item changed** |
| `/tmp` storage | 10 GB | Configured **between 512 MB and 10,240 MB, in 1-MB increments**. 10 GB (10,240 MB) is the maximum | Configured as a range |
| Concurrent executions | 1,000 | Default quota 1,000, **increasable to tens of thousands**. New accounts start with reduced values | 🆕 Increasable |

🆕 Current quotas not in the table above.

| Resource | Quota |
|---|---|
| Environment variables | **4 KB** for all of a function's environment variables in aggregate |
| Resource-based policy | **20 KB** |
| Layers | **5** |
| Streamed response bandwidth | Uncapped for the first 6 MB, then **2 MBps** |
| Network bandwidth per execution environment | **625 Mbps.** Functions not attached to a VPC can request an increase (after approval, bandwidth scales proportionally with memory starting at 2,048 MB and reaching up to 3,000 Mbps at 10,240 MB) |
| Container image settings size | **16 KB** |
| Test events (console editor) | **10** |
| File descriptors | **1,024** |
| Execution processes/threads | **1,024** |
| Storage for uploaded functions (.zip) and layers | **300 GB (unzipped)** in Lambda-managed storage. Not increasable; use **self-managed S3 code storage** beyond that |
| Elastic network interfaces per VPC | **3,000** (increasable to thousands) |

🆕 API request quotas:

| Resource | Quota |
|---|---|
| Invocation requests per function per Region (synchronous) | Each execution environment instance can serve up to **10 requests per second**, so the total invocation limit is 10 times your concurrency limit |
| Invocation requests per function per Region (asynchronous) | Unlimited per instance. The total invocation limit is based only on available concurrency |
| Invocation requests per function version or alias with provisioned concurrency | **10 times the allocated provisioned concurrency** per second |
| `GetFunction` | 100 requests per second (cannot be increased) |
| `GetPolicy` | 15 requests per second (cannot be increased) |
| Remainder of control plane API requests | 15 requests per second **across all APIs** (cannot be increased) |

The values in this section are for Event Functions. Durable functions, Lambda MicroVMs (for example a maximum execution duration of 8 hours per MicroVM), Lambda Web Functions (for example a request timeout of 30 seconds by default, with a range of 3 to 900), and customer-managed runtimes have separate quota tables in the quotas document.

🆕 A practical pitfall the documentation raises: **quota mismatches between services.** API Gateway has a default throttle limit of 10,000 requests per second whereas Lambda has a default concurrency of 1,000, so API Gateway can send more requests than Lambda can handle. Resolve it by requesting a Lambda concurrency increase that matches your expected traffic.

> — Source: [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)

---

## 9. Demo and Lab 4

### 9.1 Demo: Creating a Lambda Function in the AWS Console

Create a function in the console and walk through the following.

- Overview of the Lambda environment
- Using global/scope constraints — environment variables and parameters
- Deploying versions, aliases, and Lambda layers
- Monitoring with CloudWatch

### 9.2 Lab 4 Overview: Developing a Solution with AWS Lambda

This lab is built around a notes application. When a user invokes the Delete / Dictate / Search / List / Create-update actions, a Notes table, an MP3 hosting bucket, and Amazon Polly work together.

Lab objectives:

- Create AWS Lambda functions and interact with them programmatically using the AWS SDKs and the AWS CLI
- Configure AWS Lambda functions to use environment variables and integrate with other services
- Use the AWS SDK to generate an Amazon S3 presigned URL and verify access to bucket objects
- Deploy Lambda functions using a .zip file archive and test them as needed
- Invoke Lambda functions using multiple invocation options from the AWS Management Console and the AWS CLI

### 9.3 Where the Lab Can Trip You Up 🆕

Here are the points where following the lab code and commands as written can trip you up. The evidence for each is in the referenced section.

| Point | Content | Reference |
|---|---|---|
| `python3.8` runtime | End of support October 14, 2024. New function creation is blocked from July 29, 2027 | [Section 3.4](#34-supported-runtimes) · [Section 6.17](#617-creating-a-lambda-function-aws-cli) |
| `-–role` notation | Contains an en dash, so the shell won't recognize it if you copy it verbatim | [Section 6.17](#617-creating-a-lambda-function-aws-cli) |
| `--payload` | AWS CLI v2 requires `--cli-binary-format raw-in-base64-out` | [Section 7.5](#75-example-invoking-a-function) |
| Environment variable overwrite | `update-function-configuration` **replaces the entire** `Variables` structure | [Section 6.12](#612-environment-variables) |
| `boto3.resource` | An interface that receives no new features, but it keeps working, so the lab is fine | [Section 6.10](#610-example-lambda-function-python-lab-code) |
| Invoke permission | `lambda:InvokeFunction` is required even in the same account | [Section 5.2](#52-invocation-permission-is-required-even-in-the-same-account) |
| Provisioned concurrency | Cannot be applied to `$LATEST` | [Section 4.7](#47-concurrency) |
| Timeout | The default is 3 seconds. Heavy initialization combined with the 10-second `Init` limit can cause consecutive timeouts | [Section 4.5](#45-execution-environment-lifecycle) · [Section 7.6](#76-error-handling) |

> — Source: [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

---

## 10. Changes from the Courseware

Learners may have the official courseware in hand, so this section gathers in one place where this material diverges from it. The evidence for the items flagged as new or corrected in earlier sections lives here.

This module has the largest delta in the course. The courseware quota table was based on **"as of September 2021"**, and this module records the changes to that table and the runtime list and adds items such as SnapStart, function URLs, response streaming, and recursive loop detection.

### 10.1 Differences from the Courseware

| Item | Courseware statement | Verified content | Source |
|---|---|---|---|
| Invoke permission in the same account | "If your custom application and the Lambda function it invokes belong to the same AWS account, you don't need to grant explicit permissions" | The caller needs the **`lambda:InvokeFunction` permission** regardless of the account relationship. When a user accesses a Lambda resource, Lambda evaluates **both** identity-based and resource-based policies; when an AWS service invokes, it evaluates only the resource-based policy. Without the permission you get an "is not authorized to perform: lambda:InvokeFunction" error, and this requirement also applies to Lambda functions and other compute resources that invoke functions | [Managing permissions in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html) |
| Context "time remaining" default | Python `(default = 3 seconds)`, Java and .NET `(default = 15 minutes)` | All three context documents say only that it **"returns the number of milliseconds left before the execution times out"** and do not state a default. The value is calculated against the function's configured timeout, so there is no per-language default. The function timeout defaults to 3 seconds and its maximum at the time of the courseware was 900 seconds (15 minutes), so the Python figure matches the default and the Java and .NET figure matches the maximum — an **internal inconsistency**. The current maximum is 1,800 seconds (30 minutes) | [Python context object](https://docs.aws.amazon.com/lambda/latest/dg/python-context.html) |
| The `-–role` CLI flag | A single hyphen plus an en dash (`–`) | The shell won't recognize it. Every other flag uses two hyphens. The output JSON in the same code block also contains a truncated fragment, `"State": "Active", -n:dictate-function",`. This is a typesetting error, so we corrected only the notation without citing AWS documentation | — (see [Section 10.5](#105-items-we-could-not-verify)) |
| Duplicate "minimizing cold starts" titles | Both sections read "Minimizing cold starts 1/2" | The first section covers scheduled triggers and provisioned concurrency while the second covers Lambda SnapStart, so the second should be **"2/2."** This material splits the two sections as 1/2 and 2/2 | — (see [Section 10.5](#105-items-we-could-not-verify)) |
| Notation for the unpublished version | `$Latest` | The Qualifier value in the Lambda API is uppercase **`$LATEST`** (pattern `\$(LATEST(\.PUBLISHED)?)`), and the documentation uses the same notation throughout | [Invoke (Lambda API Reference)](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) |
| Retry configuration for asynchronous invocation | "The number of retries and the retry interval are configurable" | What is configurable is the **number of retries (`MaximumRetryAttempts`, 0–2) and the maximum event age (`MaximumEventAgeInSeconds`, up to 6 hours)**. The `PutFunctionEventInvokeConfig` request body has no parameter for the retry interval, and the interval is described as one minute between the first two attempts and two minutes between the second and third | [PutFunctionEventInvokeConfig (Lambda API Reference)](https://docs.aws.amazon.com/lambda/latest/api/API_PutFunctionEventInvokeConfig.html) |

### 10.2 Changed Behavior or Defaults

| Item | Courseware statement | Current | Source |
|---|---|---|---|
| Supported runtime list | "Node.js, Java, Python, .NET Core, Go, Ruby" | The supported runtimes table has 21 rows: Node.js (22, 24, 26), Python (3.11–3.15), Java (8, 11, 17, 21, 25), **.NET 10**, Ruby (3.3, 3.4, 4.0), and the OS-only runtime (`provided.al2023`). The `.NET Core` family and `go1.x` reached end of support, and Go and Rust run on the OS-only runtime. `python3.10`, `.NET 8`, and `.NET 9` (container only) were deprecated in 2026 and moved to the deprecated table. The serverless service decision guide also includes **PowerShell** among natively supported languages, but the Lambda supported runtimes table has no PowerShell managed runtime | [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) |
| Maximum function timeout | "Execution time for all requests is limited to 15 minutes (900 seconds). The default timeout is 3 seconds, but you can set any value between 1 and 900 seconds." The quota table's "maximum runtime (timeout) 15 minutes" | The default of 3 seconds is the same and the **maximum is now 1,800 seconds (30 minutes).** For Lambda Managed Instances functions, asynchronous and event source mapping invocations (except Amazon MQ and Amazon DocumentDB) allow up to 5,400 seconds (90 minutes). The serverless service decision guide still states 15 minutes, so the **documents disagree.** This material follows the Lambda documents and could not determine the cause of the difference ([Section 10.5](#105-items-we-could-not-verify)) | [Configure Lambda Event Function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html) |
| Asynchronous invocation payload | 256 KB | **1 MB.** Synchronous 6 MB matches the courseware, and streamed response 200 MB plus 1 MB for combined request line and header values were added | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) |
| Deployment package "console inline editing 3 MB" | 3 MB | **This item is not in the current quota table.** The table lists 50 MB zipped through the Lambda API or SDKs, **50 MB through the console**, and 250 MB unzipped. The code editor conditions are **an interpreted language runtime (Python, Node.js, Ruby) plus a package smaller than 50 MB unzipped**, and container image functions can't be edited in the console | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) |
| "Burst concurrency" | The item name | The number (1,000 execution environments every 10 seconds per function per Region) is the same and **the name changed.** It is now the **concurrency scaling rate**, and the concurrency scaling limit in the quota table. Unused portions do not accrue | [Lambda scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html) |
| Asynchronous invocation record destinations | AWS Lambda, SNS, SQS, EventBridge — four | Those four **plus an Amazon S3 bucket (on failure only)**, five total. Each requires `sqs:SendMessage`, `sns:Publish`, `s3:PutObject` + `s3:ListBucket`, `lambda:InvokeFunction`, or `events:PutEvents` in the execution role | [Capturing records of asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html) |
| Code storage location | "AWS Lambda stores your code in Amazon S3 and encrypts the data at rest" | Encryption at rest is correct. The storage location defaults to **Lambda-managed storage** (300 GB unzipped per account per Region) with **self-managed S3 code storage** using your own bucket as an option. With self-managed storage, Lambda does not store a copy of your source code | [Data encryption at rest](https://docs.aws.amazon.com/lambda/latest/dg/security-encryption-at-rest.html) |
| Old documentation paths | `limits.html`, `intro-permission-model.html`, `dg/API_AddPermission.html`, `dg/API_CreateEventSourceMapping.html`, `csharp-package-toolkit.html` | The first four **reach their new addresses through a 301 followed by a 200.** `limits.html`→`gettingstarted-limits.html`, `intro-permission-model.html`→`lambda-permissions.html`, and `dg/API_*.html`→`api/API_*.html`. Since the API Reference was separated from the Developer Guide, citing the new paths directly is more accurate. `csharp-package-toolkit.html` returns a 302 and then a 200 at the Lambda Developer Guide root instead of its own page, so it does not land on the original topic. We did not find an end-of-support announcement | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) |
| `invoke --payload` | Passes a JSON string directly | AWS CLI **version 2 requires `--cli-binary-format raw-in-base64-out`.** You can make it the default with `aws configure set cli-binary-format raw-in-base64-out` | [Invoking a function asynchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html) |
| AWS Toolkit for Eclipse User Guide link | The AWS Toolkit for Eclipse User Guide URL in slide 23's instructor notes (`http://docs.aws.amazon.com/AWSToolkitEclipse/latest/GettingStartedGuide/lambda.html`) | The cited URL returns **HTTP 404**. `/toolkit-for-eclipse/v1/user-guide/` and its `lambda.html` reach the AWS Toolkit for JetBrains User Guide through a 301 followed by a 200, and the current Lambda development tools document presents **AWS Toolkit for VS Code** as the local development tool without mentioning the Eclipse toolkit. We found no document declaring end of support, so we do not assert it ([Section 10.5](#105-items-we-could-not-verify)). For JetBrains IDEs use the AWS Toolkit for JetBrains, and for Visual Studio use the AWS Toolkit for Visual Studio | [Development tools for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html) |

### 10.3 Discouraged or End-of-Support Items

| Item | Status | Replacement | Source |
|---|---|---|---|
| `python3.8` runtime | **End of support October 14, 2024.** Function create blocked July 29, 2027; function update blocked August 31, 2027 | A Python runtime from the current supported table (`python3.12`, `python3.13`, `python3.14`, and so on). The projected deprecation dates are for planning, so check the table again before adopting | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) |
| `.NET Core` runtimes | Entire family end of support: `dotnetcore3.1` 2023-04-03, `dotnetcore2.1` 2022-01-05, `dotnetcore1.0` 2019-06-27, `dotnetcore2.0` 2019-05-30. `.NET 8` and `.NET 9` (container only) were deprecated afterward, on 2026-11-10 | `.NET 10` (`dotnet10`) | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) |
| Go 1.x runtime (the "Go" entry) | **End of support January 8, 2024**, function create blocked February 8, 2024. Lambda continues to support the Go language itself | Deploy a Go executable on the OS-only runtime (`provided.al2023`). For containers, use an AWS OS-only base image | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) |
| boto3 resources interface | Discouraged. The AWS Python SDK team **does not intend to add new features**, and newer service features are available only through the client interface. Existing interfaces continue to operate during boto3's lifecycle | `boto3.client('dynamodb')`. Resource instances are not thread safe, so create a new one per thread | [Boto3 Resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html) |
| DLQ as the asynchronous best practice | Discouraged. Current documentation presents the DLQ as an **alternative to an on-failure destination.** On-failure destinations support more target types, include details about the function's response, and can be configured on a function, version, or alias. A DLQ is function-level only and sends only the event content. The DLQ itself is still supported | On-failure destinations (SQS standard queue, SNS standard topic, S3 bucket (on failure only), Lambda function, EventBridge event bus) | [Capturing records of asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html) |
| Relying on the runtime-included SDK | Discouraged. The courseware says "the runtimes for Python and Node.js include the SDK, so you don't need to bundle them." The inclusion is correct and **Ruby is included too**, but current documentation recommends **always including SDK modules in your deployment package or a layer** for dependency control and backward compatibility during automatic runtime updates | Include the SDK modules you need explicitly in the deployment package or a layer. Use the included SDK only when you can't add packages, such as the console code editor or CloudFormation inline code | [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) |

### 10.4 What This Material Adds

| Item | Summary | Why it was added | Source |
|---|---|---|---|
| Three Lambda compute primitives | Event Functions (the original Lambda function, up to 30 minutes per invocation), Web Functions (HTTP servers, up to 15 minutes per request), and MicroVMs (up to 8 hours per session, running and suspended time combined). The API operations (`CreateFunction`, `Invoke`), `AWS::Lambda::Function`, and ARNs continue to use `function` | To show that Lambda is wider than a single function, and to make clear that "Lambda function" in this module means an Event Function | [What is AWS Lambda?](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) |
| Runtimes that have already been deprecated | In 2026, `python3.10` (10-31), `dotnet8` and `dotnet9` (11-10), `provided.al2` (07-31), and `nodejs20.x` (04-30) were deprecated and moved from the supported table to the deprecated table. Most create blocks fall on 2027-07-29 and update blocks on 2027-08-31 | Items that were listed in the supported runtimes table have since passed their deprecation dates, so you need to know which runtimes not to use for new functions | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) |
| Runtime deprecation policy and timeline | At least 180 days' notice → deprecation date (console create and update blocked, CLI/SAM/CFN still work) → at least 30 days later, create blocked → at least 60 days later, update blocked. Some runtimes have later block dates. Invocation remains possible indefinitely after deprecation. **Deprecation notifications are not available** for container image functions | Runtime end-of-support is this module's biggest change, so you need to know when each block takes effect to plan your response | [Runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html) |
| Function URLs | A dedicated HTTP(S) endpoint at `https://<url-id>.lambda-url.<region>.on.aws`. Resource-based policies and CORS, auth type `AWS_IAM` or `NONE`. Applies only to aliases or `$LATEST`. Public internet only (no PrivateLink) | To correct the assumption that API Gateway is the only HTTP path | [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) |
| Response streaming | Up to 200 MB through function URLs, `InvokeWithResponseStream`, or the API Gateway proxy integration. Uncapped for the first 6 MB, then 2 MBps. Node.js only among managed runtimes. Always shows as buffered in console tests | It is the answer people reach for when a response exceeds the 6 MB limit | [Response streaming](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html) |
| Recursive loop detection | Tracks chains of requests using X-Ray tracing headers. Stops the next invocation at approximately 16 in the same chain. On by default and free. Detection covers your functions, SQS, S3, SNS, EventBridge custom event buses, and loops made only of Lambda functions. Loops that involve DynamoDB and similar services are not detected, so setting the concurrent execution limit to 0 by hand is still valid. Requires a minimum SDK version | The old "set concurrency to 0" guidance is now only half the picture | [Recursive loop detection](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) |
| arm64 (AWS Graviton) | All supported runtimes support both x86_64 and arm64. Price and performance benefits. Lambda does not guarantee a specific Graviton generation. Requires checking arm64 compatibility of dependencies, layers, and extensions. Default is `x86_64` when `Architectures` is omitted | Architecture is a basic decision at function creation but was missing from the original material | [Instruction set architecture](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html) |
| Weighted alias canary deployments | One alias splits traffic across up to two versions. Both versions must share the execution role and DLQ configuration and both must be published. Confirm with the `x-amz-executed-version` header and the `START` log. Rolling deployments with CodeDeploy and SAM (`AutoPublishAlias`, `DeploymentPreference`) | It goes beyond "an alias points to one version" to the safety mechanism used in real deployments | [Weighted alias canary deployments](https://docs.aws.amazon.com/lambda/latest/dg/configuring-alias-routing.html) |
| The precise meaning of reserved concurrency | A control that sets **both the maximum and the minimum.** Also used to prevent overwhelming downstream resources. **No additional charge.** Provisioned concurrency is billed, can't be used on `$LATEST`, and is capped at unreserved concurrency minus 100 | Reserved and provisioned concurrency are easily confused, so their purpose, price, and constraints are separated | [Understanding Lambda function scaling](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html) |
| What the concurrent execution limit of 1,000 means | An **increasable default quota** per account per Region (to tens of thousands). **New AWS accounts start with reduced concurrency and memory quotas** that AWS raises automatically based on usage | So that "a concurrent execution limit of 1,000" is not read as a fixed limit | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) |
| The 10-second `Init` limit | The `Init` phase is limited to 10 seconds. If exceeded, Lambda retries at the first invocation using the configured timeout (suppressed init). Provisioned concurrency, SnapStart, and Managed Instances get 130 seconds or the configured timeout, whichever is higher (up to 900 seconds) | You meet the cause of timeouts in heavy-initialization functions directly in the lab | [Execution environment lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) |
| Cold start statistics | Under **1% of invocations**, from under 100 ms to over 1 second. More common in infrequently invoked development and test functions | Knowing the frequency and duration, not just the definition, lets you gauge the real impact | [Execution environment lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) |
| SnapStart coverage and pricing | Java 11 and later, Python 3.12 and later, .NET 8 and later (with the Lambda base images for those runtimes, in both ZIP and container image formats). **Only Java managed runtimes have no additional cost**; otherwise snapshot caching charges (minimum 3 hours) and restoration charges apply. Other managed runtimes such as nodejs24.x and ruby4.0, and OS-only runtimes, are not supported | To correct the impression that SnapStart is Java-only and to show the pricing difference by runtime | [Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) |
| ESM batching and provisioned mode | Invocation on whichever comes first: batching window (0–300 seconds; default 0 for Kinesis, DynamoDB, and SQS, 500 ms for Kafka, MQ, and DocumentDB), batch size, or a 6 MB payload. At-least-once processing makes idempotency essential. Provisioned mode sets minimum and maximum pollers for MSK, Kafka, and SQS | These are the values you actually tune the polling model with | [Event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| DynamoDB ESM details | The 4-times-per-second polling is a **base rate**. `ParallelizationFactor` 1–10 (default 1) for concurrency per shard, with item-level ordering preserved. `TRIM_HORIZON` is recommended as the starting position. Up to 2 functions per shard for single-Region tables, 1 recommended for global tables | These are the first settings to reach for when increasing stream throughput | [Using Lambda with DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html) |
| The current event source table | A 28-entry table states the invocation method (event source mapping, synchronous, asynchronous, secret rotation). Amazon Alexa and AWS CloudTrail, which the courseware lists, are not in the table (that does not mean invocation is impossible), "Amazon CloudWatch" became CloudWatch Logs, and entries such as Amazon MQ, MSK, DocumentDB, Application Load Balancer, and EventBridge Scheduler appear. How long a synchronous caller waits differs by service | The courseware list was an example of "including but not limited to," so it is not wrong, but this lets you compare it with the current table | [Invoking Lambda with events from other AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html) |
| How to grant invocation permission | The full JSON policy (`PutResourcePolicy`) is the recommended path, and `AddPermission` is for adding individual `Allow` statements. A full JSON policy can use the complete range of IAM global condition keys and explicit `Deny`, up to 20 KB, and `put-resource-policy` **overwrites** the entire existing policy | Knowing only `AddPermission` misses the overwrite pitfall and the condition key constraints | [Working with resource-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) |
| Compute service classification | The current decision guide **classifies Fargate as serverless compute alongside Lambda** and introduces Lambda as three form factors: Event Functions, Web Functions, and MicroVMs. It also presents ECS Express Mode, ECS Managed Instances, EKS Auto Mode, EKS Hybrid Nodes, AWS Batch, Elastic Beanstalk, ECS/EKS Anywhere, and Lightsail | The choices have widened, which changes the frame for comparison | [Choosing an AWS compute service](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-compute-service.html) |
| Development tools | **AWS Toolkit for VS Code** for local development, SAM, CDK, and CloudFormation for IaC, GitHub Actions for deployment automation, and Powertools for AWS Lambda for libraries. The PyCharm toolkit is part of the **AWS Toolkit for JetBrains** | To show the current set of development tools, which the courseware introduced mainly as third-party plugins | [Development tools for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html) |
| Mobile app members of the Python context object | Current documentation says the Python context also has **`identity` (mobile apps) and `client_context` (mobile apps)**. `identity` contains `cognito_identity_id` and `cognito_identity_pool_id`; `client_context` contains `client.installation_id`, `app_title`, `app_version_name`, `app_version_code`, `app_package_name`, `custom`, and `env` | To match the Java and .NET lists | [Python context object](https://docs.aws.amazon.com/lambda/latest/dg/python-context.html) |
| `/tmp` storage configuration | A setting you configure **between 512 MB and 10,240 MB in 1-MB increments.** No additional cost up to 512 MB; beyond that billed per GB-second. SnapStart does not support more than 512 MB. 10 GB (10,240 MB) is the maximum | To show the range and billing so that it is not read as a fixed value | [Configure ephemeral storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html) |
| How long synchronous callers wait | A function can run for up to 30 minutes, but the caller may stop waiting first: API Gateway REST APIs 29 seconds by default, HTTP APIs 30 seconds at most, and Cognito user pool triggers 5 seconds | It is a common reason a caller times out even after you raise the function timeout | [Invoking Lambda with events from other AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html) |
| EventBridge Scheduler recommended | EventBridge scheduled rules are a legacy feature, and the documentation recommends EventBridge Scheduler for schedule-based invocation. Scheduler invokes the function asynchronously | To name the currently recommended tool for the "schedule a function" cold start approach | [Tutorial: Schedule a AWS Lambda function](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-run-lambda-schedule.html) |
| Two common invocation errors | The causes and responses for `Sandbox.Timedout` and `lambda:InvokeFunction not authorized` | These are errors you actually meet in the lab | [Troubleshoot invocation issues in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-invocation.html) |
| Environment variable limits and cautions | 4 KB total, version-specific configuration, keys must start with a letter and be at least 2 characters using only letters, numbers, and `_`. **`update-function-configuration` replaces the entire structure.** Secrets Manager recommended for sensitive data. Default AWS managed key (free) or a customer managed key, plus helpers for encryption in transit | Not knowing the full-replace behavior loses existing variables in the lab | [Environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html) |
| Layer details | Extracted into the `/opt` directory. **Available only for .zip functions.** Useful for locking an embedded SDK version. Not recommended for Go and Rust | Knowing the constraints and uses of layers is what tells you when to use them | [Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html) |
| Three kinds of container base image | AWS base images (including the runtime interface emulator), AWS OS-only base images, and non-AWS base images. **The package type (.zip ↔ image) can't be changed for an existing function.** Multi-architecture images are not supported. AL2023 transition | These are the choices and the irreversible constraint when picking container deployment | [Container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) |
| The list of changes that qualify for version publication | Code, environment variables, runtime, handler, layers, memory, timeout, VPC, DLQ, IAM role, description, architecture, ephemeral storage, package type, code storage mode, logging, file system, SnapStart, tracing. **Reserved concurrency does not qualify.** Version numbers are never reused | Knowing what creates a new version makes version management predictable | [Manage function versions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) |
| X-Ray details | `Active` and `PassThrough` modes. Sampling of 1 request per second plus 5 percent (not configurable). Two segments per trace (`AWS::Lambda`, `AWS::Lambda::Function`). Not supported for MSK, Kafka, MQ, or DocumentDB ESMs | The X-Ray integration, previously just a name, is filled in so it can actually be read | [Visualize invocations using AWS X-Ray](https://docs.aws.amazon.com/lambda/latest/dg/services-xray.html) |
| Lambda API request quotas | Synchronous invocation is 10 requests per second per instance (total limit = concurrency × 10). `GetFunction` 100 per second, `GetPolicy` 15 per second, and the remainder of control plane APIs 15 per second across all APIs (none increasable) | This is the basis for judging which limit you hit when you see throttling | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) |
| Other new quotas | Environment variables 4 KB, resource-based policy 20 KB, streaming bandwidth 2 MBps, network bandwidth per execution environment 625 Mbps, container image settings 16 KB, test events 10, file descriptors and threads 1,024, Lambda-managed code storage 300 GB, ENIs per VPC 3,000 | These items were absent from the old quota table, so they are filled in with current values | [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) |
| More granular pricing structure | Separate x86 and Arm price tables with per-architecture GB-second tiers, a free tier of 1 million requests and 400,000 GB-seconds per month, ephemeral storage billed above 512 MB, provisioned concurrency and SnapStart billed separately, Lambda MicroVMs billed per instance-second, and Web Functions billed per request and active CPU time | Understanding the cost impact of cold starts and provisioned concurrency needs the billing structure | [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/) |
| Lambda durable functions | Workflows that run for **up to 1 year** using checkpoint-and-replay execution. No compute charges during wait periods. SDKs for JavaScript, TypeScript, Python, Java, and C# (.NET) | It is an execution model that goes beyond the per-invocation timeout, so its existence is noted | [AWS Fargate or AWS Lambda?](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/fargate-or-lambda.html) |
| Lambda Managed Instances | Run Event Functions on a wide range of EC2 instance types while retaining Lambda's operational simplicity. One execution environment handles several requests concurrently, and asynchronous and ESM invocations run up to 90 minutes | It widens the compute choices, so its existence and place are noted | [AWS Fargate or AWS Lambda?](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/fargate-or-lambda.html) |
| ABAC for function access control | Attach tags to a function and specify the same tags on API requests or IAM principals, then use them in the condition element of an IAM policy to control function access | It is the third access control current documentation presents, beyond identity- and resource-based policies | [Managing permissions in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html) |

### 10.5 Items We Could Not Verify

Recorded honestly. Check these before stating them definitively in class.

| Item | Status |
|---|---|
| The per-invocation time limit for Event Functions | The Lambda configuration, quotas, overview, and Invoke API documents state a maximum of 30 minutes (1,800 seconds), but the serverless service decision guide (updated August 21, 2026) states a maximum of 15 minutes per invocation. **This material follows the Lambda documents' 30 minutes, and we could not determine which document's update accounts for the difference.** The same guide's mention of PowerShell among supported languages also differs from the Lambda supported runtimes table, which has no PowerShell managed runtime |
| The SnapStart "up to 10x" figure | We confirmed only that **the current SnapStart documentation does not contain that phrasing**; it says "as low as sub-second." **Whether 10x was accurate in the past or holds under specific conditions today could not be determined from documentation.** For that reason we did not list the courseware's statement as a difference. If you cite a multiplier in class, make clear that the source is the courseware |
| Lambda pricing tier boundaries | From the pricing page we confirmed only that the first x86 tier runs up to 6 billion GB-seconds per month (US East (Ohio) basis). **We could not confirm** the later tiers (x86 next 9 billion and over 15 billion) or the Arm tier boundaries, because they are not in the page text we fetched, so we left them out of the text |
| The specific names of AWS managed layers | Layers come in "AWS managed layers" and "partner or third-party layers," but we could not find a source that names them. We verified the layer documentation's overview, versioning, and packaging topics, but **did not fetch a page that names or exemplifies the managed layers AWS provides.** We did not guess names |
| Whether Amazon Alexa can still invoke Lambda | We confirmed only that **Amazon Alexa and AWS CloudTrail are absent** from the "Services that can invoke Lambda functions" table (28 entries). Absence from the table does not mean invocation is impossible. The `AddPermission` API documentation still has an `EventSourceToken` parameter "for Alexa Smart Home functions," which suggests support remains, but **we did not fetch the Alexa Skills Kit documentation** |
| The official support status of the AWS Toolkit for Eclipse | We confirmed three things: the URL the courseware cites returns 404, `/toolkit-for-eclipse/v1/user-guide/` redirects to the JetBrains toolkit guide, and the current Lambda development tools document does not include the Eclipse toolkit. **We did not find a statement declaring that the AWS Toolkit for Eclipse has reached end of support.** Documentation disappearing and an end-of-support declaration are different things, so we did not assert it |
| The `-–role` typesetting error | A notation error the shell can't parse. This is not the kind of fact you verify against AWS documentation but a typesetting problem, so we corrected only the notation without citing a source. The same applies to the `"State": "Active", -n:dictate-function",` fragment in the same code block |
| Duplicate "minimizing cold starts" titles | Not a documentation matter for the same reason. We split the two sections as 1/2 and 2/2 |
| The remaining fields in the function creation response JSON | Whether fields such as `LastUpdateStatus`, `RevisionId`, `State`, and `PackageType` still appear in the current `CreateFunction` **response** was checked only as far as the `CreateFunction` **request** documentation; **we did not fetch the full list of response elements.** We did confirm that `State`, `StateReason`, and `StateReasonCode` appear in the `GetFunctionConfiguration` response |
| Detailed behavior of Lambda Web Functions, MicroVMs, durable functions, and customer-managed runtimes | From the overview and quota documents we confirmed that the three primitives exist and their top-level characteristics (up to 15 minutes per HTTP request for Web Functions, up to 8 hours for MicroVMs, and up to 1 year for durable functions). **We did not fetch their dedicated guides (`web-functions.html`, `lambda-microvms-guide.html`, `durable-functions.html`, `runtimes-customer-managed.html`).** They are outside this module's scope, so we recorded only their existence and location |
| Actual Lambda unit prices | We confirmed the **billing structure** on the pricing page (requests + GB-seconds, separate x86 and Arm tables, and a free tier of 1 million requests and 400,000 GB-seconds). **The specific dollar amounts could not be retrieved because the page renders them dynamically through a Region selector and the values are not in the source HTML.** If you need unit prices, select your Region on the pricing page and read them directly |
| The detailed procedure for Lab 4 | The original lab material contains only an architecture diagram and the objectives, with no step-by-step procedural text. With no source text to summarize, this material covers only the objectives and the cautions in [Section 9.3](#93-where-the-lab-can-trip-you-up) |
