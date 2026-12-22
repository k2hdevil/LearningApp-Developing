# 모듈 15: 과정 마무리

## Developing on AWS (한국어)

---

## 목차

1. [과정 목표](#1-과정-목표)
2. [이 과정이 다룬 것](#2-이-과정이-다룬-것)
3. [추가 리소스](#3-추가-리소스)
4. [AWS Skill Builder](#4-aws-skill-builder)
5. [AWS Certification](#5-aws-certification)
6. [이 과정과 직결되는 자격증](#6-이-과정과-직결되는-자격증)
7. [시험 준비 4단계](#7-시험-준비-4단계)
8. [시험 등록과 응시](#8-시험-등록과-응시)
9. [교재 대비 변경 사항](#9-교재-대비-변경-사항)

> **표기 설명**
>
> - 🆕 강의에서 다루지 않은 내용. AWS 공식 문서로 확인해 더한 항목입니다.
> - 🔄 강의 당시와 달라져 교정한 항목입니다. 무엇이 어떻게 달라졌는지는 [9장](#9-교재-대비-변경-사항)에 모아 두었습니다.
> - 검증일: 2026년 12월 22일. 교육·자격증 프로그램은 기술 문서보다 자주 바뀝니다. **시험 등록 전에는 반드시 링크된 원문에서 일정을 다시 확인하세요.**
> - 이 모듈은 기술 내용이 아니라 **교육 프로그램 안내**입니다. 그래서 근거가 대부분 `docs.aws.amazon.com` 이 아니라 `aws.amazon.com` 에 있습니다. 이 프로젝트는 AWS 가 직접 운영하는 도메인만 근거로 씁니다.
> - **가장 중요한 사실 하나를 앞에 둡니다.** 이 과정에 대응하는 자격증 시험 **AWS Certified Developer – Associate 는 DVA-C03 으로 개정되었습니다.** 시험 가이드는 DVA-C02 마지막 응시일을 **2026년 11월 30일**, DVA-C03 사용 시작일을 **2026년 12월 1일**로 적습니다. 다만 같은 날 조회한 자격증 목록 페이지는 Developer – Associate 를 "곧 제공(Coming soon)" 항목에 두고 있어, 응시 전에 현재 제공되는 시험 코드를 확인해야 합니다([6.3절](#63-시험-개정-일정)).
> - 이 과정과 관련된 URL 여러 개가 리디렉션되거나 옮겨졌습니다. 어느 것이 어디로 갔는지는 [9.2절](#92-변경된-url-과-이름)에 표로 정리했습니다.

---

## 1. 과정 목표

### 이 과정에서 배운 것

이 과정의 세 가지 목표입니다.

- 개발 환경을 지원하도록 IAM 권한 구성
- AWS SDK를 사용한 클라우드 네이티브 애플리케이션 설계, 다이어그램, 구축, 배포
- AWS 리소스를 사용하여 애플리케이션 모니터링 및 유지 관리

모듈별로 펼친 표는 [2장](#2-이-과정이-다룬-것)에 있습니다.

---

## 2. 이 과정이 다룬 것

과정의 세 목표를 모듈 단위로 펼친 것입니다. 각 모듈의 상세는 이 사이트의 해당 모듈 문서에
있습니다.

### 기초와 환경 (모듈 1~3)

| 모듈 | 무엇을 할 수 있게 되었나 |
|---|---|
| 1. 과정 개요 | 이 과정이 다루는 범위와 실습 애플리케이션 구조를 파악합니다 |
| 2. AWS에 웹 애플리케이션 구축 | 클라우드 네이티브 애플리케이션의 구성 요소와 요청 흐름을 설명합니다 |
| 3. AWS에서 개발 시작하기 | SDK와 개발 도구를 설치하고 자격 증명을 안전하게 설정합니다 |

### 권한 (모듈 4)

| 모듈 | 무엇을 할 수 있게 되었나 |
|---|---|
| 4. 권한 부여 시작하기 | IAM 정책·역할을 읽고 쓰며, 최소 권한으로 개발 환경을 구성합니다 |

이것이 과정 목표 1번(개발 환경을 지원하도록 IAM 권한 구성)에 대응합니다.

### 스토리지와 데이터베이스 (모듈 5~8)

| 모듈 | 무엇을 할 수 있게 되었나 |
|---|---|
| 5. 스토리지 시작하기 | Amazon S3의 버킷·객체 모델과 기본 작업을 다룹니다 |
| 6. 스토리지 작업 처리 | SDK로 S3를 다루고 사전 서명 URL·암호화·수명 주기를 적용합니다 |
| 7. 데이터베이스 시작하기 | Amazon DynamoDB의 키 설계와 기본 작업을 다룹니다 |
| 8. 데이터베이스 작업 처리 | SDK로 DynamoDB를 다루고 쿼리·스캔·인덱스·트랜잭션을 적용합니다 |

### 컴퓨팅과 API (모듈 9~11)

| 모듈 | 무엇을 할 수 있게 되었나 |
|---|---|
| 9. 애플리케이션 로직 처리 | AWS Lambda 함수를 만들고 이벤트·권한·구성을 다룹니다 |
| 10. API 관리 | REST API를 만들고 Lambda와 연결하며 스테이지를 관리합니다 |
| 11. 모던 애플리케이션(Modern Application) 구축 | 서비스를 분리하고 비동기·이벤트 기반으로 결합도를 낮춥니다 |

### 액세스, 배포, 관찰 (모듈 12~14)

| 모듈 | 무엇을 할 수 있게 되었나 |
|---|---|
| 12. 내 애플리케이션의 사용자에게 액세스 권한 부여하기 | Amazon Cognito로 인증·인가를 구성하고 토큰을 검증합니다 |
| 13. 애플리케이션 배포 | AWS SAM 템플릿을 쓰고 빌드·배포·배포 전략을 적용합니다 |
| 14. 애플리케이션 관찰 | CloudWatch와 X-Ray로 지표·로그·트레이스를 수집하고 문제를 찾습니다 |

모듈 13이 과정 목표 2번의 "배포"에, 모듈 14가 목표 3번(모니터링 및 유지 관리)에 대응합니다.

---

## 3. 추가 리소스

### 읽을 것

| 자료 | 링크 |
|---|---|
| Serverless Architectures with AWS Lambda (백서, 2017년 11월 판 · AWS 보관(archived) 처리) | [PDF](https://d1.awsstatic.com/whitepapers/serverless-architectures-with-aws-lambda.pdf) |
| How AWS Pricing Works (백서) 🔄 | [문서](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/) |
| Back to Basics (동영상 시리즈) | [페이지](https://aws.amazon.com/architecture/back-to-basics/) |
| AWS Support | [페이지](https://aws.amazon.com/premiumsupport/) |
| AWS 램프업 가이드 | [페이지](https://aws.amazon.com/training/ramp-up-guides/) |
| Tech Talks 🔄 | [페이지](https://aws.amazon.com/events/online-tech-talks/) |

요금제 백서의 예전 URL은 `welcome.html` 로 끝나는데 현재는 디렉터리 경로로
리디렉션됩니다. Tech Talks 도 `/on-demand` 가 아니라 상위 경로가 현재 위치입니다
([9.2절](#92-변경된-url-과-이름)).

> — 출처: [How AWS Pricing Works](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/)

> — 출처: [Back to Basics](https://aws.amazon.com/architecture/back-to-basics/)

### 다음 단계 (후속 과정)

이 과정을 마친 뒤의 후속 과정 네 가지입니다. 강의식 두 과정의 `aws.amazon.com` 경로는
AWS Skill Builder 로 리디렉션됩니다([9.4절](#94-이-자료에서-더한-점)).

| 과정 | 성격 | 현재 경로 |
|---|---|---|
| Advanced Developing on AWS | 강의식 | [aws.amazon.com/training/classroom/advanced-developing-on-aws](https://aws.amazon.com/training/classroom/advanced-developing-on-aws/) |
| Developing Serverless Solutions on AWS | 강의식 | [aws.amazon.com/training/classroom/developing-serverless-solutions-on-aws](https://aws.amazon.com/training/classroom/developing-serverless-solutions-on-aws/) |
| Getting Started with DevOps on AWS | 디지털 | `www.aws.training/Details/eLearning?id=66768` 가 응답합니다. `aws.amazon.com` 경로는 확인하지 못했습니다 |
| AWS Cloud Development Kit Primer | 디지털 | `www.aws.training/Details/Curriculum?id=64511` 가 응답합니다. `aws.amazon.com` 경로는 확인하지 못했습니다 |

두 강의식 과정은 `www.aws.training/SessionSearch?...` 주소도 2026년 12월 22일에 응답했습니다.
이 프로젝트는 AWS 소유 도메인 중 근거 목록에 있는 곳만 인용하므로 `aws.amazon.com` 경로를 적었고,
`www.aws.training` 경로는 코드로만 적었습니다. 디지털 과정 두 개의 `aws.amazon.com` 쪽 위치는
확인하지 못했으므로 [AWS Skill Builder](https://aws.amazon.com/training/digital/)에서 과정
이름으로 검색하는 것을 권합니다.

> — 출처: [AWS Classroom Training](https://aws.amazon.com/training/classroom/advanced-developing-on-aws/)

### 생성형 AI 개발 심화 과정 🆕

생성형 AI 개발 기술을 더 깊게 다루는 강의식 과정이 있습니다.

| 과정 | 내용 |
|---|---|
| Advanced Generative AI Development on AWS | 파운데이션 모델 구현, Amazon Bedrock Knowledge Bases 를 사용한 검색 증강, Bedrock AgentCore 를 사용한 에이전틱 AI 개발, 엔터프라이즈 통합 패턴. **3일 실습 형식** |

AWS 블로그는 이 과정을 `AWS Certified Generative AI Developer – Professional` 자격증이 겨냥한
직무(프로덕션급 솔루션)에 맞춰 기술 격차를 메우는 용도로 소개합니다([5.4절](#54-ai와-데이터-계열-자격증)).

> — 출처: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

---

## 4. AWS Skill Builder

### 4.1 무엇인가

AWS 의 온라인 학습 센터입니다. 규모는 다음과 같습니다.

| 항목 | 값 |
|---|---|
| 무료 자습형 디지털 과정 | **900개가 넘습니다** |
| 무료 학습 리소스 전체 | **1,000개가 넘습니다** |

> — 출처: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 4.2 학습 방식 세 갈래 🆕

Skill Builder 의 학습 방식은 세 갈래입니다.

| 방식 | 내용 | 제공 조건 |
|---|---|---|
| Digital Courses (자습형) | AWS 서비스와 기술 수준 전반을 다루는 900개 이상의 무료 자습형 과정. 지식 평가 포함 | 무료 |
| Digital Classroom (자습형) | 강사가 진행한 영상, 실습, 이해도 점검, 과정 평가로 특정 주제를 깊게 다룹니다 | **Individual Annual 또는 Team 구독** |
| AWS Classroom Training (라이브) | AWS 인증 강사가 발표·토론·실습으로 진행합니다. 질문하고 실시간으로 해법을 함께 만들며 개별 피드백을 받습니다 | 대면 또는 가상, 공개 세션 또는 팀 전용 세션 |

몰입형 학습 경험 전체를 쓰려면 **Skill Builder Individual 또는 Team 구독**으로 업그레이드해야
합니다.

> — 출처: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 4.3 실습과 성과 표시 🆕

| 기능 | 내용 |
|---|---|
| 실습 환경 | 실제 AWS 시나리오를 재현한 실습과 몰입형 환경에서 연습합니다 |
| Skills Profile | 자격증, 배지, 실습 성과를 하나의 프로필에 모아 공개합니다. LinkedIn 으로 확장할 수 있습니다 |

**AWS Builder Labs** 의 페이지는 현재
`aws.amazon.com/training/digital/immersive-learning/` 로 리디렉션됩니다
([9.2절](#92-변경된-url-과-이름)).

> — 출처: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

> — 출처: [Immersive learning](https://aws.amazon.com/training/digital/immersive-learning/)

---

## 5. AWS Certification

### 5.1 네 레벨

AWS Certification 자격증 목록 페이지가 안내하는 네 레벨입니다.

| 레벨 | 성격 | 경험 안내 |
|---|---|---|
| Foundational | AWS 클라우드와 AI 의 기초 지식과 핵심 개념을 검증합니다 | **사전 경험이 필요하지 않습니다** |
| Associate | 핵심 AWS 기술을 검증합니다 | 클라우드 또는 IT 사전 경험을 권장합니다 |
| Professional | 고급 AWS 아키텍처와 솔루션을 다룹니다 | AWS 경험 2년 이상이 필요하다고 안내합니다 |
| Specialty | 특정 AWS 기술과 서비스의 전문성을 보여 줍니다 | 자격증마다 다릅니다. 예를 들어 Advanced Networking 은 네트워킹 경험 5년 이상을 권장합니다 |

같은 페이지는 이 네 레벨과 별도로 Business certifications 범주도 싣고, 그 아래에 AWS Certified AI Business Strategist 베타 시험을 안내합니다. 이 범주는 기술 경험이 필요하지 않다고 소개합니다.

자격증별 권장 경험은 각 자격증 페이지 기준으로 다음과 같습니다. Developer – Associate 는 [6.1절](#61-aws-certified-developer-associate)에 있습니다.

| 자격증 | 확인된 권장 경험 |
|---|---|
| AWS Certified Cloud Practitioner (Foundational) | AWS 클라우드 노출 경험 **6개월까지**를 가정하지만 **필수는 아닙니다.** IT 배경이 없을 수 있는 입문자와 영업·마케팅·제품·프로젝트 관리 같은 현업 직무를 대상으로 합니다 |
| AWS Certified DevOps Engineer – Professional | AWS 환경을 프로비저닝·운영·관리한 경험 **2년 이상**. 소프트웨어 개발 수명 주기와 프로그래밍 또는 스크립팅 경험도 권장 |

> — 출처: [AWS Certification](https://aws.amazon.com/certification/)

> — 출처: [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/)

> — 출처: [AWS Certified DevOps Engineer – Professional](https://aws.amazon.com/certification/certified-devops-engineer-professional/)

> — 출처: [AWS Certified Advanced Networking – Specialty](https://aws.amazon.com/certification/certified-advanced-networking-specialty/)

### 5.2 시험 범위를 확인하는 방법

시험 범위는 해당 시험의 **시험 가이드**로 확인합니다. 자격증 페이지는 권장 경험을 "시험 가이드 기준"으로 안내하고, AWS 블로그는 개정 시험의 태스크 상세를 시험 가이드로 공개한다고 밝힙니다. 이 사이트의 요약은 시험 범위를 대신하지 않습니다.

시험과 자격증 목록은 실제로 바뀝니다([5.3절](#53-종료된-자격증), [5.4절](#54-ai와-데이터-계열-자격증), [6.3절](#63-시험-개정-일정)).

> — 출처: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

> — 출처: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

### 5.3 종료된 자격증 🔄

종료되었거나 종료 예정으로 안내된 자격증입니다.

| 자격증 | 마지막 응시일 | AWS 안내 |
|---|---|---|
| AWS Certified Data Analytics – Specialty | 2024년 4월 8일 | 같은 공지가 AWS Certified Data Engineer – Associate 출시를 같은 방향의 예로 듭니다 |
| AWS Certified Database – Specialty | 2024년 4월 29일 | — |
| AWS Certified: SAP on AWS – Specialty | 2024년 4월 29일 | — |
| AWS Certified Machine Learning – Specialty | **2026년 3월 31일** | AI Practitioner, Machine Learning Engineer – Associate, Data Engineer – Associate, Generative AI Developer – Professional 로 이어 가도록 소개합니다 |
| AWS Certified Advanced Networking – Specialty | **2026년 12월 31일 종료 예정**(자격증 목록 페이지의 표기) | — |

2024년 은퇴 공지가 밝힌 이유는 **Specialty 자격증 수를 줄이고 Foundational · Associate · Professional 레벨의 제공을 강화**하는 것입니다. Advanced Networking 의 종료 예정일은 목록 페이지의 표기만 확인했고 개별 자격증 페이지에는 종료 안내가 없습니다([9.5절](#95-검증하지-못한-항목)).

세 가지를 알아 두어야 합니다.

- **이미 취득한 자격증은 유지됩니다.** 2024년에 은퇴한 세 자격증과 Machine Learning – Specialty 모두 취득일로부터 3년간 활성 상태로 남고 Credly 디지털 배지도 계속 표시할 수 있습니다.
- **종료일 이후에는 재인증할 수 없습니다.** 시험을 더 제공하지 않기 때문입니다. Machine Learning – Specialty 는 2026년 3월 31일까지 시험을 다시 봐서 재인증할 수 있었습니다.
- **2024년에 은퇴한 세 자격증의 시험 준비 자료도 함께 종료되었습니다.**

> — 출처: [AWS Certification retirements and launches](https://aws.amazon.com/blogs/training-and-certification/aws-certification-retirements-and-launches/)

> — 출처: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

> — 출처: [AWS Certified Machine Learning – Specialty](https://aws.amazon.com/certification/certified-machine-learning-specialty/)

> — 출처: [AWS Certification](https://aws.amazon.com/certification/)

### 5.4 AI와 데이터 계열 자격증 🆕

Machine Learning – Specialty 종료 안내가 이어 가는 경로로 소개한 자격증과, 개발자를 겨냥한 자격증입니다.

| 자격증 | 레벨 | 내용 |
|---|---|---|
| AWS Certified Data Engineer – Associate | Associate | 2024년 3월 12일부터 예약·응시 가능. 핵심 데이터 관련 AWS 서비스의 기술과 지식을 검증합니다 |
| AWS Certified AI Practitioner | Foundational | AI, ML, 생성형 AI 개념의 기초 지식을 보여 줍니다 |
| AWS Certified Machine Learning Engineer – Associate | Associate | ML 워크로드를 프로덕션에 구현하고 운영화하는 기술을 검증합니다. **MLA-C02 로 개정 중**입니다. 영어 베타 등록은 2026년 9월 1일에 열렸고 GA 제공은 2027년 1월 14일에 시작될 예정입니다. 한국어로는 그때까지 MLA-C01 을 볼 수 있다고 안내합니다 |
| AWS Certified Generative AI Developer – Professional | Professional | 개발자가 파운데이션 모델을 애플리케이션과 비즈니스 워크플로에 통합하는 능력을 검증합니다 |

**AWS Certified Generative AI Developer – Professional** 의 시험 정보입니다.

| 항목 | 값 |
|---|---|
| 범주 | Professional |
| 시험 시간 | 180분 |
| 문항 | 75개 (선택형 또는 복수 응답) |
| 응시료 | 300 USD |
| 응시 방식 | Pearson VUE 시험 센터 또는 온라인 감독 시험 |
| 제공 언어 | 영어, 일본어, **한국어**, 중국어 간체 |

권장 경험은 AWS 또는 오픈 소스 기술로 프로덕션급 애플리케이션을 만든 경험 2년 이상, 일반적인 AI/ML 또는 데이터 엔지니어링 경험, 그리고 생성형 AI 솔루션 구현 실무 경험 1년입니다. 2026년 3월 17일에 수정된 AWS 블로그는 표준 버전 등록이 열렸고 베타 버전의 마지막 응시일이 2026년 3월 31일이라고 안내합니다.

> — 출처: [AWS Certified Generative AI Developer – Professional](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/)

> — 출처: [AWS Certified Machine Learning – Specialty](https://aws.amazon.com/certification/certified-machine-learning-specialty/)

> — 출처: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

> — 출처: [AWS Certification retirements and launches](https://aws.amazon.com/blogs/training-and-certification/aws-certification-retirements-and-launches/)

> — 출처: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

> — 출처: [AWS Certification](https://aws.amazon.com/certification/)

### 5.5 마이크로크리덴셜 🆕

자격증과 마이크로크리덴셜은 검증하는 대상이 다릅니다.

| 구분 | 무엇을 검증하는가 |
|---|---|
| Certification | 폭넓은 **기술 지식과 이해** |
| 마이크로크리덴셜 | AWS 환경에서 문제를 **식별·해결하고 솔루션을 구현하는 능력** |

마이크로크리덴셜은 **라이브 AWS 환경에서 실시간 평가**로 실무 기술을 검증합니다. 주제는 서버리스, 에이전틱 AI, 애플리케이션 네트워킹, 인시던트 대응이고, 페이지는 주제가 더 추가될 것이라고 안내합니다. **AWS Skill Builder 구독이 필요하지 않습니다.**

둘을 함께 취득하면 "아는 것"과 "할 수 있는 것"을 모두 검증합니다.

개발자와 관련이 깊은 것은 **AWS Agentic AI Demonstrated** 마이크로크리덴셜입니다. 프로비저닝된 AWS 환경에서 다음을 평가합니다.

- AWS 서비스로 AI 솔루션을 구현하는 능력
- 실제 시나리오에서 문제를 식별하고 해결하는 능력
- 프로덕션 환경에서 AI 워크로드를 배포하고 관리하는 능력

> — 출처: [AWS Certification](https://aws.amazon.com/certification/)

> — 출처: [AWS expands AI certification portfolio and updates security certification](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/)

---

## 6. 이 과정과 직결되는 자격증

자격증 레벨만으로는 **어느 시험을 봐야 하는지** 알 수 없습니다. 수강생이 가장 먼저 묻는
질문이라 여기서 답합니다.

### 6.1 AWS Certified Developer – Associate 🆕

이 과정에 대응하는 자격증입니다.

| 항목 | 내용 |
|---|---|
| 권장 경험 | 시험 가이드 기준으로 AWS 서비스를 사용해 애플리케이션을 개발·유지 관리한 실무 경험 **1년 이상** |
| 누구에게 맞나 | IT 또는 클라우드 개발자 직무에 있는 사람에게 **AWS Certification 여정의 이상적인 출발점** |
| IT 경험이 없다면 | AWS Certified Cloud Practitioner 를 먼저 취득해 기초 지식을 얻는 것이 도움이 됩니다 |
| 얻는 것 | 업계에서 인정받는 자격증으로 기술 동료·고객에 대한 신뢰도가 올라갑니다. Professional·Specialty 범주의 추가 자격증으로 가는 출발점이 됩니다 |

**다음 단계로 다른 사람들이 취득한 자격증**입니다.

| 자격증 | 어떤 역할로 가는가 |
|---|---|
| AWS Certified SysOps Administrator – Associate (SOA-C03 시험부터 AWS Certified CloudOps Engineer – Associate) | 클라우드 DevOps 엔지니어, 소프트웨어 개발 엔지니어 |
| AWS Certified DevOps Engineer – Professional | 같은 방향. 재인증 효과는 [6.2절](#62-유효-기간과-재인증)에 있습니다 |
| AWS Certified Data Engineer – Associate | 머신 러닝 엔지니어 방향 |

CloudOps Engineer 페이지는 SOA-C03 시험에 합격한 사람에게만 새 이름이 적용되고, SysOps Administrator – Associate 보유자의 자격증 이름은 소급해서 바뀌지 않는다고 안내합니다. Developer – Associate 페이지는 아직 SysOps Administrator 이름을 씁니다.

> — 출처: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

> — 출처: [AWS Certified CloudOps Engineer – Associate](https://aws.amazon.com/certification/certified-cloudops-engineer-associate/)

### 6.2 유효 기간과 재인증 🆕

**취득 후 가장 중요한 내용입니다.** 모르면 만료됩니다.

| 항목 | 내용 |
|---|---|
| 유효 기간 | **3년** |
| 갱신 방법 1 | 최신 버전 시험에 합격합니다 |
| 갱신 방법 2 | **AWS Certified DevOps Engineer – Professional 을 취득하면** 이 Associate 자격증이 자동으로 재인증됩니다 |

재인증 방식은 두 가지로 나뉘고 **연장 기간이 다릅니다.**

| 방식 | 연장 | 기준 시점 |
|---|---|---|
| 갱신 (renewal) | **3년** | 시험을 완료한 날 |
| 유지 (maintenance) | **1년** | 유지 활동을 완료한 날 |

유지 방식을 쓰려면 **만료 90일 이내인 활성 자격증**과 **활성 AWS Skill Builder 구독**(Monthly,
Annual 또는 Team)이 필요합니다.

참고로 Cloud Practitioner 는 재인증 경로가 하나 더 있습니다. `AWS Cloud Quest: Recertify
Cloud Practitioner` 게임 기반 학습을 완료하면 됩니다. 만료 6개월 이내에 자격이 생기고 완료하면
유효 기간이 3년 연장됩니다.

> — 출처: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

> — 출처: [AWS Recertification](https://aws.amazon.com/certification/recertification/)

> — 출처: [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/)

### 6.3 시험 개정 일정 🆕

**시험은 코드로 개정됩니다.** Developer – Associate 의 개정 일정입니다. [시험 가이드](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html)와 AWS Training and Certification 블로그(2026년 9월)가 같은 날짜를 밝힙니다.

| 날짜 | 안내된 내용 |
|---|---|
| 2026년 10월 27일 | DVA-C03 **등록 시작** (블로그는 "모든 언어") |
| 2026년 11월 30일 | DVA-C02 **마지막 응시일** |
| 2026년 12월 1일 | DVA-C03 **제공 시작** |

세 날짜는 모두 이 자료의 검증일(2026년 12월 22일)보다 앞섭니다. 시험 가이드는 등록이 열렸다고 과거형으로 적고, 비교 페이지는 DVA-C03 을 2026년 12월 1일부터 쓰는 시험으로 적습니다. 같은 날 조회한 자격증 목록 페이지(`aws.amazon.com`)는 Developer – Associate 를 "곧 제공(Coming soon)" 항목에 두고 있어 시험 가이드와 어긋납니다([9.5절](#95-검증하지-못한-항목)). 응시 전에 [AWS Certified Developer – Associate 페이지](https://aws.amazon.com/certification/certified-developer-associate/)에서 현재 제공되는 시험 코드를 확인하세요.

**DVA-C03 시험 정보**입니다. 문항 수와 합격 점수는 시험 가이드에서, 나머지는 블로그에서 확인했습니다. 시험 가이드에는 시험 시간, 응시료, 제공 언어, 응시 방식이 없습니다.

| 항목 | 값 |
|---|---|
| 시험 시간 | 130분 (블로그) |
| 문항 | 65개 (채점 50개, **비채점 15개**) (시험 가이드) |
| 응시료 | 150 USD (블로그) |
| 합격 점수 | 1,000점 만점에 **720점**. 점수는 100~1,000점으로 환산됩니다 (시험 가이드) |
| 제공 언어 | 출시 시점에 현재 지원되는 모든 언어 (블로그) |
| 응시 방식 | Pearson VUE (시험 센터 또는 온라인 감독) (블로그) |

DVA-C02 로 취득한 자격증은 원래 만료일까지 유효하다고 블로그가 밝힙니다.

> — 출처: [AWS Certified Developer - Associate (DVA-C03) 시험 가이드](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html)

> — 출처: [Comparison of DVA-C02 and DVA-C03](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-comparison.html)

> — 출처: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

> — 출처: [AWS Certification](https://aws.amazon.com/certification/)

### 6.4 DVA-C03 에서 무엇이 바뀌나 🆕

이 과정을 막 마친 사람에게 특히 중요합니다. 시험 가이드의 비교 페이지에 따르면 **도메인 네 개는 유지되고, 도메인 비중과 3번 도메인 이름이 바뀝니다.**

| 도메인 | DVA-C02 비중 | DVA-C03 비중 |
|---|---|---|
| AWS 서비스를 사용한 개발 | 32% | 30% |
| 보안 | 26% | 26% |
| 테스트와 배포 (DVA-C02 의 이름은 "배포") | 24% | 22% |
| 문제 해결과 최적화 | 18% | 22% |

**추가되는 것**입니다.

| 항목 | 내용 |
|---|---|
| 새 태스크 2.3 — AI 보안 (5개 스킬) | AI 서비스 액세스 관리, 데이터 프라이버시 제어(VPC 엔드포인트, 입출력이 AI 모델 학습에 쓰이지 않도록 보장), 콘텐츠 필터링과 프롬프트 인젝션 방어, AI 에이전트 상호 작용 보안(도구 사용 권한 부여, 세션 격리, 사람 개입 승인 흐름), 모니터링 로그의 민감 콘텐츠 보호 |
| AI 지원 개발 (모든 도메인) | 코드 생성과 자동 검토(도메인 1), 테스트 자동화와 회귀 테스트(도메인 3), 자동 배포 승인을 포함한 CI/CD 워크플로 지원(도메인 3), 오류 분석과 문제 해결 제안(도메인 4), 성능 최적화 권장(도메인 4) |
| 컨테이너 관리 | Amazon ECR 로 컨테이너 이미지를 빌드·관리하고 Amazon ECS · Amazon EKS · AWS Fargate 로 컨테이너 애플리케이션을 배포 |
| 새로 범위에 들어오는 서비스 | Amazon Bedrock, Amazon Bedrock AgentCore, Kiro, Amazon Data Firehose, AWS PrivateLink, 그리고 Amazon Q. 블로그는 Amazon Q 로 적고, 시험 가이드의 범위 서비스 목록은 같은 자리에 Amazon Quick 을 올려 둡니다 |

블로그는 AI 지원 개발이 이제 핵심 역량이고 선택 사항이 아니라고 밝힙니다.

**통합되는 것**입니다. 이 과정에서 배운 주제가 여기에 들어 있습니다.

| 주제 | 통합 |
|---|---|
| DynamoDB | 4개 스킬 → **1개** |
| 보안 (암호화와 민감 데이터) | 2개 태스크의 13개 스킬 → 1개 태스크의 **7개** |
| 테스트 | 2개 태스크의 11개 스킬 → 1개 태스크의 **5개** |
| 관측가능성 | 8개 → **5개** |
| 최적화 | 9개 → **6개** |

**범위 밖**인 항목도 명시되어 있습니다. 프롬프트 엔지니어링, RAG 설계, AI 모델 선택,
Amazon SageMaker AI, AI 거버넌스 프레임워크 설계입니다. AI 가 들어왔다고 해서 AI 자체를
설계하는 능력을 묻지는 않습니다.

**DVA-C03 권장 경험**입니다.

- AWS 서비스를 사용해 애플리케이션을 개발·유지 관리한 실무 경험 1년 이상
- 고급 프로그래밍 언어 하나 이상에 능숙함
- **AI 지원 개발 도구와 워크플로 사용 경험**
- 애플리케이션 수명 주기 관리와 CI/CD 파이프라인 이해

> — 출처: [Comparison of DVA-C02 and DVA-C03](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-comparison.html)

> — 출처: [In-Scope AWS Services (DVA-C03)](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/dva-03-in-scope-services.html)

> — 출처: [Certification updates from AWS Training and Certification: September 2026](https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/)

### 6.5 시험 응시료 할인 🆕

**AWS Certification 하나를 취득하면 다음 AWS Certification 시험에 50% 할인**을 받습니다.
할인은 AWS Certification 계정에서 확인합니다.

> — 출처: [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)

---

## 7. 시험 준비 4단계

### 7.1 기본 4단계

| 단계 | 내용 |
|---|---|
| 1단계 | 시험 및 시험 유형의 문제에 대해 알아봅니다 |
| 2단계 | AWS Skill Builder에서 시험 주제에 대해 알아봅니다 |
| 3단계 | AWS Skill Builder에서 시험 준비 자료로 학습합니다 |
| 4단계 | 공식 연습 시험으로 실전 시험 준비 상태를 확인합니다 |

각 단계의 세부입니다.

**1단계 — 시험의 중점 영역과 문제 스타일을 익힙니다.**

| # | 내용 |
|---|---|
| 1 | 시험 가이드를 복습합니다 |
| 2 | AWS Skill Builder 에 가입합니다 |
| 3 | 등록하고 AWS Certification 공식 연습 문제 모음을 풀어봅니다 |

**2단계 — AWS Skill Builder 교육을 사용합니다.**

| # | 내용 |
|---|---|
| 1 | 시험 주제 지식에서 부족한 측면을 파악합니다 |
| 2 | 학습해야 하는 자습형 디지털 과정에 등록합니다 |
| 3 | AWS Builder Lab 에 액세스해 AWS Management Console 에서 기술을 적용합니다 |

**3단계 — Skill Builder 에서 시험 준비 자료로 학습합니다.**

| # | 내용 |
|---|---|
| 1 | Skill Builder 는 모든 AWS 서비스와 기술 수준에 걸쳐 과정을 제공합니다 |
| 2 | AWS Cloud Quest 의 게임 방식 학습으로 시험을 준비합니다 |

**4단계 — 실전 시험 준비 상태를 확인합니다.** 공식 연습 시험의 특징입니다.

| 항목 | 내용 |
|---|---|
| 난이도 | 자격증 시험과 같은 문제 스타일과 엄격함 |
| 채점 | 시험 방식의 채점과 통과·실패 판정 |
| 피드백 | 각 문제의 선택 답안에 대한 피드백과 권장 리소스 |

일부 자료에는 **AWS Skill Builder 구독이 필요합니다.**

> — 출처: [AWS Certification exam preparation](https://aws.amazon.com/certification/certification-prep/)

> — 출처: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 7.2 현재의 Exam Prep Plan 🆕

AWS Certified Generative AI Developer – Professional 페이지가 안내하는 Exam Prep Plan 도 네 단계입니다. 7.1 과 달리 **Official Pretest 가 2단계에 있고 AWS Jam 과 AWS SimuLearn 이 들어 있습니다.**

| 단계 | 현재 내용 | 7.1 과의 차이 |
|---|---|---|
| 1 | 시험 스타일 문제로 시험을 파악합니다 | 같습니다 |
| 2 | **AWS Certification Official Pretest** 로 부족한 부분을 파악하고, 그 부분의 디지털 과정에 등록해 **AWS Builder Labs · AWS Cloud Quest · AWS Jam** 으로 연습합니다 | Pretest 와 AWS Jam 이 있습니다 |
| 3 | 시험 범위와 도메인별 주제를 검토하고, 강사의 문제 풀이와 응시 전략을 따라가며 **AWS SimuLearn** 으로 계속 연습합니다 | AWS SimuLearn 이 있습니다 |
| 4 | **AWS Certification Official Practice Exam** 으로 준비 상태를 평가합니다 | 같습니다 |

Official Exam Prep 전체 구성은 **question sets, pretests, exam prep courses, Escape Room, SimuLearn, practice exams** 입니다. 이 계획이 다른 자격증의 Exam Prep Plan 과 같은 구성인지는 확인하지 못했습니다([9.5절](#95-검증하지-못한-항목)).

> — 출처: [AWS Certified Generative AI Developer – Professional](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/)

> — 출처: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

---

## 8. 시험 등록과 응시

시험 등록과 응시 방법입니다.

### 8.1 온라인 감독 시험 🆕

| 항목 | 내용 |
|---|---|
| 무엇인가 | 집이나 사무실 같은 **사적인 공간**에서 자기 컴퓨터로 응시합니다 |
| 어떻게 감독하나 | 감독관이 **화면 공유 애플리케이션과 웹캠**으로 원격 감독합니다 |
| 언제 가능한가 | 대부분의 시험 예약은 **주 7일 24시간** 가능합니다 |
| 제공 업체 | **Pearson VUE.** 모든 AWS Certification 시험에서 이용할 수 있습니다 |
| 필수 조건 | 감독관과의 **의사 소통**이 필요합니다 |

### 8.2 감독 언어와 가능 시간 🆕

| 언어 | 가능 시간 |
|---|---|
| 영어 | 24시간 주 7일 |
| 일본어 | 월~토, 현지 시각(JST) 오전 9시 ~ 오후 4시 |
| 스페인어 (라틴 아메리카) | 월~금, EST 오전 10시 ~ 오후 5시 45분 |
| 중국어 만다린 (중국 본토 고객) | 월~금, 현지 시각(CST) 오전 8시 ~ 오후 5시 |

**현지화된 시험에 등록해도 영어로 볼 수 있습니다.** 시험 중 토글 기능으로 문제를 영어로
전환할 수 있습니다. 한국어로 시험을 볼 때 용어가 어색해 헷갈리면 이 기능으로 원문을 확인하세요.

> — 출처: [Schedule an AWS Certification Exam](https://aws.amazon.com/certification/certification-prep/testing/)

### 8.3 과정 피드백

과정 평가를 남기는 절차입니다. 로그인이 필요해 이 절차가 지금도 같은지는 확인하지 못했습니다([9.5절](#95-검증하지-못한-항목)).

| 단계 | 내용 |
|---|---|
| 1 | `https://www.aws.training` 에 로그인합니다 |
| 2 | My Account 를 선택하고 Transcript 를 선택합니다 |
| 3 | Archived 탭을 선택합니다 |
| 4 | 완료한 과정을 선택하고 Evaluate 를 선택합니다 |

이 절차는 AWS 내부·프리랜서 강사가 진행하는 과정에 적용되고, AWS 교육 파트너는 자기 학습
관리 시스템의 정보로 바꿔 안내합니다. **이 과정을 어디서 들었는지에 따라 피드백 경로가
다릅니다.** 교육 파트너를 통해 수강했다면 그 파트너의 안내를 따르세요.

---

## 9. 교재 대비 변경 사항

이 모듈은 기술 내용이 아니라 교육 프로그램 안내이므로, 변경 사항이 대부분 **URL 과 프로그램
구성**입니다. 총 9건이며 유형별로 교재 기술 오류 3건, 변경 5건, 비권장 0건, 제공 종료 1건입니다.

### 9.1 교재 기술이 사실과 다른 항목

외부 문서로 확인한 교재 기술 오류는 없고, 아래 세 항목은 교재 안에서 어긋나는 것입니다. 외부 문서와의 불일치가 아니므로 🆕 · 🔄 표기를 붙이지 않았고, 2026년 12월 22일에 원본 덱의 추출 텍스트와 다시 대조했습니다.

| 어긋나는 지점 | 내용 | 이 문서의 처리 |
|---|---|---|
| 과정 이름 | 과정 평가 절차의 4번 단계가 "완료한 **Architecting on AWS** 교육 과정을 선택하고"라고 합니다. 이 과정은 Developing on AWS 입니다. 다른 과정 자료에서 옮겨 온 것으로 보입니다 | 과정 이름을 빼고 절차만 실었습니다([8.3절](#83-과정-피드백)) |
| 문장 중복 | 원본 노트가 "시험은 자주 업데이트되며 …" 문장을 "그러나"로 이어 **두 번** 반복합니다 | 이 문장을 실지 않았습니다([9.5절](#95-검증하지-못한-항목)) |
| 주의사항 중복 | 원본 노트가 구독 필요 안내를 표현만 바꿔 **두 번** 적습니다 | 한 번만 실었습니다([7.1절](#71-기본-4단계)) |

### 9.2 변경된 URL 과 이름

교재의 URL 중 여러 개가 옮겨졌습니다. 리디렉션되므로 눌러도 도착은 하지만, 인쇄물에서 손으로
옮겨 적을 때 틀리기 쉽습니다. 2026년 12월 22일에 네 주소를 모두 다시 열어 도착 주소를 확인했습니다.

| 대상 | 교재 URL | 현재 위치 |
|---|---|---|
| 시험 목록 페이지 | `aws.amazon.com/certification/exams` | `aws.amazon.com/certification/` (별도 목록 페이지가 아닙니다) |
| AWS Builder Labs | `aws.amazon.com/training/digital/aws-builder-labs` | `aws.amazon.com/training/digital/immersive-learning/` |
| Tech Talks | `aws.amazon.com/events/online-tech-talks/on-demand` | `aws.amazon.com/events/online-tech-talks/` |
| 요금제 백서 | `docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/welcome.html` | 같은 경로의 디렉터리 (`welcome.html` 없이) |

> — 출처: [AWS Certification](https://aws.amazon.com/certification/)

> — 출처: [Immersive learning](https://aws.amazon.com/training/digital/immersive-learning/)

> — 출처: [Online Tech Talks](https://aws.amazon.com/events/online-tech-talks/)

> — 출처: [How AWS Pricing Works](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/)

수치가 달라진 항목입니다.

| 항목 | 교재 | 확인된 현재 내용 |
|---|---|---|
| Skill Builder 의 디지털 과정 수 | 슬라이드 본문 "600여 개의 디지털 과정" | 무료 자습형 디지털 과정 **900개가 넘고**, 온라인 학습 센터 전체로는 무료 학습 리소스가 **1,000개가 넘습니다**([4.1절](#41-무엇인가)) |

> — 출처: [AWS Skill Builder](https://aws.amazon.com/training/digital/)

### 9.3 비권장 및 지원 종료된 항목

| 항목 | 상태 | 대체 | 근거 |
|---|---|---|---|
| AWS Certified Machine Learning – Specialty | **제공 종료** — 마지막 응시일 2026년 3월 31일 | AI Practitioner, Machine Learning Engineer – Associate, Data Engineer – Associate, Generative AI Developer – Professional | [AWS expands AI certification portfolio](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/) |

종료된 자격증에 대해 다시 강조합니다. **보유한 자격증은 취득일로부터 3년간 유효하고 Credly 배지도 계속 표시됩니다. 다만 종료일 이후에는 재인증할 수 없습니다**([5.3절](#53-종료된-자격증)).

### 9.4 이 자료에서 더한 점

| 항목 | 내용 | 이 문서의 위치 |
|---|---|---|
| 이 과정에 대응하는 자격증 | Developer – Associate 의 권장 경험과 다음 단계 자격증. 교재는 시험 코드와 개정 일정을 다루지 않음 | [6.1절](#61-aws-certified-developer-associate) |
| 자격증 유효 기간과 재인증 | 유효 기간 3년, 재인증 두 방식(갱신 3년 / 유지 1년) | [6.2절](#62-유효-기간과-재인증) |
| DVA-C03 개정 일정, 시험 정보, 바뀌는 내용 | 시험 가이드와 2026년 9월 블로그가 안내한 일정, 시험 정보, 도메인 변경 | [6.3절](#63-시험-개정-일정) · [6.4절](#64-dva-c03-에서-무엇이-바뀌나) |
| 자격증 취득 후 다음 시험 50% 할인 | Developer – Associate 페이지의 FAQ | [6.5절](#65-시험-응시료-할인) |
| 마이크로크리덴셜과 AWS Agentic AI Demonstrated | 라이브 AWS 환경 평가 | [5.5절](#55-마이크로크리덴셜) |
| AI·데이터 계열 자격증 | Data Engineer – Associate(2024년 3월 12일부터 응시 가능), AI Practitioner, Machine Learning Engineer – Associate(MLA-C02 개정), Generative AI Developer – Professional | [5.4절](#54-ai와-데이터-계열-자격증) |
| 2024년에 은퇴한 Specialty 세 개와 Advanced Networking 종료 예정 | Data Analytics · Database · SAP on AWS, 그리고 목록 페이지가 2026년 12월 31일 종료 예정으로 표기한 Advanced Networking | [5.3절](#53-종료된-자격증) |
| CloudOps Engineer – Associate 이름 | SysOps Administrator – Associate 가 SOA-C03 부터 이 이름. 문서에 변경 날짜는 없음 | [6.1절](#61-aws-certified-developer-associate) |
| Security – Specialty 개정 | SCS-C03 으로 개정. 생성형 AI 와 ML 보안을 별도로 다루고 탐지와 인시던트 대응을 각각 별개 섹션으로 재구성. SCS-C02 응시 기한은 2025년 12월 1일 | 본문 없음. [AWS expands AI certification portfolio](https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification/) |
| Skill Builder 학습 방식 세 갈래 | Digital Courses, Digital Classroom, AWS Classroom Training. 교재는 무료 디지털 교육과 강의식 교육 두 갈래로 소개 | [4.2절](#42-학습-방식-세-갈래) |
| 시험 준비 도구 | Official Pretest, AWS Jam, AWS SimuLearn, Escape Room. 교재의 도구 목록에 없음 | [7.2절](#72-현재의-exam-prep-plan) |
| 후속 강의식 두 과정의 경로 | `aws.amazon.com/training/classroom/<과정>/` 가 Skill Builder 로 리디렉션. 교재의 `www.aws.training/SessionSearch` 주소는 2026년 12월 22일에도 응답 | [3장](#3-추가-리소스) |
| Skills Profile | 자격증, 배지, 실습 성과를 한 프로필에 모음 | [4.3절](#43-실습과-성과-표시) |
| Advanced Generative AI Development on AWS 과정 | 3일 실습 형식 강의식 과정 | [3장](#3-추가-리소스) |
| 온라인 감독 시험의 실제 조건과 언어별 가능 시간 | Pearson VUE 원격 감독 | [8.1절](#81-온라인-감독-시험) · [8.2절](#82-감독-언어와-가능-시간) |
| 현지화된 시험에서 영어로 문제를 볼 수 있는 토글 | 시험 중 토글 | [8.2절](#82-감독-언어와-가능-시간) |
| 레벨 소개 슬라이드의 제목 | 제목 자리가 비어 있고 텍스트 상자에 "AWS Certification 레벨"만 있음. 이 자료는 5.1절 제목을 "네 레벨"로 씀 | [5.1절](#51-네-레벨) |
| 이 과정 14개 모듈의 지도 | 모듈별 학습 성과 | [2장](#2-이-과정이-다룬-것) |

### 9.5 검증하지 못한 항목

| 항목 | 왜 확인하지 못했는가 |
|---|---|
| 과정 목표 세 항목이 현재 과정 설명 페이지의 목표와 일치하는지 | Developing on AWS 과정 페이지가 Skill Builder 로 리디렉션되고, Skill Builder 는 이 프로젝트의 근거 도메인 허용 목록에 없어 목표 문구를 인용할 수 없습니다. 교재 문구를 그대로 실었습니다 |
| Getting Started with DevOps on AWS 와 AWS Cloud Development Kit Primer 의 현재 위치 | 교재가 제시한 `www.aws.training` 경로는 2026년 12월 22일에도 응답하지만 허용 목록 밖이고, `aws.amazon.com` 쪽 대응 경로를 확인하지 못했습니다. Skill Builder 에서 과정 이름으로 검색하는 것을 권합니다([3장](#3-추가-리소스)) |
| 후속 과정 목록의 두 번째 `www.aws.training` 주소(`courseId=53785`)가 Developing Serverless Solutions on AWS 인지 | 노트에 과정 이름이 없어 본문 목록의 순서로 판단했습니다. `aws.amazon.com/training/classroom/developing-serverless-solutions-on-aws/` 경로가 있다는 것은 확인했습니다 |
| `explore.skillbuilder.aws/learn` 과 `workshops.aws` 의 이동 | 2026년 12월 22일에 각각 `skillbuilder.aws` 와 AWS Builder Center 의 워크숍 경로로 이동하는 것을 확인했지만, 도착 도메인이 근거 허용 목록에 없어 근거로 기록하지 않았습니다. AWS 소유 진입점은 `aws.amazon.com/training/digital/` 입니다 |
| 현재 제공되는 AWS Certification **전체** 목록 | 자격증 목록 페이지(`aws.amazon.com`)의 Professional 범주가 동적으로 로딩되어 읽지 못했습니다. 대신 [시험 가이드 목록](https://docs.aws.amazon.com/aws-certification/latest/examguides/aws-certification-exam-guides.html)이 Business 1개, Foundational 2개, Associate 5개, Professional 3개, Specialty 2개 시험의 가이드를 싣는 것을 확인했습니다. 이 목록은 시험 가이드가 있는 시험의 목록이라 제공 중인 전체 목록과 같은지는 확인하지 못했고, 본문에 전체 표는 싣지 않았습니다. 본문은 개별 자격증 페이지와 AWS Training and Certification 블로그로 확인한 범위만 다룹니다([5.3절](#53-종료된-자격증) · [5.4절](#54-ai와-데이터-계열-자격증)) |
| AWS Classroom Training 의 요금 | Skill Builder 페이지와 AWS Classroom Training 페이지에서 요금을 밝힌 곳을 찾지 못해 4.2절의 "제공 조건" 칸에는 문서가 말하는 범위만 적었습니다([4.2절](#42-학습-방식-세-갈래)) |
| Serverless Architectures with AWS Lambda 백서가 보관(archived) 처리되었다는 표기 | 2026년 12월 22일에 PDF 표지에서 2017년 11월 판이고 "This paper has been archived" 문구가 있는 것을 확인했습니다. 보관 표기는 PDF 표지에서 확인했으나 근거 기록 방식(`mcp`·`web_fetch`·`link_check`)에 해당하는 것이 없어 교재 대비 변경으로 등재하지 않았고, 읽을거리 표에 표시만 했습니다([3장](#3-추가-리소스)) |
| Advanced Networking – Specialty 의 종료 예정일 | 자격증 목록 페이지의 표기("retires December 31, 2026")만 확인했고 개별 자격증 페이지에는 종료 안내가 없습니다([5.3절](#53-종료된-자격증)) |
| Machine Learning – Specialty 의 시험 준비 자료가 종료되었는지 | 2024년에 은퇴한 세 자격증의 준비 자료는 종료 공지로 확인했지만 이 자격증에 대한 안내는 찾지 못했습니다 |
| DVA-C03 의 현재 시험 개요(시험 시간·응시료·제공 언어·응시 방식)와 자격증 목록 페이지의 "곧 제공(Coming soon)" 표시 | 시험 가이드로 일정과 문항 수·합격 점수는 확인했지만 시험 시간·응시료·제공 언어·응시 방식은 가이드에 없어 블로그가 안내한 값만 실었습니다. 개별 자격증 페이지는 시험 개요 표를 담고 있지 않았고, 자격증 목록 페이지는 Developer – Associate 를 "곧 제공(Coming soon)" 항목에 두고 있어 시험 가이드와 어긋납니다. 어느 쪽이 최신인지 확인하지 못했습니다([6.3절](#63-시험-개정-일정)) |
| 시험 센터 응시(오프라인)의 조건 | 확인한 문서는 온라인 감독 시험을 설명합니다. 시험 센터 응시 조건은 확인하지 못했습니다([8.1절](#81-온라인-감독-시험)) |
| 시험 범위를 설명하는 "시험 목록을 게시하지 않는다"는 안내와 "시험은 자주 업데이트된다"는 문구 | 이번에 조회한 자격증 페이지와 블로그에서 같은 문구를 찾지 못해 실지 않았습니다([5.2절](#52-시험-범위를-확인하는-방법)) |
| 공식 연습 시험의 문항 수가 실제 시험과 같다는 서술과 세 가지 응시 방식, 연습 문제 모음의 생성 방식, Builder Lab 의 자습형 실습 수 | 조회한 시험 준비 페이지와 Skill Builder 페이지에서 확인하지 못해 [7.1절](#71-기본-4단계)에서 뺐습니다 |
| 다른 자격증의 Exam Prep Plan 이 7.2 와 같은 구성인지 | Generative AI Developer – Professional 페이지만 읽었습니다([7.2절](#72-현재의-exam-prep-plan)) |
| AWS Jam, AWS SimuLearn, Escape Room 각각의 상세 구성 | Exam Prep Plan 설명에서 이름과 역할만 확인했고 각 도구의 상세는 확인하지 못했습니다([7.2절](#72-현재의-exam-prep-plan)) |
| 과정 평가 절차(8.3절)가 지금도 같은지 | `www.aws.training` 은 응답하지만 로그인 이후 화면은 확인할 수 없습니다 |

---

수고하셨습니다.
