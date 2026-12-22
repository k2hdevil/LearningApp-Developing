# Module 16: What Changed Since the Courseware

## Developing on AWS

---

## Contents

1. [What This Document Is](#1-what-this-document-is)
2. [At a Glance](#2-at-a-glance)
3. [What Reached End of Support or Was Reduced](#3-what-reached-end-of-support-or-was-reduced)
4. [What Is No Longer Recommended](#4-what-is-no-longer-recommended)
5. [What Was Renamed](#5-what-was-renamed)
6. [What Defaults Changed](#6-what-defaults-changed)
7. [What Numbers and Limits Changed](#7-what-numbers-and-limits-changed)
8. [What the Courseware Does Not Cover](#8-what-the-courseware-does-not-cover)
9. [What Documentation Paths Moved](#9-what-documentation-paths-moved)
10. [If You Are Writing Code Now](#10-if-you-are-writing-code-now)
11. [Index by Module](#11-index-by-module)

> **Notation**
>
> - 🆕 Content that is not in the original instructor deck. Verified against AWS official documentation.
> - 🔄 Content where the original instructor deck differs from current fact and has been corrected.
> - Verified on: December 22, 2026.
> - **There is no original instructor deck for this module.** The courseware ends at module 15. This document consolidates the **238 items** that the `Changes from the Courseware` chapters of modules 1 through 15 classify as courseware errors, changes, discouraged items, or end of support. Module 17 (AI-DLC) has no courseware and is not counted. No new facts were added, and the sourcing recorded in each module was carried forward.
> - Pages whose values change over time were **re-read and their values aligned** while writing this document: the AWS SDK version lifecycle table, the Lambda runtimes table and deprecated runtimes table, the AWS CLI v1 maintenance announcement, the X-Ray SDK support timeline, the Amazon Q Developer IDE plugin announcement, SDK retry behavior, root user best practices, and IAM policy types.
> - This material could not establish the point in time the courseware is based on. So it does not assert "since the courseware", it says "not in the courseware", and it gives introduction dates only for items confirmed in a documentation history or an announcement.
> - A marker like `[M07]` at the end of an item names the module that covers it in detail. The sourcing and the courseware location are in that module's `Changes from the Courseware` chapter.

---

## 1. What This Document Is

### Why It Exists

The courseware is an instructor deck. This material could not establish the point in time it is based on.
Anyone taking this course now has to do two things at once: learn what the courseware teaches, and work out which parts of it no longer hold. The second task is
scattered across the per-module documents, which makes it hard to survey.

This document gathers those scattered items so you can **scan the whole set on one screen**. It is
for answering "so what actually changed" once, at the end of the course.

### How It Was Built

| Step | Content |
|---|---|
| Input | `pipeline/facts/deprecations/M01.yaml` through `M15.yaml` (15 files, 238 items) |
| Classification | Regrouped by each item's state (`incorrect` / `changed` / `discouraged` / `ended`) and by topic |
| Sourcing | Carried forward the AWS official documentation pages actually fetched during each module's work |
| Re-check | The 38 source URLs were checked against the records each module re-read on December 22, 2026. Pages whose values change over time were re-read directly in this document and updated |

**No newly discovered facts were added.** Everything here was already verified and recorded in one
of the modules. Where re-reading a page whose values change over time showed a different value, that part
is updated to this document's values and marked ([Section 3.1](#31-aws-sdk-major-versions),
[Section 3.2](#32-lambda-runtimes), [Section 4.1](#41-aws-cli-v1), [Section 4.2](#42-credentials)).

### What It Is Not

| What this is not | Where to look instead |
|---|---|
| A summary of the courseware content | Each module document |
| A detailed explanation of each item | The `Changes from the Courseware` chapter of each module |
| A general survey of new AWS services | This document covers only what changed **within the scope of this course** |
| Exam scope guidance | The certification chapters of [module 15](#11-index-by-module) |

---

## 2. At a Glance

### 2.1 Counts by Module

| Module | Total | Courseware errors | Changed | Discouraged | End of support |
|---|---|---|---|---|---|
| M01 Course Overview | 13 | 8 | 4 | 1 | 0 |
| M02 Building a Web Application | 15 | 9 | 5 | 1 | 0 |
| M03 Development Environment | 18 | 5 | 3 | 5 | 5 |
| M04 Permissions | 19 | 7 | 7 | 4 | 1 |
| M05 Getting Started with Storage | 9 | 2 | 2 | 4 | 1 |
| M06 Storage Application | 24 | 9 | 9 | 5 | 1 |
| M07 Getting Started with Databases | 16 | 6 | 7 | 2 | 1 |
| M08 Database Application | 19 | 13 | 5 | 0 | 1 |
| M09 Compute | 22 | 6 | 10 | 3 | 3 |
| M10 API Gateway | 14 | 10 | 3 | 1 | 0 |
| M11 Microservices | 7 | 7 | 0 | 0 | 0 |
| M12 Granting Access | 23 | 20 | 1 | 2 | 0 |
| M13 Deploying | 14 | 10 | 2 | 0 | 2 |
| M14 Observing | 16 | 10 | 3 | 2 | 1 |
| M15 Course Wrap-up | 9 | 3 | 5 | 0 | 1 |
| **Total** | **238** | **125** | **66** | **30** | **17** |

M16 and M17 have no courseware and are not in the table.

### 2.2 Where to Look First

A high count does not mean high importance. Sorted by **what actually blocks you in a lab or in
production**, the order is this.

| Priority | Item | Why it is urgent | Section |
|---|---|---|---|
| 1 | Lambda runtime deprecation | Function creation is already blocked for `nodejs12.x` and `go1.x` among the runtimes in the courseware examples, and `python3.8` and `python3.9` are deprecated with the creation block date (July 29, 2027) still ahead | [3.2](#32-lambda-runtimes) |
| 2 | AWS SDK major versions | The courseware's Java, .NET, and JavaScript examples use end-of-support syntax | [3.1](#31-aws-sdk-major-versions) |
| 3 | X-Ray SDK and console | Both the instrumentation path and the console path moved | [3.3](#33-the-aws-x-ray-sdk-and-daemon) and [5.1](#51-screens-and-console-paths) |
| 4 | IAM long-term access keys | The courseware's default procedure runs opposite to current best practice | [4.2](#42-credentials) |
| 5 | S3 ACLs disabled by default | The courseware's example fails with a 400 error | [6.1](#61-s3) |
| 6 | DynamoDB on-demand is the default | The lab screen differs from the courseware screenshot | [6.2](#62-dynamodb) |
| 7 | AWS Cloud9 | Not available to new customers. The courseware presents Lab 1 as using Cloud9, so check before the class | [3.4](#34-development-tools) |
| 8 | AWS CLI v1 | In maintenance mode since July 15, 2026 | [4.1](#41-aws-cli-v1) |

### 2.3 What Are the 125 Courseware Errors

The largest category, and most of it is **not something AWS changed but a problem in the courseware
itself.**

| Nature | Content |
|---|---|
| Internal contradictions | The same fact stated differently on different slides. Module titles, the three-pillars list, language lists, the order of slide titles and bodies, and so on |
| Typographical errors | `Amazon APIGateway` (missing space), `code-start` (typo for cold start), `combination` for fault, double spaces |
| Code errors | Examples that do not compile, references to undefined variables, a variable declared under one name and used under another, mixed SDK generations |
| Commands that will not run | Missing required parameters, wrong dimensions, JSON with a missing closing brace |
| Broken links | Documentation URLs that return HTTP 404 |

**The last three categories are what actually get in the way of learning AWS.** Follow the code and
commands verbatim and they fail. Each module document carries a corrected version with a table
stating what was corrected.

---

## 3. What Reached End of Support or Was Reduced

### 3.1 AWS SDK Major Versions

**This is one of the tables re-read while writing this document (December 22, 2026).**

Entries currently in the `End-of-Support` phase in the AWS SDKs and Tools version lifecycle table.

| SDK | Major versions at end of support | Replacement |
|---|---|---|
| SDK for Java | **1.x** (end of support on December 31, 2025) | 2.x (`software.amazon.awssdk`) |
| SDK for JavaScript | **1.x, 2.x** | v3 |
| SDK for .NET | **1.x, 2.x, 3.x** (3.x reached end of support on June 1, 2026) | 4.x |
| SDK for Go | **1.x** | V2 |
| SDK for PHP | 2.x | A later major version |
| SDK for Python (Boto2) | 1.x | Boto3 |
| SDK for Ruby | 1.x, 2.x | A later major version |
| Tools for PowerShell | 2.x, 3.x, **4.x** | A later major version |

> **Note.** The table puts June 1, 2026 in the date column of the .NET 3.x and Tools for PowerShell 4.x
> rows and marks the phase `End-of-Support`. The end-of-support date for .NET 3.x is also confirmed by
> an AWS Developer Tools Blog announcement. **This table changes over time, so check the original
> before adopting anything.**

Why this matters for the courseware.

| Courseware location | Problem | Module |
|---|---|---|
| Many Java examples | The `com.amazonaws` package, `AmazonDynamoDB`, `DynamoDBMapper`, the Document API (`dynamoDB.getTable`), and waiters (`client.waiters()`) are all 1.x syntax | [M03] [M05] [M06] [M07] [M08] |
| Many .NET examples | Synchronous method calls (`client.PutBucket`, `client.CreateTable`). Service clients built for .NET 8 or later and .NET Standard 2.0 support async only, and only the .NET Framework 4.7.2 build supports both | [M06] [M08] |
| JavaScript API reference link | `AWSJavaScriptSDK/latest` is the v2 path | [M03] |
| Two SDK install links | HTTP 404 | [M03] |

**Mixed generations within the same courseware is the bigger problem.** The Java examples in M06 and
M08 put 2.x syntax and 1.x syntax in the same module. The courseware does not tell you which to
follow. The locations are listed in the `Changes from the Courseware` chapter of the two modules.

> — Source: [AWS SDKs and Tools version lifecycle](https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html)

> — Source: [AWS SDK for Java 1.x](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/welcome.html)

> — Source: [Announcing end of support for AWS SDK for .NET V3](https://aws.amazon.com/blogs/developer/aws-sdk-for-net-v3-end-of-support-announcement/)

> — Source: [Migrating to the AWS SDK for JavaScript v3](https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/migrate.html)

> — Source: [AWS SDK for Go V1](https://docs.aws.amazon.com/sdk-for-go/v1/developer-guide/welcome.html)

> — Source: [Programming with DynamoDB and the AWS SDK for Java](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ProgrammingWithJava.html)

> — Source: [Supported platforms (AWS SDK for .NET v4)](https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-supported-platforms.html)

### 3.2 Lambda Runtimes

**This table was re-read as well (December 22, 2026).** The runtimes the courseware uses and their status. The Lambda documentation calls this stage "deprecated", and the heading text of its deprecated-runtimes table also says "reached end of support". After deprecation you can still create and update functions until the block dates the documentation gives.

| Runtime the courseware uses | Courseware location | Deprecation date | Block create | Block update | Module |
|---|---|---|---|---|---|
| `nodejs12.x` | M03 slide 21 `create-function` example | 2023-03-31 | 2023-03-31 | 2023-04-30 | [M03] |
| `python3.8` | M09 slide 34, M13 slides 14, 15, 22 | 2024-10-14 | 2027-07-29 | 2027-08-31 | [M09] [M13] |
| `python3.9` | M13 slide 21 `sam build` output | 2025-12-15 | 2027-07-29 | 2027-08-31 | [M13] |
| `.NET Core` family | M09 slides 10 and 48 | `dotnetcore3.1` on 2023-04-03, earlier versions before that | `dotnetcore3.1` on 2023-04-03 | `dotnetcore3.1` on 2023-05-03 | [M09] |
| `go1.x` | M09 slide 10 | 2024-01-08 | 2024-02-08 | 2027-08-31 | [M09] |

**Function creation is already blocked for `nodejs12.x`, `.NET Core 3.1`, and `go1.x`.** Run the M03
`create-function` example that uses `nodejs12.x` as printed and it fails.

**`python3.8` and `python3.9` are deprecated, but the creation block date (July 29, 2027) and the update block date (August 31, 2027) have not arrived.**
M13's SAM templates and `sam init --runtime python3.8` work today but put you on a deprecated runtime.

Some of the runtimes in the current supported table. The dates are the `Deprecation date` the documentation gives.

| Language | Identifier | Scheduled deprecation |
|---|---|---|
| Node.js 26 | `nodejs26.x` | 2029-04-30 |
| Node.js 24 | `nodejs24.x` | 2028-04-30 |
| Node.js 22 | `nodejs22.x` | 2027-05-30 |
| Python 3.15 | `python3.15` | 2029-06-30 |
| Python 3.14 | `python3.14` | 2029-06-30 |
| Python 3.13 | `python3.13` | 2029-06-30 |
| Python 3.12 | `python3.12` | 2028-10-31 |
| Python 3.11 | `python3.11` | 2027-06-30 |
| .NET 10 | `dotnet10` | 2028-11-14 |

> **🆕 Some runtimes the courseware does not use have also been deprecated.** `nodejs18.x` on September 1,
> 2025, `nodejs20.x` on April 30, 2026, `python3.10` on October 31, 2026, and `dotnet8` and `dotnet9`
> (container-only) on November 10, 2026. The documentation states that the dates in the table are
> **for planning purposes and subject to change**, so check the original before adopting one.

Go and Rust run on the **OS-only runtime `provided.al2023`** rather than a managed runtime. Lambda
still supports Go; only the execution path changed.

> — Source: [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

> — Source: [Lambda runtime deprecation](https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html)

### 3.3 The AWS X-Ray SDK and Daemon

The tooling for this course's final lab (Lab 7).

| Phase | Period | Support provided |
|---|---|---|
| General availability | through February 25, 2026 | Fully supported, with regular releases including bug and security fixes |
| Maintenance mode | February 25, 2026 onward | **Security-fix releases only.** No new feature enhancements |

The support timeline lists the end date of maintenance mode as N/A, so **the SDKs have not stopped
working.** The courseware's instrumentation code still runs. It just receives no new capability,
and the documentation guides you to move to OpenTelemetry ([Section 4.4](#44-instrumentation-and-tracing)). [M14]

> — Source: [X-Ray SDK and Daemon Support timeline](https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-daemon-timeline.html)

### 3.4 Development Tools

The items in this section have different statuses. None is asserted to have reached end of support, and each row states its status.

| Item | Status | Replacement | Module |
|---|---|---|---|
| **AWS Cloud9** | **Discouraged.** No longer available to new customers. Existing customers can continue using it | AWS IDE toolkits (VS Code, JetBrains, Visual Studio) or AWS CloudShell | [M03] [M04] |
| **AWS Toolkit for Eclipse** | **Changed.** No separate user guide is provided any more, and the whole `toolkit-for-eclipse/v1/user-guide/` path redirects to the JetBrains toolkit documentation. **No end-of-support announcement was found** | AWS Toolkit for JetBrains, Visual Studio, or VS Code | [M04] [M09] |
| **AWS Step Functions Local** and the data flow simulator | Not in the courseware. The official documentation states that they do not provide feature parity and are **unsupported**. They do not support optimized service integrations, cross-account access, or distributed map | The `TestState` API or Test State in the console. Workflow Studio in the AWS Toolkit for VS Code | [M11] |

**Check what AWS Cloud9 means for the labs.** The courseware introduces Lab 1 as using AWS Cloud9. We
could not confirm whether the lab environment still opens Cloud9, so check it yourself before the
class ([M04] N.5). What the documentation says is that it is not available to new customers and
that existing customers can continue to use it.

> — Source: [AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html)

> — Source: [AWS Toolkit for JetBrains](https://docs.aws.amazon.com/toolkit-for-jetbrains/latest/userguide/welcome.html)

> — Source: [Tools to develop, deploy, and manage Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html)

> — Source: [Testing and debugging in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/test-and-debug.html)

### 3.5 Services and Features

| Item | Status | Replacement | Module |
|---|---|---|---|
| **Amazon Cognito Sync** | Not in the courseware. No longer available to new customers. Existing customer workloads continue without interruption but receive no new feature development. This is not an end-of-support announcement. The date it closed to new customers differs between the document history (July 31, 2026) and What's New (July 30, 2026) | AWS AppSync (GraphQL-based real-time sync) or Amazon DynamoDB | [M12] |
| **AWS Certified Machine Learning – Specialty** | No longer delivered. Last day March 31, 2026 | AI Practitioner, Machine Learning Engineer – Associate, Data Engineer – Associate, Generative AI Developer – Professional | [M15] |
| **AWS Certified Data Analytics – Specialty** | Not among the courseware badges. No longer delivered, last day April 8, 2024 | AWS Certified Data Engineer – Associate | [M15] |
| **AWS Certified Database – Specialty** | Not among the courseware badges. No longer delivered, last day April 29, 2024 | — | [M15] |
| **AWS Certified: SAP on AWS – Specialty** | Not among the courseware badges. No longer delivered, last day April 29, 2024 | — | [M15] |

Cognito Sync does not appear in courseware M12. It is recorded here because the related features
remain in the identity pool console and older material introduces it alongside identity pools.
**New customers cannot use it.**

> — Source: [Amazon Cognito Sync availability change](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html)

> — Source: [AWS Certification retirements and launches](https://aws.amazon.com/blogs/training-and-certification/aws-certification-retirements-and-launches/)

> — Source: [AWS Certified Machine Learning – Specialty](https://aws.amazon.com/certification/certified-machine-learning-specialty/)

---

## 4. What Is No Longer Recommended

Different from end of support. **These still work, but AWS recommends a different path.** In many
cases the courseware is not wrong; the recommended order changed.

### 4.1 AWS CLI v1

**This item was also re-read (December 22, 2026).**

| Phase | Period | Support level |
|---|---|---|
| General availability | 2015-11-19 to 2026-07-14 | Fully supported |
| **Maintenance mode** | **2026-07-15 to 2027-07-14** | Critical bug fixes and security issues only. No API updates for new or existing services, and no new Region support |
| End of support | 2027-07-15 onward | No updates or releases. Previously published releases remain available via package managers and the code stays on GitHub |

> **🔄 Date check.** The maintenance mode date in the announcement (July 15, 2026) is earlier than the
> verification date (December 22, 2026), so **it has already entered maintenance mode.** However, the SDK
> lifecycle table showed the current phase of AWS CLI 1.x as `Maintenance Announcement` on the same day, which
> disagrees with the announcement's dates. This document follows the announcement's dates.

The courseware describes the AWS CLI as a single product with no version distinction. So a student
cannot tell which version to install. [M03]

Features in v2 that were not backported to v1.

| Feature |
|---|
| High-level DynamoDB commands |
| EC2 Instance Connect with an SSH client |
| The interactive mode for CloudWatch Logs Live Tail |

The other characteristics of v2 are an embedded Python (independent of your system Python),
server-side command completion, auto-prompt and wizards, simplified developer access through
`aws login`, IAM Identity Center authentication, and new `aws configure` subcommands for managing
profiles and credentials.

> — Source: [AWS CLI v1 maintenance mode announcement](https://aws.amazon.com/blogs/developer/cli-v1-maintenance-mode-announcement/)

> — Source: [AWS SDKs and Tools version lifecycle](https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html)

### 4.2 Credentials

**The courseware's default procedure runs in the opposite direction from current best practice.**
This is the most important item here.

| Courseware | Current recommendation | Module |
|---|---|---|
| Presents creating an IAM user and storing access keys in `~/.aws/credentials` with `aws configure` as the **default procedure** for setting up a development environment | Human users use **temporary credentials through federation** with an identity provider. For centralized access management, **AWS IAM Identity Center** is recommended. Workloads use the temporary credentials of an **IAM role** | [M03] [M04] |

The AWS CLI credential recommendation order. **IAM user long-term credentials are classified as
"not recommended."**

| Rank | Method |
|---|---|
| 1 | Console-credential-based short-term credentials (`aws login`) |
| 2 | IAM Identity Center |
| 3 | IAM short-term credentials |
| 4 | EC2 instance metadata |
| 5 | Assume role |

Long-term access keys are **limited to exception use cases such as workloads that cannot use IAM
roles**. The JetBrains toolkit documentation also states plainly not to authenticate as an IAM user
when developing purposeful software or handling real data.

**Root user access keys are strongly discouraged.** The root user has complete access to every
service and resource in the account, including billing information. The courseware puts the root
user in its principal list and role example diagram but never covers protecting it. Every account
type (standalone, management, member) must configure MFA on the root user, and without MFA it must
be registered **within 14 days** of the first console sign-in attempt. A root user can register up to eight MFA devices. [M04]

> — Source: [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html)

> — Source: [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

> — Source: [Root user best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html)

> — Source: [AWS IAM credentials — Toolkit for JetBrains](https://docs.aws.amazon.com/toolkit-for-jetbrains/latest/userguide/setup-credentials.html)

### 4.3 How the SDKs Are Used

| Item | Why it is discouraged | Replacement | Module |
|---|---|---|---|
| **The boto3 resources interface** | The AWS Python SDK team has **no plans to add new features** to the resources interface. The existing interface keeps working through boto3's lifecycle, but new service features arrive on the client interface. Resource instances are **not thread safe** and must be created per thread or process | `boto3.client(...)` | [M03] [M05] [M06] [M07] [M08] [M09] |
| **SDK retry `legacy` mode** | This is each SDK's behavior from before `standard` mode. **It has no standard retry quota, so it keeps retrying at full speed even during a service outage.** Retry counts, backoff timing, which errors are retried, and throttling behavior all vary by language | `standard` mode (`retry_mode=standard` / `AWS_RETRY_MODE=standard`) | [M04] |

**The boto3 resources interface is the most widespread discouraged item in this course.** Python
examples in six modules use it.

M07 has a particularly confusing point. The reason the Python **higher-level** cell is empty is
exactly this: boto3's higher-level DynamoDB interface *is* the resources interface
(`boto3.resource('dynamodb')` and `dynamodb.Table`). Another example in the same courseware creates a
`boto3.client('dynamodb')` while the comment right above it says "get the service resource", conflating the two interfaces.

`legacy` retry mode exists only in Java, Python, Ruby, PHP, C++, and the CLI, and not in .NET, Go,
Kotlin, Rust, Swift, or JavaScript.

> — Source: [Boto3 resources](https://docs.aws.amazon.com/boto3/latest/guide/resources.html)

> — Source: [Retry behavior](https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html)

### 4.4 Instrumentation and Tracing

| Item | Why it is discouraged | Replacement | Module |
|---|---|---|---|
| **The X-Ray SDK** | X-Ray is transitioning its primary instrumentation standard to OpenTelemetry and AWS recommends adopting it | AWS Distro for OpenTelemetry (ADOT), CloudWatch Application Signals, CloudWatch OTel endpoint | [M14] |
| **The X-Ray daemon** | It follows the same maintenance timeline as the SDKs and the documentation guides migration | The CloudWatch agent or the OpenTelemetry Collector | [M14] |
| **The X-Ray console** | AWS is no longer developing it. The console path moved into CloudWatch | Trace Map under X-Ray traces in the CloudWatch console | [M01] [M02] [M14] |

> — Source: [Migrating from X-Ray instrumentation to OpenTelemetry instrumentation](https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html)

> — Source: [Use a console](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html)

### 4.5 Storage and Databases

| Item | Why it is discouraged | Replacement | Module |
|---|---|---|---|
| **Path-style S3 requests** (`addressing_style = path`) | They are currently supported in all Regions. The deprecation date was postponed by the September 23, 2020 update, and the documentation gives no new schedule. For website content accessed from a browser they can conflict with the same-origin security model, so avoiding them is recommended | Virtual-hosted-style URLs (the SDK default). For web content, an S3 website endpoint or CloudFront | [M05] |
| **S3 Object Lambda** | Since November 7, 2025 it is available only to **existing customers already using it and a select set of partners**. AWS stated it will continue security and availability improvements but **has no plans to introduce new features** | The Dynamic Image Transformation for Amazon CloudFront solution, invoking Lambda directly through CloudFront, API Gateway, or Lambda function URLs, or processing in the client | [M06] |
| **`get_paginator('list_objects')`** | This is the paginator for the v1 operation. The S3 API documentation recommends `ListObjectsV2` for application development | `client.get_paginator('list_objects_v2')` | [M06] |
| **Reduced Redundancy Storage (RRS)** | AWS does not recommend RRS and states that **S3 Standard is more cost effective**. RRS objects are designed for an average annual expected loss of 0.01%, and requesting a lost object returns a 405 error | Stay on S3 Standard, or move to Standard-IA or the Glacier classes | [M06] |
| **Checking a bucket's Region with `GetBucketLocation`** | The documentation says it is no longer a best practice. It is still supported for backward compatibility | The `HeadBucket` operation (the `x-amz-bucket-region` response header) | [M05] [M06] |
| **A signature version 2 `Authorization` header example** | Most Regions support only signature version 4, and signature version 2 is in the process of being deprecated. The documentation gives no end date | Signature version 4 (the SDK default) | [M05] |
| **Amazon Timestream for LiveAnalytics** | New customer access ended on June 20, 2025. Existing customers can continue to use it | Amazon Timestream for InfluxDB (the documentation recommends new customers evaluate it) | [M07] |

**The courseware introduces S3 Object Lambda as a general feature anyone can start using.** Keep it
for conceptual explanation, but **do not present it as the recommended path for a new design.**

> — Source: [Virtual hosting of buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html)

> — Source: [S3 Object Lambda availability change](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html)

> — Source: [ListObjects](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html)

> — Source: [Understanding and managing Amazon S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)

> — Source: [GetBucketLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLocation.html)

> — Source: [Specifying signature version in request authentication](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html)

> — Source: [Amazon Timestream for LiveAnalytics availability change](https://docs.aws.amazon.com/timestream/latest/developerguide/AmazonTimestreamForLiveAnalytics-availability-change.html)

### 4.6 API Gateway

The mapping templates the courseware spends the most time on sit last in the current recommended order.

| Item | Courseware | Current recommendation | Module |
|---|---|---|---|
| **Data transformation** | Explains request and response handling around mapping templates | ① Proxy integration → ② parameter mapping (no VTL) → ③ mapping template transformation. The documentation recommends using proxy integration for REST APIs whenever possible | [M10] |

API keys, usage plan quotas, stage variables, Data tracing, and the `TOKEN` authorizer are not classified by their modules as courseware errors, changes, or discouraged items, so they are in [Section 8.6](#86-still-correct-in-the-courseware-but-worth-knowing).

> — Source: [Data transformations for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-data-transformations.html)

### 4.7 Authentication and Authorization

| Item | Why it is discouraged | Replacement | Module |
|---|---|---|---|
| **The implicit grant** | The official documentation names it a **legacy authorization grant**. Users can intercept and inspect the token, it issues no refresh token, and it is not compatible with PKCE | The authorization code grant with PKCE. For public clients, enable only the authorization code grant | [M12] |
| **The identity pool basic (classic) flow** | The documentation states that **the enhanced flow is the most secure choice with the least developer effort**, and presents not enabling basic authentication by default on new identity pools as a best practice | The enhanced flow (`GetId` → `GetCredentialsForIdentity`) | [M12] |

The courseware presents the three OAuth grants with no preference. **The security best practice for
a public client app is to enable only the authorization code grant and implement PKCE.**

> — Source: [OAuth 2.0 grants](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints-oauth-grants.html)

> — Source: [Identity pools authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html)

> — Source: [App client types](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html)

### 4.8 Deployment and Compute

| Item | Courseware | Current | Module |
|---|---|---|---|
| **DLQ as the async best practice** | "The best practice for asynchronous invocation is to create and use a DLQ" | The documentation presents a DLQ as an **alternative to an on-failure destination.** On-failure destinations support more targets, include function response details in the invocation record, and can be configured per function, version, or alias | [M09] |
| **Relying on the runtime's bundled SDK** | "The Python and Node.js runtimes include the SDK, so you do not need to bundle them" | The documentation recommends **always including the SDK modules your code uses, and their dependencies, in the deployment package or a Lambda layer** to fully control dependencies and maximize backward compatibility during automatic runtime updates | [M09] |

**There is a hidden trap in the bundled-SDK item.** Recursive loop detection requires a minimum SDK
version, so if the runtime's bundled version is lower, detection does not work. The documentation
says to use the runtime's bundled SDK only when you cannot include extra packages in the deployment
(the Lambda console code editor, CloudFormation inline code).

> — Source: [Retaining records of asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html)

> — Source: [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

### 4.9 AI Coding Tools

| Item | Status | Replacement | Module |
|---|---|---|---|
| **Amazon Q Developer IDE plugins** | AWS will end support on **April 30, 2027** and directs you to look at Kiro for similar capabilities (agentic coding, chat, MCP support) | Kiro (IDE, CLI, autonomous web agent) | [M03] |

> — Source: [Amazon Q Developer IDE plugins end of support](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html)

---

## 5. What Was Renamed

The capability is the same but the name changed. **Search the documentation for the old name and you
either find nothing or land on an old page.**

### 5.1 Screens and Console Paths

| Courseware term | Current | Module |
|---|---|---|
| X-Ray **Service map** | The **X-Ray Trace Map** in the CloudWatch console. The X-Ray service map and the CloudWatch ServiceLens map were combined | [M01] [M02] [M14] |
| X-Ray **Insights** (a separate screen) | Included under **Insights** in the CloudWatch console | [M14] |
| API Gateway: choose TEST in the **Client** box of the **Method Execution** pane | Choose the method in the Resources pane → the **Test** tab → Test. The current documentation procedure has no Method Execution pane | [M10] |
| Cognito **hosted UI** | There are two branding versions: **managed login** (the updated user experience) and **hosted UI (classic)** (the first-generation version, with a simpler design, fewer features, and no passkey sign-in) | [M02] [M12] |
| The **AWS Builder Labs** landing page | An entry within AWS Skill Builder's **immersive learning** page | [M01] [M15] |

> — Source: [Use a console](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray-interface-console.html)

### 5.2 Service and Feature Names

| Courseware term | Current | Module |
|---|---|---|
| **Swagger** / `swagger: "2.0"` | **OpenAPI.** The documentation is titled "Develop REST APIs using OpenAPI in API Gateway" and supports v2.0 (equivalent to Swagger 2.0) and v3.0. The URL path still contains `swagger-extensions` | [M10] |
| **Web identity federation** (listing Amazon, Facebook, Google) | **OIDC federation.** Described for OIDC-compatible IdPs generally, with GitHub Actions as the leading example | [M04] |
| **Burst concurrency** | **Concurrency scaling rate** and **concurrency scaling limit**. The figure (1,000 execution environments per 10 seconds) is unchanged | [M09] |
| **.NET Core** (Lambda runtime) | **.NET.** The .NET in the current supported runtimes table is `dotnet10`. `dotnet8` and `dotnet9` (container-only) were deprecated on November 10, 2026 | [M09] |
| `CreateTableResult` (Java) | `CreateTableResponse`. The courseware's name does not exist in AWS SDK for Java 2.x, and M08 classifies it as a courseware error | [M08] |
| **`Amazon.S3.Encryption`** (.NET namespace) | In AWS SDK for .NET V4 the S3 encryption client left the `AWSSDK.S3` package and moved to the separate NuGet package `Amazon.Extensions.S3.Encryption` | [M05] |

### 5.3 Wording That Became More Specific

Cases where the wording changed to state the same fact more precisely.

| Courseware | Current | Module |
|---|---|---|
| SigV4 "the exact request expiration period varies by service" | **In most cases the request must reach AWS within 5 minutes** of the timestamp. Multi-Region requests use **SigV4a** (asymmetric signing) | [M03] [M04] |
| ElastiCache "**Redis or Memcached**" | **Valkey, Memcached, and Redis OSS**, three engines, with serverless and node-based deployment options | [M07] [M08] |
| JVM DNS TTL "**60 seconds** or less" | **5 seconds.** Also, `networkaddress.cache.ttl` is a **security property**, not a system property, so it cannot be set with a `-D` flag | [M04] |

> — Source: [AWS Signature Version 4 for API requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html)

> — Source: [Set the JVM TTL for DNS name lookups](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/jvm-ttl-dns.html)

> — Source: [AWS database selection decision guide](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html)

> — Source: [.NET SDK V4 migration](https://docs.aws.amazon.com/sdk-for-net/v4/developer-guide/net-dg-v4.html)

---

## 6. What Defaults Changed

**This is the category that trips people up most quietly.** This chapter has only the items a module classifies as **changed behavior or defaults**. Items where the courseware statement is still correct are in [Section 8.6](#86-still-correct-in-the-courseware-but-worth-knowing). If you followed the courseware and the
screen looks different or a command fails, the cause is usually here.

### 6.1 S3

| Item | Courseware | Current default | Result | Module |
|---|---|---|---|---|
| **Creating a bucket with a public ACL** | An example that creates a bucket with `CannedACL = S3CannedACL.PublicRead` | ACLs disabled by default | A PUT specifying a public ACL fails with **400 `AccessControlListNotSupported`**. With account-level `BlockPublicAcls` on, the `PUT Bucket` request itself fails | [M06] |
| **Recommended static hosting path** | The S3 website endpoint | **AWS Amplify Hosting** is recommended first. If the bucket is encrypted with SSE-KMS, **CloudFront with OAC is required** | The website endpoint supports neither HTTPS nor access points | [M02] |
| **CORS configuration format** | "Create a CORS configuration **XML file**" | The console requires **JSON.** XML remains valid on the REST API and SDK paths | You cannot paste the courseware XML into the console | [M06] |
| **Presigned URL signature version** | `AWSAccessKeyId` / `Signature` / `Expires` (signature version 2 form) | Every URL that `aws s3 presign` creates uses **SigV4**. The query parameters are `X-Amz-Algorithm`, `X-Amz-Credential`, `X-Amz-Date`, `X-Amz-Expires`, `X-Amz-SignedHeaders`, and `X-Amz-Signature` | You have to configure the Region explicitly. `--expires-in` defaults to 3600 seconds with a maximum of 604800 (7 days) | [M06] |

> — Source: [About Object Ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html)

> — Source: [Hosting a static website using Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html)

> — Source: [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html)

> — Source: [aws s3 presign](https://docs.aws.amazon.com/cli/latest/reference/s3/presign.html)

> — Source: [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)

> — Source: [Website endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html)

> — Source: [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)

### 6.2 DynamoDB

| Item | Courseware | Current default | Module |
|---|---|---|---|
| **Capacity mode** | Says only "capacity sizing" without distinguishing modes, and "you must provision the table's capacity when you create a table with the AWS CLI or an AWS SDK" | **On-demand mode is the default and recommended throughput option.** `BillingMode` is not required, and choosing `PAY_PER_REQUEST` means you cannot specify `ProvisionedThroughput` | [M02] [M07] [M08] |
| **What follows from that** | — | Create a table with default settings and you get on-demand, so **the lab screen differs from older screenshots.** On-demand incurs no throughput charge when traffic is zero | [M02] |
| **`.NET` synchronous methods** | Synchronous calls such as `client.CreateTable(request)` | Service clients built for .NET 8 or later and .NET Standard 2.0 support **async only**, and only the .NET Framework 4.7.2 build supports both. The current official example is `await ...CreateTableAsync(...)` with `BillingMode.PAY_PER_REQUEST` | [M06] [M08] |

> — Source: [DynamoDB on-demand capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode.html)

> — Source: [CreateTable code example (DynamoDB)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/example_dynamodb_CreateTable_section.html)

### 6.3 Lambda

| Item | Courseware | Current | Module |
|---|---|---|---|
| **Where code is stored** | "Lambda stores your code in **Amazon S3** and encrypts it at rest" | **Lambda-managed storage** (300 GB per account per Region, uncompressed) is the default, with self-managed S3 code storage in your own bucket as an option. Encryption at rest is provided in both cases | [M09] |
| **`invoke --payload`** | Passes a JSON string directly | AWS CLI v2 requires `--cli-binary-format raw-in-base64-out`. To make it the default, `aws configure set cli-binary-format raw-in-base64-out` | [M09] |

> — Source: [Data encryption at rest (Lambda)](https://docs.aws.amazon.com/lambda/latest/dg/security-encryption-at-rest.html)

> — Source: [Invoking a function asynchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html)

### 6.4 IAM

| Item | Courseware | Current | Module |
|---|---|---|---|
| **"Root credentials are always allowed"** | Stated flatly | True within a single account. But **an AWS Organizations SCP restricts principals including the root user of a member account**, and an RCP also affects the effective permissions of identities including the root user. The root credentials of a member account can even be removed | [M04] |
| **What `PowerUserAccess` excludes** | "All services except IAM and AWS Organizations" | Default version v12 also excludes `account:*`, and in exchange **allows 9 exception actions** such as `account:GetAccountInformation` | [M04] |
| **Credential precedence** | Gives two different lists on two slides and puts the instance profile last | It **separates two concepts**: the setting lookup precedence (code → JVM system properties → environment variables → shared credentials → shared config → SDK defaults, six levels) and the credential provider chain (access keys → web identity and OIDC → login providers → IAM Identity Center → assume role → container → process → IMDS) | [M04] |

> — Source: [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

> — Source: [Root user best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html)

> — Source: [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html)

> — Source: [PowerUserAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/PowerUserAccess.html)

> — Source: [Standardized credential providers](https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html)

### 6.5 AWS SAM

| Item | Courseware | Current | Module |
|---|---|---|---|
| **`sam package` as a separate step** | Build artifacts with `sam package` before deploying and pass the S3 bucket name directly | The documentation notes that `sam deploy` **implicitly performs what `sam package` does.** To have the bucket created automatically use `--resolve-s3`; specifying it together with `--s3-bucket` produces an error. It does not call `sam package` discouraged | [M13] |

> — Source: [sam package](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-package.html)

---

## 7. What Numbers and Limits Changed

Values that are easy to get wrong on an exam and in production alike.

### 7.1 What Got Bigger

| Item | Courseware | Current | Module |
|---|---|---|---|
| S3 multipart upload maximum object size | **5 TB** | The multipart upload limits page states **48.8 TiB** and the object upload page states **up to 50 TB** (a 5 MB to 50 TB range). The single PUT limit of **5 GB** is unchanged | [M06] |
| S3 Batch Operations supported operations | **7** | **11.** Checksum calculation, deleting all object tags, updating object encryption, and replicating existing objects (Batch Replication) were added. Manifest specification methods grew from 2 to **4** | [M06] |
| DynamoDB provisioned throughput decreases | Up to **4 per day** | It **starts with 4 per day** (UTC), **1 is replenished each hour**, and the maximum held concurrently is 4, so across 24 hours the total can reach **27** | [M08] |
| DAX write-through operations | **4** | The DAX concepts document lists 4 and the DAX consistency document lists **5**, including `TransactWriteItems`, so the documents differ | [M08] |
| Lambda async invocation record destinations | **4** | **5.** An Amazon S3 bucket (on failure only) was added | [M09] |
| Lambda async invocation payload | **256 KB** | **1 MB.** Synchronous request and response are 6 MB each (same as the courseware) and a streaming response is 200 MB | [M09] |
| Lambda function timeout maximum | **15 minutes (900 seconds)** | The Lambda configuration documentation gives a maximum of **1,800 seconds (30 minutes)** per invocation. The serverless service selection guide, read on the same day, says 15 minutes, so the documents differ. This material follows the Lambda configuration documentation | [M09] |
| Skill Builder free digital courses | **600+** | The courseware's "600 or so" is still not wrong. As of December 22, 2026 there are **900+** free self-paced digital courses and over **1,000** free learning resources overall | [M15] |

### 7.2 What Got Smaller or Gained Conditions

| Item | Courseware | Current | Module |
|---|---|---|---|
| Capacity mode switching | "Once every 24 hours" | Provisioned to on-demand is **up to 4 times within a 24-hour rolling window**; on-demand to provisioned is **any time** | [M08] |
| API Gateway throttling types | **Two** | **Four.** AWS throttle limits (not customer-changeable) → per-account limits → per-API and per-stage limits → per-client limits. They apply in reverse order and are **all best-effort** | [M10] |
| Deployment package "3 MB for inline console editing" | Listed in the table | **This entry is not in the current quotas table.** The condition for using the console code editor is an interpreted-language runtime (Python, Node.js, Ruby) and **under 50 MB uncompressed**. Container image functions cannot be edited in the console | [M09] |

> — Source: [Quotas and limits for multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html)

> — Source: [Batch Operations supported operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-operations.html)

> — Source: [Service quotas for Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html)

> — Source: [Considerations when switching capacity modes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-switching-capacity-modes.html)

> — Source: [Configure Lambda Event Function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html)

> — Source: [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)

> — Source: [Throttle requests to your REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html)

> — Source: [Retaining records of asynchronous invocations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html)

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

---

## 8. What the Courseware Does Not Cover

Capabilities and statuses that anyone learning this course **should at least know about**. Only
items within the scope of this course are included. This material could not establish the point in
time the courseware is based on, so it does not assert "since the courseware". Dates are given only
for items whose introduction was confirmed in a documentation history or an announcement, and an item without a
date means the date was not confirmed.

### 8.1 Compute

| Item | Content | Module |
|---|---|---|
| **Three Lambda compute primitives** | The documentation presents three primitives designed for different workload patterns. **Lambda Event Functions** (formerly Lambda functions; respond to events and API calls, each invocation runs independently, scales horizontally with demand, up to 30 minutes per invocation), **Lambda Web Functions** (run web applications and API backends as an HTTP server, up to 15 minutes per HTTP request), and **Lambda MicroVMs** (start almost instantly and hold state for up to 8 hours per session, counting running and paused time together, in an isolated compute environment). All three share no server management, usage-based billing, managed networking, and Firecracker virtualization. The API operations (`CreateFunction`, `Invoke`) and the `AWS::Lambda::Function` resource type still use `function`. The Lambda document history lists Web Functions on September 23, 2026 (deployment and quotas) and October 12, 2026 (feature documentation). **This course's labs are on the Event Functions path**, so the lab content does not change, but you need to know the three are distinguished when you go to the documentation | [M01] [M02] [M09] |
| **Lambda recursive loop detection** | On by default, free, no X-Ray active tracing required. Behavior and limits are in [Section 8.6](#86-still-correct-in-the-courseware-but-worth-knowing) | [M09] [M14] |
| **The OS-only runtime `provided.al2023`** | The path for running Go, Rust, and others | [M09] |

> — Source: [What is AWS Lambda?](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)

> — Source: [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

### 8.2 Observability

The courseware covers only CloudWatch and X-Ray. Here is what is in this space as of December 22, 2026.

| Item | Content | Module |
|---|---|---|
| **CloudWatch Application Signals** | Automatically collects metrics and traces from EC2, ECS, and Lambda applications and displays call volume, availability, latency, faults, and errors without writing code. Create and track **SLOs and SLIs**, and see an automatically discovered application topology map. Supports Java, Python, Node.js, and .NET. The CloudWatch document history lists general availability on June 10, 2024 | [M02] [M14] |
| **Transaction Search** | Ingests **100% of transaction spans** as structured logs in CloudWatch. You can view traces containing up to **10,000** spans, stored in the `aws/spans` log group. The CloudWatch document history lists general availability on November 21, 2024 | [M14] |
| **CloudWatch Logs Insights** | Three query languages (Logs Insights QL, OpenSearch PPL, OpenSearch SQL), field indexes, pattern analysis, natural language query generation. **Charged by the volume of uncompressed log data scanned** | [M14] |
| **Embedded metric format (EMF)** | Generates custom metrics asynchronously in the form of logs. Needs only `logs:PutLogEvents`, not `cloudwatch:PutMetricData` | [M14] |
| **CloudWatch cross-account observability** | View source-account metrics, logs, and traces from a monitoring account. Multiple accounts' metrics in one graph, multiple accounts' log groups in one query | [M02] [M14] |
| **OpenTelemetry metrics in CloudWatch** | Ingested over OTLP and queried with **PromQL**. A metric-name-plus-labels model (up to 150 labels), handled in CloudWatch Query Studio. The documentation **recommends OpenTelemetry for new implementations** | [M14] |
| **More kinds of CloudWatch alarm** | Beyond metric alarms: **PromQL alarms, log alarms, and composite alarms** | [M14] |
| **CloudWatch Logs log classes** | **Standard**, **Essentials** (formerly Infrequent Access), and **Delivery**. Log group **deletion protection** is available too | [M14] |
| **Lambda advanced logging controls** | Set log format (text or JSON), log level (`FATAL` through `TRACE`), and destination log group **in the function configuration**. Destinations can be **S3 and Firehose** besides CloudWatch Logs | [M14] |
| **Trace collection by the CloudWatch agent** | Version 1.300025.0 and later collects OpenTelemetry traces. The documentation says the agent can replace the X-Ray daemon | [M02] [M14] |

> — Source: [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html)

> — Source: [Transaction Search](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Transaction-Search.html)

> — Source: [Document history for Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/DocumentHistory.html)

> — Source: [Migrating from X-Ray instrumentation to OpenTelemetry instrumentation](https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html)

> — Source: [CloudWatch OpenTelemetry Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/metrics-otel-overview.html)

> — Source: [Analyzing log data with CloudWatch Logs Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html)

> — Source: [Embedding metrics within logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Embedded_Metric_Format.html)

> — Source: [Log classes](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html)

> — Source: [Working with Lambda Event Function logs](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-logs.html)

### 8.3 Authentication and Authorization

| Item | Content | Module |
|---|---|---|
| **Cognito user pool feature plans** | **Lite** (sign-in features and the hosted UI (classic)), **Essentials** (includes managed login, choice-based sign-in, and email MFA, **the default for new user pools**), **Plus** (Essentials plus threat protection). A plan applies **per user pool** and cannot differ per app client. Check it in the console under `Settings` → `Feature plans` | [M02] [M12] |
| **managed login** | An updated user experience that uses the branding editor. The hosted UI (classic) is the first-generation version (simpler design, fewer features, no passkey sign-in). managed login **does not support user self-service profile management** such as attribute changes and MFA preferences, so the application must implement that part | [M02] [M12] |
| **IAM policy types** | The documentation lists 10 policy types: identity-based, resource-based, VPC endpoint, permissions boundary, SCP, RCP, ACL, AWS RAM resource share, session, and scope down policies. The courseware presents the first two as the most common types. The ones that grant permissions are identity-based, resource-based, ACLs, and RAM shares; the rest only set a ceiling | [M04] |
| **SigV4a** | **Asymmetric signing** for multi-Region requests | [M03] [M04] |

> — Source: [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html)

> — Source: [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html)

> — Source: [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html)

### 8.4 Data and Storage

| Item | Content | Module |
|---|---|---|
| **Aurora DSQL** | The decision guide puts **Aurora DSQL** in OLTP relational databases alongside Aurora PostgreSQL-Compatible and Aurora MySQL-Compatible. It is not in the courseware | [M07] |
| **The ElastiCache Valkey engine and serverless** | Valkey, Memcached, and Redis OSS as three engines, with serverless and node-based deployment. Serverless is compatible with Valkey 7.2 or later, Memcached 1.6.22 or later, and Redis OSS 7.1 | [M07] [M08] |
| **DynamoDB `EnhancedDocument`** | For avoiding data type descriptors in Java 2.x | [M08] |
| **DynamoDB bulk load (bulk put items)** | Loads data from Amazon S3 into an existing table without consuming the table's read or write capacity. Document history on November 5, 2026 | [M08] |
| **ExtendDB** | An open-source adapter compatible with the DynamoDB API that the DynamoDB local documentation recommends for new local development and testing. Document history on November 18, 2026 | [M07] |
| **S3 Batch Replication** | A batch operation that replicates existing objects | [M06] |

> — Source: [Working with bulk put items](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BulkPutItems.HowItWorks.html)

> — Source: [ExtendDB setup](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.html)

> — Source: [AWS database selection decision guide](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html)

> — Source: [Document history (Amazon DynamoDB)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DocumentHistory.html)

> — Source: [Setting up DynamoDB local (downloadable version)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html)

### 8.5 Tools and Languages

| Item | Content | Module |
|---|---|---|
| **Kiro** | The documentation directs you here as the replacement for the Amazon Q Developer IDE plugins. It comes as an IDE, a CLI, and an autonomous web agent, with agentic coding, chat, and MCP support | [M03] |
| **Step Functions JSONata and variables** | The documentation recommends JSONata for new state machines. Three fields (`Arguments`, `Output`, `Assign`) simplify the model | [M11] |
| **The `TestState` API** | The path for testing an individual state, replacing Step Functions Local | [M11] |
| **VPC link V2** | Can target an ALB and lets you pass `connectionId` as a stage variable | [M10] |
| **AWS SAM connectors** | With `AWS::Serverless::Connector` you declare only the Read/Write intent between resources and SAM generates the permissions. The SAM document history lists general availability on October 6, 2022 | [M13] |
| **Four Amazon Polly voice engines** | Generative, Long-form, Neural, Standard. The Polly document history lists Long-form on November 16, 2023 and Generative on March 28, 2024 | [M01] |
| **AWS Skill Builder immersive learning** | AWS Builder Labs (over 200 guided interactive labs), AWS Cloud Quest, AWS Jam, AWS SimuLearn, and an **AI-powered Learning Assistant** inside the lab context. The introduction date was not confirmed | [M01] [M15] |
| **Microcredentials** | Validate hands-on ability through real-time assessment in a live AWS environment. Serverless, agentic AI, application networking, incident response. **No Skill Builder subscription required** | [M15] |
| **AWS Certified Generative AI Developer – Professional** | A certification the documentation presents for developers. Offered in Korean as well | [M15] |
| **DVA-C03** | The revised version of this course's matching exam. **AI-assisted development and AI security are added** and container management comes in. The exam guide and an AWS blog post (September 2026) announced November 30, 2026 as the last day for DVA-C02 and December 1, 2026 as the start of DVA-C03. Both dates are earlier than the verification date (December 22, 2026), but the certification list page still put Developer – Associate under "Coming soon" on the same day, so we could not confirm that it is actually offered | [M15] |

> — Source: [Document history (AWS Lambda)](https://docs.aws.amazon.com/lambda/latest/dg/lambda-releases.html)

> — Source: [Document history (AWS SAM)](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/doc-history.html)

> — Source: [Document History for Amazon Polly](https://docs.aws.amazon.com/polly/latest/dg/doc-history.html)

> — Source: [AWS Certified Developer - Associate (DVA-C03) exam guide](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html)

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

### 8.6 Still Correct in the Courseware, but Worth Knowing

Each module put the items below in `What this document adds` (N.4), not under courseware errors, changes, or discouraged items. The courseware statement is still correct or the courseware does not cover the topic, so the items are not in the counts of [Section 2.1](#21-counts-by-module). They are easy to meet in a lab or in production, so they are gathered here.

| Area | Item | What the current documentation says | Module |
|---|---|---|---|
| S3 | **Object Ownership and ACLs** | The default for new buckets is **Bucket owner enforced**, and **all ACLs are disabled**. ACL set and update requests fail and access is evaluated by policies only. The courseware labels ACLs legacy and recommends IAM and bucket policies, so the courseware is not wrong | [M05] |
| S3 | **Consistency** | The documentation describes **strong read-after-write consistency** for object PUT and DELETE in all Regions together with eventual consistency for bucket configurations. The courseware states only "read-after-create consistency" | [M05] |
| S3 | **Public access** | New buckets, access points, and objects **do not allow public access.** AWS recommends turning on all four block-public-access settings on the account and the bucket. The website endpoint supports neither HTTPS nor access points, and an SSE-KMS bucket requires CloudFront with OAC | [M06] |
| S3 | **`ListBuckets` pagination** | AWS **strongly recommends using only paginated requests.** Non-paginated requests are **rejected entirely** for accounts with an approved quota above 10,000. The parameters are `continuation-token`, `max-buckets` (1 to 10000), `bucket-region`, and `prefix` | [M06] |
| S3 | **What event notification triggers cover** | There are non-API triggers too (lifecycle expiration and transition, Intelligent-Tiering tier moves, replication, restore). **Automatic deletion by lifecycle does not notify through `ObjectRemoved`**, so you need `s3:LifecycleExpiration:*` | [M06] |
| DynamoDB | **The definition sentence** | The courseware's "fast and predictable performance" is still not wrong. The current documentation says "**single-digit millisecond** performance at any scale" and adds serverless and distributed. The courseware's "under 10 milliseconds" does not contradict this, so it is not treated as a courseware error | [M02] [M07] |
| DynamoDB | **Empty attribute values** | **Empty string and empty binary values are allowed for non-key attributes.** Only string and binary values used as keys must have length greater than zero, and set types cannot be empty | [M08] |
| DynamoDB | **`LastEvaluatedKey`** | It **only means the previous Query stopped at a page boundary** (1 MB or `Limit`), not that more matching items remain. With a `FilterExpression`, a page can return zero matching items and still include a `LastEvaluatedKey` | [M08] |
| DynamoDB | **`ListTables` pagination** | Output is **paginated** with a maximum of **100** per page. To get everything you need a `LastEvaluatedTableName` → `ExclusiveStartTableName` loop | [M08] |
| DynamoDB | **Consumption of a failed conditional write** | Write capacity is consumed even when the condition evaluates false (not read capacity), and the amount depends on item size. The documents differ: one says it is based on the existing item size and 1 if there is no existing item (the item operations document), and another says the existing item or the new item you attempted (the read and write operations document). The courseware's "1 WCU" matches the first, so we did not assert it is wrong | [M08] |
| DynamoDB | **Legacy conditional parameters** | They do not appear in the courseware, whose examples are all expression-based. You meet them in older code. AWS recommends the expression parameters, and mixing them in one call produces an error. `AttributesToGet`→`ProjectionExpression`, `Expected`→`ConditionExpression`, `KeyConditions`→`KeyConditionExpression`, `QueryFilter` and `ScanFilter`→`FilterExpression`, `AttributeUpdates`→`UpdateExpression` | [M08] |
| Lambda | **Handling recursive loops** | **Recursive loop detection is the default behavior.** It tracks the request chain with X-Ray tracing headers, stops the next invocation after roughly **16** calls in the same chain, and notifies you through the Health Dashboard and email. It works without active tracing and is free. Detection covers loops between the function itself and **Amazon SQS, S3, SNS, and Amazon EventBridge custom event buses**, plus loops made only of Lambda functions. **It cannot detect a loop that includes another service such as DynamoDB**, so the courseware's manual measure (reserved concurrency of 0) still applies | [M09] [M14] |
| Lambda | **`/tmp` storage** | It is a setting **configurable from 512 MB to 10,240 MB in 1 MB increments.** There is no extra cost up to 512 MB and GB-seconds charges above that. SnapStart does not support ephemeral storage above 512 MB | [M09] |
| Lambda | **SnapStart** | "At no additional cost" is **limited to the Java managed runtimes.** For Python and .NET, snapshot caching charges (billed for a minimum of 3 hours) and restoration charges apply. Supported runtimes are **Java 11 or later, Python 3.12 or later, and .NET 8 or later**; other managed runtimes and OS-only runtimes are not supported. Container images are supported on the Lambda base images of the supported runtimes | [M09] |
| Lambda | **Concurrent execution limit of 1,000** | It is a default quota and **can be raised.** Note that **new AWS accounts start at a reduced value** and are raised automatically based on usage | [M09] |
| Lambda | **Event source list** | Neither Amazon Alexa nor AWS CloudTrail appears in the current "services that can invoke Lambda functions" table. **Absence from the table does not mean invocation is impossible, so we do not assert that.** The courseware's "Amazon CloudWatch" became **Amazon CloudWatch Logs** in the table | [M09] |
| API Gateway | **Integration passthrough** | The courseware's two conditions correspond to `WHEN_NO_MATCH` and `WHEN_NO_TEMPLATES` (**the documented recommendation**) and are still correct. The documentation adds `NEVER` (do not pass through and reject unmapped content types with HTTP 415) and describes **three choices**. With no `Content-Type` header, API Gateway defaults to `application/json` | [M10] |
| API Gateway | **Promoting a canary** | The promotion mechanism is ① resetting the stage's `deploymentId` to the canary's ② copying canary stage variables to the stage variables ③ lowering the canary traffic percentage to 0.0%. **Promotion alone does not disable the canary**, and to go back you must remove `canarySettings` | [M10] |
| API Gateway | **Private integrations** | `HTTP` and `HTTP_PROXY` are backend HTTP endpoint integrations, and a private integration is a **separate configuration**: `HTTP_PROXY` plus `connectionType=VPC_LINK` plus the `connectionId` of a VPC link V2. VPC link V2 can target **an ALB** as well as an NLB | [M10] |
| API Gateway | **API keys** | The courseware does not recommend API keys as an authentication mechanism. The documented best practice is **not to use API keys for authentication and authorization that controls API access**, and access control belongs to IAM roles, Lambda authorizers, and Cognito user pools. If a usage plan contains several APIs, a valid API key for one of them **can access every API in that plan** | [M10] |
| API Gateway | **Usage plan quotas** | Throttles and quotas are applied **best-effort, not as hard limits**, so clients can exceed them. Do not rely on them for cost control or blocking access. Use AWS Budgets for cost and AWS WAF for requests | [M10] |
| API Gateway | **Stage variables** | They are **not intended for sensitive data such as credentials.** If an integration needs sensitive data, use the output of a Lambda authorizer | [M10] |
| API Gateway | **Data tracing** | It is **not recommended for production APIs because sensitive data may be logged.** Use `ERROR` or `INFO` for execution logging | [M10] |
| API Gateway | **Stage Editor and the authorizer name** | The current documentation also uses the name Stage Editor, and the layout of the settings screen differs from the documented procedure. The documentation writes "Lambda authorizer (formerly known as a custom authorizer)" and the courseware already uses the current name. The method authorization type value is still `CUSTOM` | [M10] |
| API Gateway | **Lambda authorizer `TOKEN` type** | The courseware presents token-based and request-parameter-based with no preference. The documentation **recommends the `REQUEST` authorizer** because it can use multiple identity sources and separate cache keys, but it does not call `TOKEN` discouraged | [M12] |
| Cognito | **`UnusedAccountValidityDays` and developer attributes** | Neither is in the courseware. `UnusedAccountValidityDays` is a legacy parameter, and once you set `TemporaryPasswordValidityDays` (default 7 days, range 0 to 365) you can no longer set a value for it. Developer attributes (the `dev:` prefix) are a legacy feature replaced by per-app-client attribute read and write permissions (`ReadAttributes` / `WriteAttributes`) | [M12] |
| Step Functions | **The Map state `Iterator` and `Parameters` fields** | The courseware does not use these fields. The documentation says both are **deprecated**, that existing definitions keep working, and strongly recommends switching to `ItemProcessor` and `ItemSelector` | [M11] |
| Step Functions | **JSONata and variables** | The courseware explains JSONPath. The documentation supports **JSONata** and **recommends it for new state machines**. Choosing JSONata reduces five JSONPath fields to `Arguments` and `Output`, and variables (`Assign`) let you reference data stored in one step from any later step | [M11] |
| IAM and CLI | **AWS CLI output formats** | Beyond the `json`, `yaml`, and `text` the courseware names, there are `yaml-stream`, `table`, and `off`, and `json` is the default. Note that `--output text` paginates **before** `--query` is applied and runs the query per page, so output can be longer than expected | [M04] |
| Observability | **Alarm M out of N** | When `Datapoints to Alarm` (M) is smaller than `Evaluation Periods` (N), the alarm fires without consecutive breaches. M14 did not classify the courseware's "three consecutive periods" explanation as a courseware error and listed it as an addition. The M out of N alarm is an entry in the CloudWatch document history on December 8, 2017 | [M14] |
| Observability | **Local JSON sampling rules in code** | Each instance samples independently so the overall rate rises, and changing a rule requires a redeploy. A rule defined in the service divides the reservoir across instances and is managed without a redeploy. The documentation does not mark local rules as discouraged and only explains the difference | [M14] |
| SAM | **The `AmazonDynamoDBReadOnlyAccess` managed policy** | The documentation does not call this policy discouraged. Its `Resource` is `*`, so it applies to every DynamoDB table in the account. A SAM policy template (`DynamoDBReadPolicy` with `TableName`) or `AWS::Serverless::Connector` can scope it to the target resource | [M13] |
| Learning | **The `www.aws.training` portal** | The courseware's `www.aws.training/SessionSearch` address still responded on December 22, 2026. The current learning entry point is **AWS Skill Builder** | [M15] |

> — Source: [About Object Ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html)

> — Source: [Amazon S3 data consistency model](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)

> — Source: [Hosting a static website using Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html)

> — Source: [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)

> — Source: [ListBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBuckets.html)

> — Source: [Amazon S3 event notification types and destinations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html)

> — Source: [Working with items in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html)

> — Source: [PutItem API](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html)

> — Source: [DynamoDB read and write operations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html)

> — Source: [Query pagination (DynamoDB)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.Pagination.html)

> — Source: [ListTables](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListTables.html)

> — Source: [Legacy conditional parameters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.html)

> — Source: [Use Lambda recursive loop detection to prevent infinite loops](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html)

> — Source: [Configure ephemeral storage for Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html)

> — Source: [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)

> — Source: [Invoking Lambda functions from AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html)

> — Source: [Integration passthrough behaviors](https://docs.aws.amazon.com/apigateway/latest/developerguide/integration-passthrough-behaviors.html)

> — Source: [Canary release deployment for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/canary-release.html)

> — Source: [Set up a private integration](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-private-integration.html)

> — Source: [Usage plans and API keys](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html)

> — Source: [Stage variables](https://docs.aws.amazon.com/apigateway/latest/developerguide/stage-variables.html)

> — Source: [Execution logging for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-execution-logging.html)

> — Source: [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html)

> — Source: [PasswordPolicyType](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_PasswordPolicyType.html)

> — Source: [User pool attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html)

> — Source: [Map state (inline)](https://docs.aws.amazon.com/step-functions/latest/dg/state-map-inline.html)

> — Source: [Transforming data with JSONata](https://docs.aws.amazon.com/step-functions/latest/dg/transforming-data.html)

> — Source: [Setting the output format in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-output-format.html)

> — Source: [Configuring how CloudWatch alarms treat missing data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html)

> — Source: [Configuring sampling rules](https://docs.aws.amazon.com/xray/latest/devguide/xray-console-sampling.html)

> — Source: [AmazonDynamoDBReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html)

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

---

## 9. What Documentation Paths Moved

Cases where a courseware link lands on a different page or returns a 404. **This matters most when
copying by hand from printed material.**

### 9.1 Returns 404

| Courseware URL | Module |
|---|---|
| `AWSSdkDocsNET/latest/V3/DeveloperGuide/net-dg-install-assemblies.html` | [M03] |
| `docs.aws.amazon.com/pt_br/cli/latest/...` (an SDK install link) | [M03] |
| `docs.aws.amazon.com/AWSToolkitEclipse/latest/GettingStartedGuide/lambda.html` | [M09] |
| `aws.amazon.com/certification/certification-paths/` | [M15] |

### 9.2 Redirects Elsewhere

| Target | Courseware path | Current location | Module |
|---|---|---|---|
| S3 developer guide | `/AmazonS3/latest/dev/` | `/AmazonS3/latest/userguide/` | [M05] [M06] |
| S3 changing storage class | `ChgStoClsOfObj.html` | `storage-class-intro.html` (the separate page was merged in) | [M06] |
| DynamoDB quotas | `Limits.html` | Split into **two pages**: `ServiceQuotas.html` (adjustable quotas) and `Constraints.html` (fixed constraints) | [M07] |
| Java SDK client creation | `sdk-for-java/latest/developer-guide/using.html` | The "Create a service client" section of `work-witih-clients.html` | [M07] |
| DynamoDB on-demand pricing | `aws.amazon.com/dynamodb/pricing/on-demand/` | `aws.amazon.com/dynamodb/pricing/` (consolidated) | [M07] |
| Lambda quotas | `/lambda/latest/dg/limits.html` | `/lambda/latest/dg/gettingstarted-limits.html` | [M09] |
| Lambda permissions | `/lambda/latest/dg/intro-permission-model.html` | `/lambda/latest/dg/lambda-permissions.html` | [M09] |
| Lambda API reference | `/lambda/latest/dg/API_*.html` | `/lambda/latest/api/API_*.html` | [M09] |
| IAM evaluation logic | `AccessPolicyLanguage_EvaluationLogic.html` | `reference_policies_evaluation-logic.html` | [M04] |
| IAM getting started | `getting-started_create-admin-group.html` | `getting-started-account-iam.html` | [M04] |
| CLI profiles | `cli-configure-profiles.html` | `cli-configure-files.html` | [M04] |
| CLI configure | `cli-configure-quickstart.html` | `cli-chap-configure.html` | [M04] |
| Boto3 credentials | `boto3.amazonaws.com/v1/documentation/api/latest/guide/credentials.html` | `docs.aws.amazon.com/boto3/latest/guide/credentials.html` | [M04] |
| CloudWatch alarms | `/AmazonCloudWatch/latest/DeveloperGuide/AlarmThatSendsEmail.html` | `/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html` | [M14] |
| Eclipse toolkit | `toolkit-for-eclipse/v1/user-guide/` | `toolkit-for-jetbrains/latest/userguide/welcome.html` | [M04] [M09] |
| AWS pricing whitepaper | `.../how-aws-pricing-works/welcome.html` | `.../how-aws-pricing-works/` | [M15] |
| Exam list | `aws.amazon.com/certification/exams` | `aws.amazon.com/certification/` | [M15] |
| AWS Builder Labs | `/training/digital/aws-builder-labs` | `/training/digital/immersive-learning/` | [M15] |
| Tech Talks | `/events/online-tech-talks/on-demand` | `/events/online-tech-talks/` | [M15] |
| Skill Builder learn | `explore.skillbuilder.aws/learn` | The Skill Builder root domain | [M15] |
| AWS Workshops | `workshops.aws` | The workshops path on AWS Builder Center | [M15] |
| Follow-on course registration | `www.aws.training/SessionSearch?...` | The courseware address still responded on December 22, 2026. `aws.amazon.com/training/classroom/<course>/` redirects to a Skill Builder course page | [M01] [M15] |
| Lambda Visual Studio toolkit | `/lambda/latest/dg/csharp-package-toolkit.html` | Redirects to the Lambda developer guide root. **Not the topic it originally covered** | [M09] |

> — Source: [Tools to develop, deploy, and manage Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html)

> — Source: [AWS Toolkit for JetBrains](https://docs.aws.amazon.com/toolkit-for-jetbrains/latest/userguide/welcome.html)

> — Source: [AWS Classroom Training](https://aws.amazon.com/training/classroom/advanced-developing-on-aws/)

### 9.3 The URL Lives but the Content Is Different

The hardest type to notice. **The response is 200 and the page opens, but the content is a different
generation.**

| Target | What the courseware expects | Actual | Module |
|---|---|---|---|
| `sdk-for-java/latest/developer-guide/metrics.html` | Enabling metrics with 1.x system properties | Serves **2.x content**, where enabling is done by choosing a `MetricPublisher` implementation (`CloudWatchMetricPublisher` and others) | [M03] |
| `sdk-for-java/v1/developer-guide/jvm-ttl-dns.html` | The current JVM TTL guidance | Redirects within the v1 path but is **still the v1 guide** | [M04] |
| The ".NET advanced configuration" link | The current .NET guidance | Still the **v3 path** | [M03] |
| `AWSJavaScriptSDK/latest/` | The current JavaScript SDK API reference | The **v2 API reference path**. The URL itself responds | [M03] |

> — Source: [AWS SDK for Java 1.x](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/getting-started.html)

> — Source: [Migrating to the AWS SDK for JavaScript v3](https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/migrate.html)

---

## 10. If You Are Writing Code Now

What to check, in order, when moving a courseware example into production code. **Follow this table
and you avoid most of the traps in this document.**

### 10.1 Pre-Start Checklist

| # | Check | Section |
|---|---|---|
| 1 | Is the **SDK major version** a supported one? Java 2.x (`software.amazon.awssdk`), .NET 4.x, JavaScript v3, Go V2 | [3.1](#31-aws-sdk-major-versions) |
| 2 | Is the **Lambda runtime** in the current supported table? The courseware's `python3.8`, `python3.9`, `nodejs12.x`, `go1.x`, and `.NET Core` are all at end of support | [3.2](#32-lambda-runtimes) |
| 3 | Are you using **AWS CLI v2**? | [4.1](#41-aws-cli-v1) |
| 4 | Are your **credentials** something other than long-term access keys? IAM Identity Center or an IAM role | [4.2](#42-credentials) |
| 5 | In Python, are you using **`boto3.client()`** rather than `boto3.resource()`? | [4.3](#43-how-the-sdks-are-used) |
| 6 | For tracing, are you on the **OpenTelemetry** path rather than the X-Ray SDK? | [4.4](#44-instrumentation-and-tracing) |
| 7 | In .NET, are you using the **async methods** (`*Async`)? | [3.1](#31-aws-sdk-major-versions) and [6.2](#62-dynamodb) |
| 8 | Is the **retry mode** `standard`? | [4.3](#43-how-the-sdks-are-used) |

### 10.2 Common Snags by Service

| Service | Where people get stuck | What to do |
|---|---|---|
| **S3** | Trying to grant access with an ACL | ACLs are disabled on new buckets. Grant with a **bucket policy and IAM policy** |
| **S3** | Publishing a static site through a public-read bucket | **Amplify Hosting** is recommended first. With an SSE-KMS bucket, **CloudFront with OAC is required** |
| **S3** | Calling `ListBuckets` in one shot | **Paginate.** Non-paginated requests are rejected on large accounts |
| **S3** | Pasting CORS XML into the console | The console accepts **JSON only** |
| **DynamoDB** | Provisioning capacity when creating a table | `BillingMode=PAY_PER_REQUEST` (on-demand) is **the default and the recommendation** |
| **DynamoDB** | Assuming items remain when `LastEvaluatedKey` is present | **Loop until it is empty.** Its presence does not mean matching items remain |
| **DynamoDB** | Using legacy conditional parameters | Use the **expression-based** ones. Mixing them is an error |
| **Lambda** | Assuming an async payload of 256 KB | It is **1 MB** |
| **Lambda** | Relying on the runtime's bundled SDK | **Include it explicitly** in the deployment package or a layer |
| **Lambda** | Using a DLQ for async failure handling | An **on-failure destination** supports more targets and includes response details |
| **Lambda** | Passing raw JSON to `invoke --payload` | CLI v2 needs `--cli-binary-format raw-in-base64-out` |
| **API Gateway** | Starting with mapping templates | Evaluate **proxy integration → parameter mapping → mapping template** in that order |
| **API Gateway** | Using API keys for access control | Access control is **IAM, Lambda authorizers, and Cognito.** API keys are for client identification |
| **API Gateway** | Using usage plan quotas for cost control | They are best-effort. Use **AWS Budgets** for cost and **AWS WAF** for blocking |
| **API Gateway** | Turning on Data tracing in production | Sensitive data gets logged. **Only temporarily, while troubleshooting** |
| **Cognito** | Using the implicit grant | **Authorization code grant with PKCE** |
| **Cognito** | Using the basic (classic) flow | The **enhanced flow** (`GetId` → `GetCredentialsForIdentity`) |
| **Step Functions** | Using `Iterator` and `Parameters` | `ItemProcessor` and `ItemSelector` |
| **Step Functions** | Using JSONPath in a new state machine | **JSONata** is recommended |
| **SAM** | Running `sam package` separately | `sam deploy` does it implicitly. For automatic bucket creation, `--resolve-s3` |
| **SAM** | A broad managed policy on a function | Scope it to the target resource with a **policy template** or a **connector** |
| **X-Ray** | Looking for the service map in the X-Ray console | **CloudWatch console → X-Ray traces → Trace Map** |
| **X-Ray** | No Lambda traces appearing | Set `Tracing` to **`Active`**. The default is `PassThrough` and it does not send automatically |

### 10.3 Values You Must Check Yourself

The figures in this document that **change over time.** Look at the original before adopting them.

| Item | Original |
|---|---|
| SDK major version lifecycle | [AWS SDKs and Tools version lifecycle](https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html) |
| Lambda runtime support and deprecation schedule | [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) |
| AWS CLI v1 phase | [AWS CLI v1 maintenance mode announcement](https://aws.amazon.com/blogs/developer/cli-v1-maintenance-mode-announcement/) |
| X-Ray SDK and daemon timeline | [X-Ray SDK and Daemon Support timeline](https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-daemon-timeline.html) |
| Certification lineup and exam revision schedule | [AWS Certification](https://aws.amazon.com/certification/) |

**The documentation states that the dates in the runtime table are for planning purposes and are
subject to change.** Do not build a long-term plan on the dates written here.

> — Source: [Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html)

> — Source: [AWS SDKs and Tools version lifecycle](https://docs.aws.amazon.com/sdkref/latest/guide/version-support-matrix.html)

---

## 11. Index by Module

The **courseware location and the sourcing** for each item are in that module's
`Changes from the Courseware` chapter. This document regroups them by topic, so go back to the module
for the detail.

| Module | Main items covered here |
|---|---|
| **M01** Course Overview | The X-Ray console, four Polly voice engines, three Lambda primitives, classroom course paths, AWS Builder Labs |
| **M02** Building a Web Application | The X-Ray console, CloudWatch's observability scope, Cognito managed login and feature plans, the recommended S3 frontend hosting path, the DynamoDB capacity mode, Lambda primitives |
| **M03** Development Environment | SDK major versions, `nodejs12.x`, AWS CLI v1, Cloud9, boto3 resources, Amazon Q Developer IDE plugins, long-term access keys, the SigV4 5-minute window |
| **M04** Permissions | Cloud9, the Eclipse toolkit, Java 1.x, long-term access keys, root access keys, retry legacy mode, `PowerUserAccess` v12, JVM TTL of 5 seconds, many documentation paths |
| **M05** Getting Started with Storage | Java 1.x, boto3 resources, path-style requests, `GetBucketLocation`, signature version 2, the .NET encryption namespace |
| **M06** Storage Application | Java 1.x, S3 Object Lambda, boto3 resources, the `list_objects` paginator, RRS, the multipart limit, public ACLs, .NET synchronous methods, CORS JSON, presigned URL SigV4, 11 batch operations |
| **M07** Getting Started with Databases | Java 1.x DynamoDB namespaces, boto3 resources, Timestream for LiveAnalytics, three ElastiCache engines, the database service taxonomy, two NoSQL Workbench tools, documentation paths |
| **M08** Database Application | Java 1.x Document API, boto3 resources, `CreateTableResult`, 27 throughput decreases, capacity mode switching, DAX write operations, .NET synchronous methods |
| **M09** Compute | `python3.8`, `.NET Core`, `go1.x`, the 30-minute function timeout, DLQ, the runtime's bundled SDK, the 1 MB async payload, concurrency scaling rate, code storage location, `--cli-binary-format`, documentation paths |
| **M10** API Gateway | Mapping template ordering, OpenAPI, four throttling tiers, console paths |
| **M11** Microservices | Step Functions Local status, `Iterator` and `Parameters`, JSONata and variables |
| **M12** Granting Access | The implicit grant, the basic (classic) flow, threat protection, Cognito managed login and feature plans |
| **M13** Deploying | `python3.8` and `python3.9`, `sam package` |
| **M14** Observing | X-Ray SDK and daemon maintenance mode, the X-Ray console, service map to trace map, Application Signals, Transaction Search, log classes, Lambda advanced logging |
| **M15** Course Wrap-up | Machine Learning – Specialty ended, Skill Builder scale, DVA-C03, microcredentials, many documentation paths |

### When You Come Back to This Document

- **Right after the class**: read only the eight priorities in
  [Section 2.2](#22-where-to-look-first).
- **When stuck in a lab**: find your service in
  [Section 10.2](#102-common-snags-by-service).
- **When writing production code**: work through
  [Section 10.1](#101-pre-start-checklist) in order.
- **When something in the courseware looks doubtful**: find the module in
  [Chapter 11](#11-index-by-module) and go to its `Changes from the Courseware` chapter.

The verification date is **December 22, 2026**. For the figures here that concern lifecycles and
schedules, re-check the originals in [Section 10.3](#103-values-you-must-check-yourself).
