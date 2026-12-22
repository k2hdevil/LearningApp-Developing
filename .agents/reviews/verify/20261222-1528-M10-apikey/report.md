# M10 2.3절 API 키 문장 추가 검증 (바뀐 절만)

## 1. 대상, 범위, 기준

| 항목 | 내용 |
|---|---|
| 대상 | `webapp/public/content/M10-Gateway_Summary.md`, `webapp/public/content/en/M10-Gateway_Summary.md` 2.3절, `pipeline/facts/citations/M10.json`, `README.md` 수치 |
| 범위 | 바뀐 절만. `git diff 41c5725 b934d83`(추가된 문장 ko·en 각 1, 출처 줄 1, citations 1건, README 수치 3곳) |
| builder 보고서 | `.agents/tasks/builder/20261222-1526-M10-apikey-sentence.md` |
| 기준 커밋 | `c7c41dc` (`git log -1`, 검증 시점 HEAD. builder 커밋 `b934d83`, 보고서 수정 `c15194f` 이후) |
| 다시 읽은 출처 | 2건, 모두 tier1 MCP `read_documentation`: `api-gateway-api-usage-plans.html`(전체), `http-api-vs-rest.html`(머리말~API management 절) |

## 2. 판정

**PASS** (차단 0, 권고 0, 참고 3)

## 3. 기계 검사

```text
python3 pipeline/validate.py M10-Gateway_Summary
=== M10-Gateway_Summary.md ===  통과
=== en/M10-Gateway_Summary.md ===  통과
2개 대상 검사 완료 · 통과 2 · 실패 0

python3 pipeline/check_parity.py M10-Gateway_Summary
=== M10-Gateway_Summary.md (ko ↔ en) ===  일치
1개 모듈 · 일치 1 · 불일치 0

/usr/local/bin/python3 pipeline/check_consistency.py
집계 검사: 불일치 0건
```

앱 빌드·렌더 검사는 지시대로 돌리지 않았습니다.

## 4. 확인 항목별 결과

### (1) 문장이 문서 범위를 넘는지

추가된 문장(ko·en 136행)을 원문과 한 구절씩 대조했습니다.

| 본문 구절 | 원문 (api-gateway-api-usage-plans.html) | 판정 |
|---|---|---|
| 표의 API 키는 사용량 계획이 클라이언트를 식별하는 값 | "What are usage plans and API keys?": "The plan uses API keys to identify API clients and who can access the associated API stages for each key." | 일치. `http-api-vs-rest.html` API management 표의 "API keys" 행이 바로 이 페이지로 연결되므로 "표의 API 키"가 가리키는 대상도 맞습니다 |
| API 액세스를 제어하는 인증·권한 부여에 API 키를 쓰지 말라고 안내 | "Best practices…" Important: "Don't use API keys for authentication or authorization to control access to your APIs." | 일치. 금지 강도("Don't" = "쓰지 말라")가 같고 "API 액세스를 제어하는"이라는 한정도 그대로 옮겼습니다 |
| 액세스 제어에는 IAM 역할, Lambda 권한 부여자, Amazon Cognito 사용자 풀을 쓰라고 함 | "Instead, to control access to your API, use an IAM role, a Lambda authorizer, or an Amazon Cognito user pool." | 일치. 세 수단 모두 원문과 같고 더하거나 뺀 것이 없습니다 |

문장은 "문서는 …라고 안내" 형태로 출처에 귀속되어 있고, "항상", "반드시", "AWS 권장" 같은 확대 표현이 없습니다. 최대 표현이 문서보다 강한 곳은 없습니다(L1·L3 해당 없음).

원문 개요 절은 "You can use API keys together with Lambda authorizers, IAM roles, or Amazon Cognito to control access"라고도 씁니다. 추가 문장은 이 구절을 옮기지 않았지만, 이 문장은 "API 키 단독으로 인증 수단이 되지 않는다"는 범위만 말하므로 원문과 모순되지 않습니다. 이 구절은 같은 문서 N.4(9.4) "API 키와 액세스 통제" 행(ko·en 1398행)에 이미 있습니다.

### (2) 출처 줄·citations·ko·en 의미

- 출처 줄: 2.3절에 `Usage plans and API keys for REST APIs in API Gateway` 출처 줄이 ko·en 140행에 같은 URL로 추가되었고, 문서 제목이 실제 페이지 H1과 같습니다. 7.6절이 같은 URL을 쓰는 형식과도 같습니다.
- citations `apikey-not-for-authn-authz`: `claim`의 인용("Don't use API keys for authentication or authorization to control access to your APIs"), 여러 API 공유 위험, 대체 수단 세 가지, 개요 절의 "식별"·"함께 사용 가능" 서술이 모두 다시 읽은 원문과 같습니다. `url`, `fetched_with: mcp`, `section`(두 절 제목)이 맞고 게이트 7·10번을 통과했습니다. 본문 문장과 `claim`이 어긋나지 않습니다(L7 해당 없음).
- ko·en 의미: 두 문장의 주어, 금지 대상(인증·권한 부여 / authentication or authorization), 한정("API 액세스를 제어하는" / "to control access to your APIs"), 대체 수단 세 가지와 순서, 7.6절 상호 참조가 같습니다(L6 해당 없음). en 문장에 본문 em dash가 없습니다.

### (3) README 수치

`check_consistency.py` 불일치 0건. 직접 세어 본 값도 맞습니다. M10 citations는 60건이고 전체 949건, 출처 인용은 로케일별 977건(2.3절 출처 줄 1건 증가)입니다.

### (4) 같은 절의 기존 문장과의 충돌·중복

- 2.3절 안에서 충돌하는 문장은 없습니다. 108행·123행 표의 "API 키" 행은 REST API만 지원한다는 기능 대조이고, 추가 문장은 그 API 키의 성격만 덧붙입니다(C8 해당 없음).
- 같은 절 안의 중복은 없습니다. 같은 사실은 7.6절 경고 표(1178행)와 N.4 행(1398행)에 있으며, 추가 문장은 한 문장으로 줄이고 7.6절 상호 참조를 달았습니다. 7.6절이 실제로 그 경고를 담고 있습니다(C7 해당 없음). 사용자 질문(메시지 6)에 답하려고 넣은 문장이라 아래 참고로만 적습니다.

## 5. 발견 표

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 참고 | R3 | `M10-Gateway_Summary.md:136`, `en/…:136` (같은 사실: 1178, 1398) | "문서는 API 액세스를 제어하는 인증·권한 부여에 API 키를 쓰지 말라고 안내하며…" | 같은 파일 7.6절 표, N.4 표 | 유지. 한 문장이고 7.6절 참조가 있어 반복 비용이 작습니다. 사용자 질문에 2.3절에서 바로 답하는 용도입니다 |
| 참고 | 기록 중복 | `pipeline/facts/citations/M10.json` `apikey-not-for-authn-authz` | 기존 `usage-plans-api-keys`와 같은 URL·같은 두 절, 같은 모범 사례 문장 | 같은 파일 `usage-plans-api-keys` claim | 고치지 않아도 됩니다. 불일치는 아니고 기록이 한 건 더 있을 뿐입니다. 근거 건수(949)는 README와 맞습니다. 정리한다면 다음 재집계 때 기존 항목 하나로 합치고 README 수치를 같이 맞춥니다 |
| 참고 | 판단 보류 (L6 후보, 범위 밖) | `M10-Gateway_Summary.md:104` ↔ `en/…:104` | ko "문서는 **필요한 기능 유무로 고르라**고 안내합니다" / en "The documentation **does not recommend one over the other**; it tells you to choose based on which features you need." | `http-api-vs-rest.html` 머리말("Choose REST APIs if you need features such as… Choose HTTP APIs if you don't need…") | 이번 커밋에서 바뀐 문장이 아닙니다. en 앞 구절은 원문에 그대로 있는 문장이 아니고 ko에는 없습니다. 영어 윤문 때 ko에 맞춰 "it tells you to choose based on which features you need"만 남기는 것을 검토합니다. builder 보고서 6절도 같은 점을 적었습니다 |

## 6. 검증 불가, 판단 보류

- 검증 불가: 없음.
- 판단 보류: 5장 세 번째 행(2.3절 첫 문단 ko·en 차이). 수치·부정/긍정이 다른 사실 불일치로 보기는 어렵고 이번 변경 범위 밖이라 등급을 올리지 않았습니다.
