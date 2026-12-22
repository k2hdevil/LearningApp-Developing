# M10 내용 추가: API 키는 인증·권한 부여 수단이 아니다 (2026-12-22)

## 1. 대상, 작업 종류, 커밋
- 대상: M10-Gateway_Summary.md (ko·en), pipeline/facts/citations/M10.json, README 숫자 줄
- 작업 종류: 내용 추가 (사용자 결정). 기준 커밋 153a31e
- 커밋: 아래 "커밋" 줄 참조

## 2. 근거 확인 (실제 조회)
`https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html` 을 MCP `read_sections` 로 읽었습니다.
- "Best practices for API keys and usage plans" 의 Important: "Don't use API keys for authentication or authorization to control access to your APIs." 사용량 계획 하나에 API 가 여럿이면 한 API 의 유효한 키로 모든 API 에 접근할 수 있고, 대신 IAM 역할·Lambda 권한 부여자·Amazon Cognito 사용자 풀을 쓰라고 합니다.
- "What are usage plans and API keys?" 개요 절: 사용량 계획은 API 키로 클라이언트를 식별하고, API 키를 Lambda 권한 부여자·IAM 역할·Cognito 와 함께 액세스 제어에 쓸 수 있다고 씁니다.
- 문서가 그렇게 말하므로 문장을 추가했습니다.

## 3. 바뀐 내용
- ko·en 2.3절(REST API와 HTTP API를 고르는 기준) 비교표 뒤, 출처 줄 앞에 문장 하나씩. 새 헤딩·표·소절 없음(앵커 불변). 7.6절로 가는 상호 참조 링크 포함.
  - ko: "표의 API 키는 사용량 계획이 클라이언트를 식별하는 값입니다. 문서는 … 쓰지 말라고 안내하며, 액세스 제어에는 IAM 역할, Lambda 권한 부여자, Amazon Cognito 사용자 풀을 쓰라고 합니다(7.6절)."
  - en: 같은 내용. em dash 없음.
- 2.3절 출처 줄에 사용량 계획 문서 URL 추가(ko·en 같은 URL 집합).
- citations: M10.json 에 `apikey-not-for-authn-authz` 1건 추가(mcp, verified/rechecked 2026-12-22, confirmed). 58→... 전체 949건(전: 948건 기준 README).
- README: 숫자 3곳만 변경(본문 1,952→1,954건, 로케일별 976→977건, citations 948→949건). 다른 줄은 건드리지 않음.

## 4. 이미 있던 같은 취지의 서술 (중복 판단)
7.6절 표 "API 키를 인증·권한 부여에 쓰지 마세요" 행과 N.4(9.4) "API 키와 액세스 통제" 행에 같은 내용이 이미 있습니다. 2.3 의 문장은 한 문장으로 줄이고 7.6절로 연결해 중복을 최소화했습니다. deprecations 는 변경하지 않았습니다.

## 5. 검사 결과
- validate.py M10-Gateway_Summary: ko·en 통과
- check_parity.py M10-Gateway_Summary: 일치
- check_consistency.py(/usr/local/bin/python3): 불일치 0건 (README 수정 전에는 3건)
- npm run build, check:render: 지침대로 실행하지 않음

## 6. content-verifier 에게
- 확인 부탁: M10 2.3절 마지막 문장과 출처 줄(ko·en), citations `apikey-not-for-authn-authz`.
- 참고(고치지 않음): 2.3절 첫 문단이 ko 는 "문서는 필요한 기능 유무로 고르라고 안내합니다", en 은 "The documentation does not recommend one over the other; it tells you to choose…" 로 문장 수준에서 차이가 있습니다. parity 는 통과합니다. 이번 작업 범위 밖이라 그대로 뒀습니다.

## 7. 사용자 확인이 필요한 것
없음.
