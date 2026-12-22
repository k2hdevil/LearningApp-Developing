# Module 15: Course Wrap-up

## Developing on AWS

---

## Contents

1. [Course Objectives](#1-course-objectives)
2. [What This Course Covered](#2-what-this-course-covered)
3. [Additional Resources](#3-additional-resources)
4. [AWS Skill Builder](#4-aws-skill-builder)
5. [AWS Certification](#5-aws-certification)
6. [The Certification That Matches This Course](#6-the-certification-that-matches-this-course)
7. [The Four Exam Prep Steps](#7-the-four-exam-prep-steps)
8. [Registering and Sitting the Exam](#8-registering-and-sitting-the-exam)
9. [Changes from the Courseware](#9-changes-from-the-courseware)

> **Notation**
>
> - 🆕 Material the class did not cover, added after verifying it against official AWS documentation.
> - 🔄 Material that has changed since the class and has been corrected here. See [Chapter 9](#9-changes-from-the-courseware) for what changed and how.
> - Verified on: December 22, 2026. Training and certification programs change more often than technical documentation. **Before registering for an exam, always re-check the schedule at the linked original.**
> - This module is not technical content but a **guide to the training program**. That is why most of its sourcing lives on `aws.amazon.com` rather than `docs.aws.amazon.com`. This project only cites domains AWS operates directly.
> - **The most important fact goes first.** The certification exam that matches this course, **AWS Certified Developer – Associate, has been revised to DVA-C03.** The exam guide gives **November 30, 2026** as the last day to take DVA-C02 and **December 1, 2026** as the date DVA-C03 comes into use. However, the certification listing page we read the same day still placed Developer – Associate under "Coming soon", so check which exam code is currently offered before you sit the exam ([Section 6.3](#63-the-exam-revision-schedule)).
> - Several URLs related to this course now redirect or have moved. Which one went where is tabulated in [Section 9.2](#92-changed-urls-and-names).

---

## 1. Course Objectives

### What You Learned in This Course

The three objectives of this course.

- Configure IAM permissions to support a development environment
- Design, diagram, build, and deploy cloud-native applications using AWS SDKs
- Monitor and maintain applications using AWS resources

The module-by-module table is in [Chapter 2](#2-what-this-course-covered).

---

## 2. What This Course Covered

This unfolds the course's three objectives at module granularity. The detail for each module
is in that module's document on this site.

### Fundamentals and Environment (Modules 1–3)

| Module | What you can now do |
|---|---|
| 1. Course Overview | Understand the scope of the course and the structure of the lab application |
| 2. Building a Web Application on AWS | Explain the components of a cloud-native application and the request flow |
| 3. Getting Started with Development on AWS | Install the SDKs and developer tools and set up credentials safely |

### Permissions (Module 4)

| Module | What you can now do |
|---|---|
| 4. Getting Started with Permissions | Read and write IAM policies and roles, and configure a development environment with least privilege |

This maps to course objective 1 (configure IAM permissions to support a development environment).

### Storage and Databases (Modules 5–8)

| Module | What you can now do |
|---|---|
| 5. Getting Started with Storage | Work with the Amazon S3 bucket and object model and its basic operations |
| 6. Processing Your Storage Operations | Use the SDK against S3 and apply presigned URLs, encryption, and lifecycle rules |
| 7. Getting Started with Databases | Work with Amazon DynamoDB key design and its basic operations |
| 8. Processing Your Database Operations | Use the SDK against DynamoDB and apply queries, scans, indexes, and transactions |

### Compute and APIs (Modules 9–11)

| Module | What you can now do |
|---|---|
| 9. Processing Your Application Logic | Create AWS Lambda functions and handle events, permissions, and configuration |
| 10. Managing the APIs | Create a REST API, wire it to Lambda, and manage stages |
| 11. Building a Modern Application | Separate services and reduce coupling with asynchronous, event-driven patterns |

### Access, Deployment, and Observability (Modules 12–14)

| Module | What you can now do |
|---|---|
| 12. Granting Access to Your Application Users | Configure authentication and authorization with Amazon Cognito and validate tokens |
| 13. Deploying Your Application | Write AWS SAM templates and apply build, deploy, and deployment strategies |
| 14. Observing Your Application | Collect metrics, logs, and traces with CloudWatch and X-Ray and find problems |

Module 13 maps to the "deploy" part of objective 2, and module 14 to objective 3 (monitor and
maintain).

---

## 3. Additional Resources

### To Read

| Resource | Link |
|---|---|
| Serverless Architectures with AWS Lambda (whitepaper, November 2017 edition, archived by AWS) | [PDF](https://d1.awsstatic.com/whitepapers/serverless-architectures-with-aws-lambda.pdf) |
| How AWS Pricing Works (whitepaper) 🔄 | [Document](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/) |
| Back to Basics (video series) | [Page](https://aws.amazon.com/architecture/back-to-basics/) |
| AWS Support | [Page](https://aws.amazon.com/premiumsupport/) |
| AWS Ramp-Up Guides | [Page](https://aws.amazon.com/training/ramp-up-guides/) |
| Tech Talks 🔄 | [Page](https://aws.amazon.com/events/online-tech-talks/) |

The pricing whitepaper's older URL ends in `welcome.html`, which now redirects to the
directory path. Tech Talks now lives at the parent path rather than `/on-demand`
([Section 9.2](#92-changed-urls-and-names)).

> — Source: [How AWS Pricing Works](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/)

> — Source: [Back to Basics](https://aws.amazon.com/architecture/back-to-basics/)

### Next Steps (Follow-on Courses)

Four follow-on courses after this one. The `aws.amazon.com` paths of the two classroom courses
redirect to AWS Skill Builder ([Section 9.4](#94-what-this-material-adds)).

| Course | Format | Current path |
|---|---|---|
| Advanced Developing on AWS | Classroom | [aws.amazon.com/training/classroom/advanced-developing-on-aws](https://aws.amazon.com/training/classroom/advanced-developing-on-aws/) |
| Developing Serverless Solutions on AWS | Classroom | [aws.amazon.com/training/classroom/developing-serverless-solutions-on-aws](https://aws.amazon.com/training/classroom/developing-serverless-solutions-on-aws/) |
| Getting Started with DevOps on AWS | Digital | `www.aws.training/Details/eLearning?id=66768` responds. We could not confirm an `aws.amazon.com` path |
| AWS Cloud Development Kit Primer | Digital | `www.aws.training/Details/Curriculum?id=64511` responds. We could not confirm an `aws.amazon.com` path |

The `www.aws.training/SessionSearch?...` URLs for the two classroom courses also responded on
December 22, 2026. This project cites only the AWS-owned domains on its sourcing allowlist, so it
lists the `aws.amazon.com` paths and shows the `www.aws.training` paths as code only. We could not
confirm the `aws.amazon.com` location of the two digital courses, so we recommend searching by
course name on [AWS Skill Builder](https://aws.amazon.com/training/digital/).

> — Source: [AWS Classroom Training](https://aws.amazon.com/training/classroom/advanced-developing-on-aws/)

### An Advanced Generative AI Development Course 🆕

There is an instructor-led course that goes deeper into generative AI development skills.

| Course | Content |
|---|---|
| Advanced Generative AI Development on AWS | Foundation model implementation, retrieval augmentation with Amazon Bedrock Knowledge Bases, agentic AI development with Bedrock AgentCore, and enterprise integration patterns. **Three-day hands-on format** |

The AWS blog presents this course as a way to fill technical gaps for the role that the
`AWS Certified Generative AI Developer – Professional` certification targets (production-ready
solutions) ([Section 5.4](#54-ai-and-data-certifications)).

> — Source: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

---

## 4. AWS Skill Builder

### 4.1 What It Is

AWS's online learning center. Its scale is as follows.

| Item | Value |
|---|---|
| Free self-paced digital courses | **Over 900** |
| Free learning resources overall | **Over 1,000** |

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 4.2 Three Ways to Learn 🆕

Skill Builder offers three ways to learn.

| Mode | Content | Availability |
|---|---|---|
| Digital Courses (self-paced) | Over 900 free self-paced courses covering every AWS service and skill level, with knowledge assessments | Free |
| Digital Classroom (self-paced) | Instructor-delivered videos, hands-on labs, comprehension checks, and course assessments for focused topic areas | **Individual Annual or Team subscription** |
| AWS Classroom Training (live) | AWS-accredited instructors teaching through presentations, discussions, and hands-on labs. Ask questions, work through solutions in real time, and get personalized feedback | In person or virtual, public or private sessions |

To access the full suite of immersive learning experiences you have to upgrade to a **Skill
Builder Individual or Team subscription**.

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 4.3 Hands-on Practice and Showing Achievements 🆕

| Feature | Content |
|---|---|
| Practice environments | Practice in hands-on labs and immersive environments that mirror actual AWS scenarios |
| Skills Profile | Display your certifications, badges, and hands-on accomplishments in one professional profile. Amplify it on LinkedIn |

The page for **AWS Builder Labs** now redirects to
`aws.amazon.com/training/digital/immersive-learning/`
([Section 9.2](#92-changed-urls-and-names)).

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

> — Source: [Immersive learning](https://aws.amazon.com/training/digital/immersive-learning/)

---

## 5. AWS Certification

### 5.1 The Four Levels

The four levels described on the AWS Certification listing page.

| Level | Nature | Experience guidance |
|---|---|---|
| Foundational | Validates AWS Cloud and AI fundamental knowledge and core concepts | **No prior experience is needed** |
| Associate | Validates core AWS skills | Prior cloud or IT experience is recommended |
| Professional | Covers advanced AWS architecture and solutions | The page says 2 or more years of AWS experience is required |
| Specialty | Demonstrates expertise in specific AWS technologies and services | Varies by certification. For example, Advanced Networking recommends five or more years of networking experience |

The same page also lists a Business certifications category separate from these four levels and
announces the AWS Certified AI Business Strategist beta exam under it. It describes that category as needing no technical experience.

Recommended experience for individual certifications, per each certification page. Developer – Associate is in [Section 6.1](#61-aws-certified-developer-associate).

| Certification | Verified recommended experience |
|---|---|
| AWS Certified Cloud Practitioner (Foundational) | Assumes **up to 6 months** of exposure to the AWS Cloud, **but this is not required**. Aimed at newcomers who may not have an IT background and at line-of-business roles such as sales, marketing, product, and project management |
| AWS Certified DevOps Engineer – Professional | **2 or more years** of provisioning, operating, and managing AWS environments. Software development lifecycle and programming or scripting experience are also recommended |

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

> — Source: [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/)

> — Source: [AWS Certified DevOps Engineer – Professional](https://aws.amazon.com/certification/certified-devops-engineer-professional/)

> — Source: [AWS Certified Advanced Networking – Specialty](https://aws.amazon.com/certification/certified-advanced-networking-specialty/)

### 5.2 How to Determine an Exam's Scope

Check an exam's scope in that exam's **exam guide**. Certification pages state recommended
experience "per the exam guide", and the AWS blog says the full task statements for a revised exam are published in the exam guide. The summaries on this site do not replace the exam's scope.

Exams and the certification lineup do change in practice
([Section 5.3](#53-retired-certifications),
[Section 5.4](#54-ai-and-data-certifications),
[Section 6.3](#63-the-exam-revision-schedule)).

> — Source: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

> — Source: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

### 5.3 Retired Certifications 🔄

Certifications that have been retired or are announced to retire.

| Certification | Last day to take it | AWS guidance |
|---|---|---|
| AWS Certified Data Analytics – Specialty | April 8, 2024 | The same notice cites the launch of AWS Certified Data Engineer – Associate as an example of the same direction |
| AWS Certified Database – Specialty | April 29, 2024 | — |
| AWS Certified: SAP on AWS – Specialty | April 29, 2024 | — |
| AWS Certified Machine Learning – Specialty | **March 31, 2026** | Points to AI Practitioner, Machine Learning Engineer – Associate, Data Engineer – Associate, and Generative AI Developer – Professional |
| AWS Certified Advanced Networking – Specialty | **Retires December 31, 2026** (as labeled on the certification listing page) | — |

The reason the 2024 retirement notice gave is **reducing the number of specialty certifications and
enhancing the offerings at the foundational, associate, and professional levels.** For Advanced Networking we confirmed only the label on the listing page, and the individual certification page has no retirement notice ([Section 9.5](#95-items-we-could-not-verify)).

Three things you have to know.

- **A certification you already earned stays.** For the three certifications retired in 2024 and for Machine Learning – Specialty, it remains active for three years from the date you earned it and you can still display your Credly digital badge.
- **You cannot recertify after the last day.** The exam is no longer offered. Machine Learning – Specialty could be recertified by retaking the exam through March 31, 2026.
- **The exam prep materials for the three certifications retired in 2024 retired too.**

> — Source: [AWS Certification retirements and launches](https://aws.amazon.com/blogs/training-and-certification/aws-certification-retirements-and-launches/)

> — Source: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

> — Source: [AWS Certified Machine Learning – Specialty](https://aws.amazon.com/certification/certified-machine-learning-specialty/)

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

### 5.4 AI and Data Certifications 🆕

The certifications that the Machine Learning – Specialty retirement notice points to, and the one aimed at developers.

| Certification | Level | Content |
|---|---|---|
| AWS Certified Data Engineer – Associate | Associate | Available to schedule and take from March 12, 2024. Validates skills and knowledge in core data-related AWS services |
| AWS Certified AI Practitioner | Foundational | Shows foundational knowledge of AI, ML, and generative AI concepts |
| AWS Certified Machine Learning Engineer – Associate | Associate | Validates technical ability in implementing and operationalizing ML workloads in production. **Being revised to MLA-C02.** English beta registration opened on September 1, 2026, and GA delivery is scheduled to begin on January 14, 2027. The blog says MLA-C01 stays available in Korean until then |
| AWS Certified Generative AI Developer – Professional | Professional | Validates a developer's ability to integrate foundation models into applications and business workflows |

Exam information for **AWS Certified Generative AI Developer – Professional**.

| Item | Value |
|---|---|
| Category | Professional |
| Exam duration | 180 minutes |
| Format | 75 questions, multiple choice or multiple response |
| Cost | 300 USD |
| Testing options | Pearson VUE testing center or online proctored exam |
| Languages offered | English, Japanese, **Korean**, Simplified Chinese |

Recommended experience is 2 or more years building production-grade applications on AWS or with
open-source technologies, general AI/ML or data engineering experience, and 1 year of hands-on
experience implementing generative AI solutions. The AWS blog, edited on March 17, 2026, says registration for the standard version is open and the last day for the beta version was March 31, 2026.

> — Source: [AWS Certified Generative AI Developer – Professional](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/)

> — Source: [AWS Certified Machine Learning – Specialty](https://aws.amazon.com/certification/certified-machine-learning-specialty/)

> — Source: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

> — Source: [AWS Certification retirements and launches](https://aws.amazon.com/blogs/training-and-certification/aws-certification-retirements-and-launches/)

> — Source: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

### 5.5 Microcredentials 🆕

Certifications and microcredentials validate different things.

| Type | What it validates |
|---|---|
| Certification | Broad **technical knowledge and understanding** |
| Microcredential | The ability to **identify, troubleshoot, and implement** AWS solutions in AWS environments |

Microcredentials validate hands-on skills through **real-time assessment in a live AWS
environment**. Topics are serverless, agentic AI, application networking, and incident
response, and the page says more topics are coming. **No AWS Skill Builder subscription is required.**

Earning both validates what you know and what you can do.

The one most relevant to developers is the **AWS Agentic AI Demonstrated** microcredential. In a
provisioned AWS environment it assesses your ability to:

- Implement AI solutions using AWS services
- Identify and troubleshoot issues in real-world scenarios
- Deploy and manage AI workloads in production environments

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

> — Source: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

---

## 6. The Certification That Matches This Course

Knowing only the certification levels does not tell you **which exam to take**. It is the first
question students ask, so this chapter answers it.

### 6.1 AWS Certified Developer – Associate 🆕

This is the certification that matches this course.

| Item | Content |
|---|---|
| Recommended experience | Per the exam guide, **one or more years** of hands-on experience developing and maintaining applications using AWS services |
| Who is it for | An **ideal starting point on the AWS Certification journey** for people in IT or cloud developer job roles |
| If you have no IT experience | Earning AWS Certified Cloud Practitioner first to get foundational knowledge is beneficial |
| What you get | Increased credibility with technical colleagues and customers through an industry-recognized certification, and a strong start toward additional certifications in the Professional and Specialty categories |

**Certifications others have earned as a next step.**

| Certification | Which role it leads toward |
|---|---|
| AWS Certified SysOps Administrator – Associate (AWS Certified CloudOps Engineer – Associate from the SOA-C03 exam) | Cloud DevOps engineer, software development engineer |
| AWS Certified DevOps Engineer – Professional | The same direction. The recertification effect is in [Section 6.2](#62-validity-and-recertification) |
| AWS Certified Data Engineer – Associate | Toward machine learning engineer |

The CloudOps Engineer page says the new name applies only to people who pass the SOA-C03 exam and is not retroactively applied to holders of AWS Certified SysOps Administrator – Associate. The Developer – Associate page still uses the SysOps Administrator name.

> — Source: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

> — Source: [AWS Certified CloudOps Engineer – Associate](https://aws.amazon.com/certification/certified-cloudops-engineer-associate/)

### 6.2 Validity and Recertification 🆕

**The most important thing after you earn it.** Not knowing it means letting it expire.

| Item | Content |
|---|---|
| Validity | **3 years** |
| Renewal option 1 | Pass the latest version of the exam |
| Renewal option 2 | **Earn AWS Certified DevOps Engineer – Professional** and this Associate certification is recertified automatically |

Recertification splits into two forms and **the extension differs.**

| Form | Extension | Measured from |
|---|---|---|
| Renewal | **3 years** | The date you completed the exam |
| Maintenance | **1 year** | The date you completed the maintenance activities |

To use maintenance you need an **active certification within 90 days of expiration** and an
**active AWS Skill Builder subscription** (Monthly, Annual, or Team).

For reference, Cloud Practitioner has one more path. Completing the `AWS Cloud Quest: Recertify
Cloud Practitioner` game-based learning works. You become eligible within 6 months of expiration
and completing it extends validity by 3 years.

> — Source: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

> — Source: [AWS Recertification](https://aws.amazon.com/certification/recertification/)

> — Source: [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/)

### 6.3 The Exam Revision Schedule 🆕

**Exams are revised by code.** The revision schedule for Developer – Associate. The [exam guide](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html) and the AWS Training and Certification blog (September 2026) give the same dates.

| Date | Announced event |
|---|---|
| October 27, 2026 | DVA-C03 **registration opens** (the blog says "all languages") |
| November 30, 2026 | DVA-C02 **last day to take it** |
| December 1, 2026 | DVA-C03 **delivery begins** |

All three dates precede the verification date of this material (December 22, 2026). The exam guide says in the past tense that registration opened, and the comparison page describes DVA-C03 as in use beginning December 1, 2026. The certification listing page on `aws.amazon.com` that we read the same day placed Developer – Associate under "Coming soon", which conflicts with the exam guide ([Section 9.5](#95-items-we-could-not-verify)). Before you register, check which exam code is currently offered on the [AWS Certified Developer – Associate page](https://aws.amazon.com/certification/certified-developer-associate/).

**DVA-C03 exam information.** We verified the number of questions and the passing score in the exam guide, and the rest in the blog. The exam guide does not give the duration, cost, languages, or delivery.

| Item | Value |
|---|---|
| Duration | 130 minutes (blog) |
| Questions | 65 (50 scored, **15 unscored**) (exam guide) |
| Cost | 150 USD (blog) |
| Passing score | **720** out of 1,000. Scores are reported on a scale of 100 to 1,000 (exam guide) |
| Languages | All currently supported languages at launch (blog) |
| Delivery | Pearson VUE (test center or online proctoring) (blog) |

The blog says a credential earned with DVA-C02 remains active through its original expiration date.

> — Source: [AWS Certified Developer - Associate (DVA-C03) exam guide](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html)

> — Source: [Comparison of DVA-C02 and DVA-C03](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-comparison.html)

> — Source: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

### 6.4 What Changes in DVA-C03 🆕

Particularly relevant if you have just finished this course. According to the comparison page of the exam guide, **the four domains are kept, and the domain weights and the name of Domain 3 change.**

| Domain | DVA-C02 weight | DVA-C03 weight |
|---|---|---|
| Development with AWS Services | 32% | 30% |
| Security | 26% | 26% |
| Testing and Deployment (called "Deployment" in DVA-C02) | 24% | 22% |
| Troubleshooting and Optimization | 18% | 22% |

**What is added.**

| Item | Content |
|---|---|
| New Task 2.3 — AI security (5 skills) | Access management for AI services, data privacy controls (VPC endpoints, ensuring inputs and outputs are not used to train AI models), content filtering and prompt injection protection, AI agent interaction security (tool-use authorization, session isolation, human-in-the-loop approval flows), and protecting sensitive content in monitoring logs |
| AI-assisted development (all domains) | Code generation and automated review (Domain 1), test automation and regression testing (Domain 3), CI/CD workflow support including automated deployment approvals (Domain 3), error analysis and troubleshooting suggestions (Domain 4), and performance optimization recommendations (Domain 4) |
| Container management | Building and managing container images with Amazon ECR and deploying containerized applications with Amazon ECS, Amazon EKS, and AWS Fargate |
| New in-scope services | Amazon Bedrock, Amazon Bedrock AgentCore, Kiro, Amazon Data Firehose, AWS PrivateLink, and Amazon Q. The blog writes Amazon Q, and the exam guide's in-scope service list puts Amazon Quick in the same place |

The blog says AI-assisted development is now a core competency and not an optional add-on.

**What is consolidated.** Topics from this course are in here.

| Topic | Consolidation |
|---|---|
| DynamoDB | 4 skills → **1** |
| Security (encryption and sensitive data) | 13 skills across 2 tasks → **7** in 1 task |
| Testing | 11 skills across 2 tasks → **5** in 1 task |
| Observability | 8 → **5** |
| Optimization | 9 → **6** |

**What is out of scope** is stated too: prompt engineering, RAG design, AI model selection,
Amazon SageMaker AI, and AI governance framework design. AI entering the exam does not mean it asks
you to design AI itself.

**DVA-C03 recommended experience.**

- 1 or more years of hands-on experience developing and maintaining applications using AWS services
- Proficiency in at least one high-level programming language
- **Experience using AI-assisted development tools and workflows**
- Understanding of application lifecycle management and CI/CD pipelines

> — Source: [Comparison of DVA-C02 and DVA-C03](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-comparison.html)

> — Source: [In-Scope AWS Services (DVA-C03)](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-in-scope-services.html)

> — Source: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

### 6.5 Exam Fee Discount 🆕

**Once you earn one AWS Certification you get a 50% discount on your next AWS Certification exam.**
You access the discount in your AWS Certification Account.

> — Source: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

---

## 7. The Four Exam Prep Steps

### 7.1 The Four Steps

| Step | Content |
|---|---|
| Step 1 | Learn about the exam and the style of its questions |
| Step 2 | Learn about the exam topics on AWS Skill Builder |
| Step 3 | Study with exam prep materials on AWS Skill Builder |
| Step 4 | Confirm your readiness with the official practice exam |

The detail of each step.

**Step 1 — Get familiar with the exam's focus areas and question style.**

| # | Content |
|---|---|
| 1 | Review the exam guide |
| 2 | Sign up for AWS Skill Builder |
| 3 | Enroll in and work through the AWS Certification Official Practice Question Set |

**Step 2 — Use AWS Skill Builder training.**

| # | Content |
|---|---|
| 1 | Identify where your knowledge of the exam topics falls short |
| 2 | Enroll in the self-paced digital courses you need |
| 3 | Access AWS Builder Lab and apply skills in the AWS Management Console |

**Step 3 — Study with exam prep materials on Skill Builder.**

| # | Content |
|---|---|
| 1 | Skill Builder offers courses across every AWS service and skill level |
| 2 | Prepare with game-based learning in AWS Cloud Quest |

**Step 4 — Confirm your readiness.** Characteristics of the official practice exam.

| Item | Content |
|---|---|
| Difficulty | The same question style and rigor as the certification exam |
| Scoring | Exam-style scoring with a pass or fail result |
| Feedback | Feedback on the answer choices for each question, with recommended resources |

Some materials **require an AWS Skill Builder subscription.**

> — Source: [AWS Certification exam preparation](https://aws.amazon.com/certification/certification-prep/)

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 7.2 The Current Exam Prep Plan 🆕

The Exam Prep Plan on the AWS Certified Generative AI Developer – Professional page also has four steps. Unlike Section 7.1, **the Official Pretest sits in Step 2, and AWS Jam and AWS SimuLearn appear.**

| Step | Current content | Difference from 7.1 |
|---|---|---|
| 1 | Get to know the exam with exam-style questions | The same |
| 2 | Take the **AWS Certification Official Pretest** to identify gaps, then enroll in digital courses for those gaps and practice with **AWS Builder Labs, AWS Cloud Quest, and AWS Jam** | The Pretest and AWS Jam are present |
| 3 | Review the exam scope and each domain's topics, follow instructors walking through exam-style questions and test-taking strategies, and keep practicing with **AWS SimuLearn** | AWS SimuLearn is present |
| 4 | Assess readiness with the **AWS Certification Official Practice Exam** | The same |

The whole Official Exam Prep offering is **question sets, pretests, exam prep courses, Escape Room,
SimuLearn, and practice exams.** We could not confirm whether the Exam Prep Plan of other certifications has the same structure ([Section 9.5](#95-items-we-could-not-verify)).

> — Source: [AWS Certified Generative AI Developer – Professional](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/)

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

---

## 8. Registering and Sitting the Exam

How to register for and sit the exam.

### 8.1 Online Proctored Exams 🆕

| Item | Content |
|---|---|
| What it is | You take the exam from **a private space** such as your home or office, on your own computer |
| How it is proctored | A proctor monitors remotely via a **screen-sharing application and your webcam** |
| When it is available | Most exam appointments are available **24 hours a day, seven days a week** |
| Delivery provider | **Pearson VUE.** Available for all AWS Certification exams |
| Requirement | **Communication with the proctor** is required to complete the appointment |

### 8.2 Proctoring Languages and Hours 🆕

| Language | Hours |
|---|---|
| English | 24/7 |
| Japanese | Monday–Saturday, 9 a.m.–4 p.m. Local Time/JST |
| Spanish (Latin America) | Monday–Friday, 10:00 a.m.–5:45 p.m. EST |
| Mandarin (for customers in Mainland China) | Monday–Friday, 8:00 a.m.–5:00 p.m. Local Time/CST |

**You can read the questions in English even on a localized exam.** Candidates who sign up for a
localized exam can view questions in English during the exam using the toggle feature. If a
translated term is confusing, use it to check the original wording.

> — Source: [Schedule an AWS Certification Exam](https://aws.amazon.com/certification/certification-prep/testing/)

### 8.3 Course Feedback

The procedure for leaving course feedback. It requires signing in, so we could not confirm that the procedure is still the same ([Section 9.5](#95-items-we-could-not-verify)).

| Step | Content |
|---|---|
| 1 | Sign in at `https://www.aws.training` |
| 2 | Choose My Account, then Transcript |
| 3 | Choose the Archived tab |
| 4 | Select the course you completed and choose Evaluate |

This procedure applies to courses delivered by AWS internal and freelance instructors, and AWS
Training Partners replace it with information appropriate to their own learning management system.
**So your feedback path depends on where you took this course.** If you took it through a training
partner, follow that partner's instructions.

---

## 9. Changes from the Courseware

Because this module is a guide to the training program rather than technical content, most of the
changes are **URLs and program structure**. There are 9 items in total: 3 courseware errors, 5
changes, 0 discouraged items, and 1 end-of-delivery item.

### 9.1 Items Where the Courseware Differs from Fact

There are no courseware errors confirmed against external documentation. The three items below are
places where the courseware contradicts itself. They are not disagreements with external
documentation, so they carry no 🆕 or 🔄 marker, and they were checked again against the extracted text of the original deck on December 22, 2026.

| Where it conflicts | Content | How this document handles it |
|---|---|---|
| Course name | Step 4 of the course feedback procedure says "select the completed **Architecting on AWS** course". This course is Developing on AWS. It looks like it was carried over from another course's material | Dropped the course name and kept the procedure ([Section 8.3](#83-course-feedback)) |
| Duplicated sentence | The original note repeats "Exams are updated frequently …" **twice**, joined by "however" | Did not include the sentence ([Section 9.5](#95-items-we-could-not-verify)) |
| Duplicated caution | The original note states the subscription requirement **twice** with different wording | Included it once ([Section 7.1](#71-the-four-steps)) |

### 9.2 Changed URLs and Names

Several of the courseware's URLs have moved. They still resolve because they redirect, but they are
easy to mistype when copying from printed material. We opened all four addresses again on December 22, 2026 and confirmed where they arrive.

| Target | Courseware URL | Current location |
|---|---|---|
| Exam list page | `aws.amazon.com/certification/exams` | `aws.amazon.com/certification/` (there is no separate list page) |
| AWS Builder Labs | `aws.amazon.com/training/digital/aws-builder-labs` | `aws.amazon.com/training/digital/immersive-learning/` |
| Tech Talks | `aws.amazon.com/events/online-tech-talks/on-demand` | `aws.amazon.com/events/online-tech-talks/` |
| Pricing whitepaper | `docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/welcome.html` | The same path as a directory (without `welcome.html`) |

> — Source: [AWS Certification](https://aws.amazon.com/certification/)

> — Source: [Immersive learning](https://aws.amazon.com/training/digital/immersive-learning/)

> — Source: [Online Tech Talks](https://aws.amazon.com/events/online-tech-talks/)

> — Source: [How AWS Pricing Works](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/)

An item where a figure changed.

| Item | Courseware | Verified current content |
|---|---|---|
| Number of Skill Builder digital courses | Slide body: "about 600 digital courses" | **Over 900** free self-paced digital courses, and **over 1,000** free learning resources across the online learning center ([Section 4.1](#41-what-it-is)) |

> — Source: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 9.3 Discouraged and End-of-Delivery Items

| Item | Status | Replacement | Source |
|---|---|---|---|
| AWS Certified Machine Learning – Specialty | **No longer delivered** — last day March 31, 2026 | AI Practitioner, Machine Learning Engineer – Associate, Data Engineer – Associate, Generative AI Developer – Professional | [AWS expands AI certification portfolio](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/) |

A point about retired certifications, again. **A certification you hold stays valid for three years
from the date you earned it and the Credly badge still displays. But you cannot recertify after the last day** ([Section 5.3](#53-retired-certifications)).

### 9.4 What This Material Adds

| Item | Content | Where in this document |
|---|---|---|
| Which certification matches this course | Recommended experience and next certifications for Developer – Associate. The courseware has no exam codes or revision schedules | [Section 6.1](#61-aws-certified-developer-associate) |
| Certification validity and recertification | 3-year validity and two recertification forms (renewal 3 years / maintenance 1 year) | [Section 6.2](#62-validity-and-recertification) |
| The DVA-C03 revision schedule, exam information, and what changes | The schedule, exam information, and domain changes in the exam guide and the September 2026 blog | [Section 6.3](#63-the-exam-revision-schedule) and [Section 6.4](#64-what-changes-in-dva-c03) |
| The 50% discount on your next exam after earning one certification | FAQ on the Developer – Associate page | [Section 6.5](#65-exam-fee-discount) |
| Microcredentials and AWS Agentic AI Demonstrated | Assessment in a live AWS environment | [Section 5.5](#55-microcredentials) |
| AI and data certifications | Data Engineer – Associate (available from March 12, 2024), AI Practitioner, Machine Learning Engineer – Associate (MLA-C02 revision), Generative AI Developer – Professional | [Section 5.4](#54-ai-and-data-certifications) |
| The three specialty certifications retired in 2024 and Advanced Networking's announced retirement | Data Analytics, Database, SAP on AWS, and Advanced Networking, which the listing page labels as retiring December 31, 2026 | [Section 5.3](#53-retired-certifications) |
| CloudOps Engineer – Associate name | SysOps Administrator – Associate takes this name from SOA-C03. The page gives no date for the change | [Section 6.1](#61-aws-certified-developer-associate) |
| Security – Specialty revision | Revised to SCS-C03. Dedicated coverage of generative AI and ML security, with Detection and Incident Response restructured into distinct sections. SCS-C02's deadline was December 1, 2025 | No body section. [AWS expands AI certification portfolio](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/) |
| Three ways to learn on Skill Builder | Digital Courses, Digital Classroom, AWS Classroom Training. The courseware presents two branches: free digital training and classroom training | [Section 4.2](#42-three-ways-to-learn) |
| Exam prep tools | Official Pretest, AWS Jam, AWS SimuLearn, Escape Room. Not in the courseware's tool list | [Section 7.2](#72-the-current-exam-prep-plan) |
| Paths of the two follow-on classroom courses | `aws.amazon.com/training/classroom/<course>/` redirects to Skill Builder. The courseware's `www.aws.training/SessionSearch` addresses also responded on December 22, 2026 | [Chapter 3](#3-additional-resources) |
| Skills Profile | Collects certifications, badges, and hands-on accomplishments in one profile | [Section 4.3](#43-hands-on-practice-and-showing-achievements) |
| The Advanced Generative AI Development on AWS course | A three-day hands-on classroom course | [Chapter 3](#3-additional-resources) |
| The actual conditions of online proctoring and the language hours | Remote proctoring through Pearson VUE | [Section 8.1](#81-online-proctored-exams) and [Section 8.2](#82-proctoring-languages-and-hours) |
| The toggle that shows questions in English on a localized exam | A toggle during the exam | [Section 8.2](#82-proctoring-languages-and-hours) |
| Title of the level overview slide | The title field is empty and a text box holds only "AWS Certification levels". This material titles Section 5.1 "The Four Levels" | [Section 5.1](#51-the-four-levels) |
| A map of this course's 14 modules | What you can do after each module | [Chapter 2](#2-what-this-course-covered) |

### 9.5 Items We Could Not Verify

| Item | Why we could not verify it |
|---|---|
| Whether the three course objectives match the objectives on the current course description page | The Developing on AWS course page redirects to Skill Builder, which is not in this project's sourcing allowlist, so we cannot cite the objective wording. We relayed the courseware wording |
| The current location of Getting Started with DevOps on AWS and AWS Cloud Development Kit Primer | The `www.aws.training` paths the courseware gives still responded on December 22, 2026 but are outside the allowlist, and we could not confirm the corresponding `aws.amazon.com` paths. We recommend searching by course name on Skill Builder ([Chapter 3](#3-additional-resources)) |
| Whether the second `www.aws.training` address in the follow-on course list (`courseId=53785`) is Developing Serverless Solutions on AWS | The note gives no course name, so we judged it by the order of the body list. We did confirm that the `aws.amazon.com/training/classroom/developing-serverless-solutions-on-aws/` path exists |
| The moves of `explore.skillbuilder.aws/learn` and `workshops.aws` | On December 22, 2026 they moved to `skillbuilder.aws` and a workshops path on AWS Builder Center respectively, but the destination domains are not on the sourcing allowlist, so we did not record them as sources. The AWS-owned entry point is `aws.amazon.com/training/digital/` |
| The **full** list of AWS Certifications currently offered | The Professional category on the certification listing page (`aws.amazon.com`) loads dynamically and we could not read it. We did read the [exam guide list](https://docs.aws.amazon.com/aws-certification/latest/examguides/aws-certification-exam-guides.html), which has guides for 1 Business, 2 Foundational, 5 Associate, 3 Professional, and 2 Specialty exams. That list covers exams that have a guide, so we could not confirm that it matches the full list of certifications on offer, and the body has no full table. The body covers only what we confirmed from individual certification pages and the AWS Training and Certification blog ([Section 5.3](#53-retired-certifications) and [Section 5.4](#54-ai-and-data-certifications)) |
| The price of AWS Classroom Training | We found no page that states the price, either on the Skill Builder page or the AWS Classroom Training page, so the "Availability" column in Section 4.2 gives only what the pages say ([Section 4.2](#42-three-ways-to-learn)) |
| That the Serverless Architectures with AWS Lambda whitepaper is archived | On December 22, 2026 we saw on the PDF cover that it is the November 2017 edition and carries the notice "This paper has been archived". We confirmed the archived label on the PDF cover, but none of the sourcing methods (`mcp`, `web_fetch`, `link_check`) covers reading a PDF cover, so we did not list it as a change from the courseware and only marked it in the reading table ([Chapter 3](#3-additional-resources)) |
| The retirement date of Advanced Networking – Specialty | We confirmed only the label on the certification listing page ("retires December 31, 2026"), and the individual certification page has no retirement notice ([Section 5.3](#53-retired-certifications)) |
| Whether the exam prep materials for Machine Learning – Specialty retired | We confirmed the prep materials for the three certifications retired in 2024 from their retirement notice, but found no notice for this certification |
| The current DVA-C03 exam overview (duration, cost, languages, delivery) and the "Coming soon" label on the certification listing page | We confirmed the schedule, the number of questions, and the passing score in the exam guide, but the guide does not give the duration, cost, languages, or delivery, so we included only the values the blog announced. The individual certification page did not contain an exam overview table, and the certification listing page placed Developer – Associate under "Coming soon", which conflicts with the exam guide. We could not confirm which is more current ([Section 6.3](#63-the-exam-revision-schedule)) |
| The conditions for sitting the exam at a test center | The documentation we verified describes online proctoring. We could not confirm the test center conditions ([Section 8.1](#81-online-proctored-exams)) |
| The statement that AWS does not publish a list of every service covered, and the "exams are updated frequently" wording | We did not find the same wording on the certification pages and blogs we read this time, so we left it out ([Section 5.2](#52-how-to-determine-an-exams-scope)) |
| That the official practice exam has the same number of questions as the real exam, its three ways to sit it, how the practice set questions are produced, and the number of self-paced labs in Builder Lab | We could not confirm these on the exam preparation page and the Skill Builder page we read, so we removed them from [Section 7.1](#71-the-four-steps) |
| Whether the Exam Prep Plan of other certifications has the same structure as Section 7.2 | We read only the Generative AI Developer – Professional page ([Section 7.2](#72-the-current-exam-prep-plan)) |
| The detailed makeup of AWS Jam, AWS SimuLearn, and Escape Room individually | We confirmed their names and roles in the Exam Prep Plan description but not the detail of each tool ([Section 7.2](#72-the-current-exam-prep-plan)) |
| Whether the course feedback procedure (Section 8.3) is still the same | `www.aws.training` responds, but we cannot see the screens after sign-in |

---

Well done.
