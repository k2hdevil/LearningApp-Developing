# M02 윤문 검증 보고 (바뀐 절만)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M02-WebApp_Summary.md`(ko), `webapp/public/content/en/M02-WebApp_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증). `git diff eed5b97 11d4a88 -- <두 M02 파일>`의 모든 변경 |
| 기준 커밋 | 윤문 직전 `eed5b97`, 한국어 윤문 `5276748`, 영어 윤문 `11d4a88`. 검증 시점 HEAD `ad6499d`(M02 두 파일은 `11d4a88` 이후 변경 없음, 작업 트리도 깨끗함) |
| builder 보고서 | `.agents/tasks/builder/20261222-1247-M02-polish.md`, 비교 HTML `.agents/reviews/humanize/M02/` |
| 다시 읽은 출처 | 8건(모두 tier1, `@aws-docs` MCP): Choosing an AWS compute service, Choosing an AWS serverless service, What is the AWS CLI, DynamoDB on-demand capacity mode, Choose between REST APIs and HTTP APIs, API Gateway Document history, What is Amazon API Gateway, What is Amazon Cognito |

범위 결정: 윤문으로 문장이 바뀐 하위 절(3.3, 4.2, 6.2, 6.4, 7.1~7.4)의 출처를 다시 읽었습니다. 같은 H2 안이라도 문장이 바뀌지 않은 하위 절의 출처(IAM, SDK 참조, DynamoDB 개요, Lambda 개요·시간 제한, Cognito 요금제·managed login, 9장 표의 출처)는 다시 읽지 않았습니다. 이 출처들은 M02 재검증에서 확인되었고 윤문이 해당 문장을 건드리지 않았습니다(아래 2.1 토큰 대조로 확인).

## 2. 판정

**PASS** (차단 0 · 권고 4 · 참고 4)

### 2.1 사실 보존 대조 (윤문 전 `eed5b97` ↔ 후 `11d4a88`)

두 파일 각각에서 아래 토큰 목록을 윤문 전후로 뽑아 비교했습니다.

| 대상 | ko | en |
|---|---|---|
| 숫자 | 같음 | 같음 |
| URL | 같음 | 같음 |
| 🆕 / 🔄 개수 | 같음 | 같음 |
| 그림 링크와 alt | 같음 | 같음 |
| 헤딩 줄 | 같음 | 같음 |
| 출처 줄(`> —`) | 같음 | 같음 |
| 코드 블록 | 같음 | 같음 |
| 인라인 코드 | 같음 | 같음 |
| 표 행(전부) | 같음 | 같음 |
| 굵은 글씨 구간 | 같음 | 같음 |
| 부정 표현 수 | `아닙니다` 3→2, `않` 24→25. 6.4의 "~가 아닙니다"→"~지는 않습니다" 한 곳뿐 | 같음 |

diff의 13곳(ko)·12곳(en)을 한 줄씩 읽었습니다. 서비스 이름, 날짜(2026년 9월 4일, 11월 13일, 11월 17일), 수치, 조건은 바뀌지 않았습니다. 의미가 달라진 곳은 1장 첫 문단의 한정어(A1)와 6.4의 주장 틀·접속사(A2)이며, 둘 다 AWS 서비스 사실이 아니라 문서 서술의 범위 문제라 권고로 두었습니다.

### 2.2 출처 대조 결과 (바뀐 문장)

| 절 | 바뀐 문장 | 출처 원문 | 결과 |
|---|---|---|---|
| 3.3 | API Gateway에서 Lambda를 거쳐 DynamoDB로 이어지는 경로 | 서버리스 안내서: API Gateway가 HTTP 요청을 Lambda로 라우팅, DynamoDB가 저지연 데이터 접근 | 일치 |
| 4.2 | AWS CLI가 콘솔과 동등한 기능을 터미널에서 제공하기 때문입니다 | "running commands that implement functionality equivalent to that provided by the browser-based AWS Management Console" | 일치. builder가 물은 표 1~2행(IaaS 한정)과도 충돌하지 않습니다. 본문 문장은 CLI 문서 첫 문단을, 표 1~3행은 둘째 문단을 옮긴 것이고 표 4행이 본문 문장과 같습니다 |
| 6.2 | 실습에서 바로 확인할 수 있습니다 | "On-demand mode is the default and recommended throughput option" | 일치 |
| 6.4 | Lambda가 언제나 더 저렴하고 간단하지는 않습니다 | 관리 오버헤드 절 "When you need granular control over the compute environment, the overhead is often justified", 비용 절 "Matching the serverless billing model to your workload" | 안내서가 뒷받침하는 범위 안. 다만 A2 참고 |
| 7.1(en) | streamlines → simplifies | ko "간소화합니다"와 같은 뜻. 7.1에는 출처 줄이 없고 7.3이 같은 페이지를 인용(윤문 전과 같음) | 변화 없음 |
| 7.2 | 그 날짜는 문서 이력으로만 확인했습니다 / Neither REST nor HTTP | 문서 이력 "JWT authorizers for REST APIs … November 17, 2026", 비교 페이지 "Choose REST APIs if you need … Choose HTTP APIs if you don't need …" | 일치 |
| 7.4 | 사용자가 Cognito로 인증하고 API Gateway와 Lambda를 거쳐 DynamoDB·S3에 접근 | Cognito 개요의 함께 쓰는 흐름 3단계 | 윤문 전 화살표 문장과 같은 대응. 판단 보류(N4) |

### 2.3 헤딩·앵커·구조

헤딩 줄이 윤문 전후로 같으므로 목차·상호 참조 앵커 변화는 없습니다. `validate.py`(앵커 포함)와 `check_parity.py`가 통과했습니다.

### 2.4 교재 대조 문구(R6)

본문(N장·표기 설명·목차 밖)에서 "교재", "슬라이드", "강사 노트", "책에는", "courseware", "slide", "instructor"를 찾았고 나오지 않았습니다. 6.4의 따옴표 인용 부정 구조("…"가 아닙니다)는 윤문으로 없어졌고, 본문에 같은 구조가 더 남아 있지 않습니다. 9.5의 "강의에서 단정적으로 말하기 전에"는 N장 안이고 교재 대조 문구가 아닙니다.

## 3. 기계 검사

```text
$ python3 pipeline/validate.py M02-WebApp_Summary
=== M02-WebApp_Summary.md ===
  통과
=== en/M02-WebApp_Summary.md ===
  통과
2개 대상 검사 완료 · 통과 2 · 실패 0

$ python3 pipeline/check_parity.py M02-WebApp_Summary
=== M02-WebApp_Summary.md (ko ↔ en) ===
  일치
1개 모듈 · 일치 1 · 불일치 0

$ python3 pipeline/check_consistency.py
집계 검사: 불일치 0건
```

앱 빌드와 렌더 검사는 지시대로 돌리지 않았습니다.

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L3 | ko `M02-WebApp_Summary.md:29` | "기술 세부 사항은 여기서 다루지 않습니다." | 윤문 전 "깊은 기술 상세는 여기서 다루지 않고". 한정어 "깊은"이 빠져 범위가 넓어졌습니다. 이 모듈은 6.3 표(실행 시간, 과금 단위)처럼 기술 세부 사항을 다루고, en:29는 "deep technical detail"을 유지해 ko·en 범위가 다릅니다 | "깊은 기술 세부 사항은 여기서 다루지 않습니다. 각 서비스는 이후 모듈에서 하나씩 깊이 다룹니다." |
| 권고 | L3 | en `en/M02-WebApp_Summary.md:275`, ko `:275` | en "Lambda is not always cheaper or simpler." / ko "Lambda가 언제나 더 저렴하고 간단하지는 않습니다." | 윤문 전 ko·en 모두 "근거는 워크로드 특성이지, 'Lambda가 언제나 더 저렴하고 간단하다'가 아니다"라는 이 과정의 선택 이유에 대한 문장이었습니다. 윤문 뒤 Lambda 일반에 대한 주장으로 바뀌었고, en은 `and`가 `or`로 바뀌어 "저렴하지도 간단하지도 않을 수 있다"로 읽혀 ko보다 넓습니다. 안내서(https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-compute-service.html)가 뒷받침하는 범위라 차단으로 올리지 않았습니다 | ko "Lambda가 언제나 더 저렴하고 간단해서 고른 것은 아닙니다." en "The choice does not rest on Lambda always being cheaper and simpler." (선택 이유를 말하는 원래 틀을 살리고 따옴표 인용 부정은 쓰지 않음) |
| 권고 | 문체 | ko `:117`, en `:117` | ko "이후 개발은 이 그림을 따라 진행하며, … **개발자 도구**로 개발을 시작합니다." / en "From here on, you develop by following this picture, and starting with the next module you begin development with the **developer tools** …" | 한 문장에 "개발"이 세 번(ko), develop·development가 두 번(en) 나옵니다. "개발을 따라 진행"도 어색합니다 | ko "이후 과정은 이 그림을 따라 진행하며, 다음 모듈에서는 이 애플리케이션을 만드는 데 필요한 **개발자 도구**부터 다룹니다." en "From here on, the course follows this picture, and the next module starts with the **developer tools** needed to build this application." |
| 권고 | 문체 | en `:39` | "This module sets only the whole picture." | "set a picture"는 영어에서 어색합니다(윤문 전 "just sets the whole picture"도 같은 문제) | "This module gives only the overall picture. The modules below cover the details." |
| 참고 | 문체 | ko 전체 | `risk_score` 2, `risk_band` low, `route_hint` heavy | `protect_markup.py mask`(178개) → `prepare_monolith_input.py --genre report`. heavy는 길이(21,822자) 때문이고 `lexical_tell_count` 4(따라서, 균형). 윤문 전(eed5b97)도 2/low/heavy로 같습니다 | 없음 |
| 참고 | 문체 | en `:224` | "several **AWS Lambda** functions actually drive those CRUD operations" | no-ai-slop의 빈 부사 후보. ko "실제로 구동합니다"를 옮긴 것이라 둘 수 있습니다 | 원하면 "actually" 삭제 |
| 참고 | 문체 | en `:101` | "and the services for each category are in the table below." | 뜻은 맞고 다소 밋밋합니다 | "and the table below lists the services for each category." |
| 참고 | 판단 보류 | ko `:353`, en `:353` | "Pollynotes에서는 사용자가 Cognito로 인증하고 API Gateway와 Lambda를 거쳐 DynamoDB·S3에 접근합니다. 이 경로가 위 흐름에 해당합니다." | 윤문 전 화살표 문장과 같은 대응이라 윤문이 바꾼 사실은 아닙니다. 다만 인용한 흐름 3단계는 앱이 임시 자격 증명으로 S3·DynamoDB에 직접 접근하는 것이고(https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html), Pollynotes처럼 API Gateway·Lambda를 거치는 경로는 같은 페이지의 다른 시나리오("Access resources with API Gateway and Lambda with a user pool")에 더 가깝습니다. Pollynotes가 자격 증명 풀 자격 증명으로 API를 호출하는지는 이 모듈에서 확인할 수 없습니다(9.5도 화살표 방향을 검증하지 못한 항목으로 둠) | 다음 재검증 때 "이 경로가 위 흐름에 해당합니다"를 "위 흐름의 인증 단계를 쓴 뒤 API Gateway와 Lambda를 거칩니다" 수준으로 좁힐지 검토 |

## 5. 검증 불가, 판단 보류

- 검증 불가: 없음. 다시 읽으려 한 8개 출처를 모두 읽었습니다.
- 판단 보류: 7.4 Pollynotes 경로와 Cognito 흐름의 대응(위 표 마지막 행). 윤문 전부터 있던 서술이고 실습 아키텍처를 확인해야 판단할 수 있습니다.
