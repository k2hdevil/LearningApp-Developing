# M03 윤문 검증 보고 (바뀐 절만)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M03-Environment_Summary.md`(ko), `webapp/public/content/en/M03-Environment_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증). `git diff eed5b97 3dc2964 -- 두 M03 파일`에 나온 줄 전부(ko 26곳, en 18곳)와 그 줄이 속한 절 |
| 기준 커밋 | 윤문 전 `eed5b97`, ko 윤문 `c654f94`·`f73ae90`, en 윤문 `3dc2964`. 검증 시점 HEAD `5a3ce04`(M03 파일의 마지막 변경은 `3dc2964`) |
| builder 보고서 | `.agents/tasks/builder/20261222-1248-M03-polish.md`, 비교 HTML `.agents/reviews/humanize/M03/ko.html`·`en.html` |
| 다시 읽은 출처 | 7건. 사실을 담은 변경 줄이 기대는 페이지를 모두 읽었습니다: Boto3 Resources, Boto3 Error handling, Amazon Q Developer IDE plugins end of support, What is AWS Cloud9?, New features and changes in the AWS CLI version 2, Configuration and credential file settings in the AWS CLI, AWS overview 백서의 ML·AI 페이지(Kiro). 모두 tier1이고 `@aws-docs` MCP로 읽었습니다. 표현만 바뀐 줄(8.4 이유 열, 6.1, 5.1 등)은 사실이 그대로인지 diff로 대조했습니다 |

## 2. 판정

**PASS** (차단 0, 권고 3, 참고 5, 판단 보류 1)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M03-Environment_Summary` | 통과 2 · 실패 0. 경고는 지원 종료 항목 등장 알림(ko·en 각 8건: JavaScript v2, Java 1.x ×5, Go V1, .NET 3.x)으로, 윤문 전과 같은 목록입니다 |
| `python3 pipeline/check_parity.py M03-Environment_Summary` | 일치(1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사: 불일치 0건 |

### 사실 보존 대조 (eed5b97 → 3dc2964)

| 항목 | ko | en |
|---|---|---|
| URL 집합(링크 목표 전체) | 같음 | 같음 |
| 코드 블록 | 같음 | 같음 |
| 인라인 코드 | 같음 | 같음 |
| 헤딩(앵커) | 같음 | 같음 |
| 출처 줄 | 같음 | 같음 |
| 🆕·🔄 개수 | 같음 | 같음 |
| 그림 링크·alt | 같음 | 같음 |
| 표 행 수 | 같음 | 같음 |
| 숫자 | 사라진 것 없음. 더해진 것은 확인일 `2026년 12월 22일` 2곳 | 사라진 것 없음. 더해진 것은 확인일 `December 22, 2026` 2곳과 `Cloud9`의 `9`(850행 "a new Cloud9 environment") |

변경 줄을 하나씩 본 결과는 다음과 같습니다.

| 줄 | 변경 | 사실 영향 |
|---|---|---|
| 191 | "요약하면 … + … +" → "정리하면 …이 이점입니다" (en "In short:" → "The benefits come down to") | 없음 |
| 263 | 🔄 상자에 "2026년 12월 22일 확인한 문서 기준으로" 추가 | 없음. Boto3 Resources 원문 "Customers can find access to newer service features through the client interface"와 맞고, citations `boto3-resource-interface`의 `rechecked_on: 2026-12-22`와 날짜가 같습니다 |
| 271, 282 | 코드 캡션의 대시를 콜론으로 | 없음 |
| 365 | "어느 버전을 설치하는지가 중요합니다" → "설치하는 AWS CLI 버전에 따라 동작과 기능이 달라집니다" | 없음. CLI v2 페이지가 "new features and changes in behavior between AWS CLI version 1 and AWS CLI version 2"를 다루므로 뒷받침됩니다 |
| 475 | 이항 대조 제거 | 없음 |
| 559 | "따라서"→"그래서", 명사구 정리 (en "built into" → "assumed to live on") | 없음(한정어 문제는 윤문 전부터 있던 것으로 A3에 적음) |
| 739 | "별도로 존재한다는 점을 알아 두세요" → "도 있습니다" | 없음. Error handling 원문과 맞습니다 |
| 800, 805 | 주어·서술어 호응 정리 | 없음 |
| 850 (en만) | "Know that … create it anew" → "A lab environment … a new Cloud9 environment" | 없음. ko 850과 같은 뜻이고 Cloud9 원문 "no longer available to new customers"와 맞습니다 |
| 856 | "2026년 12월 22일 확인한 문서는" 추가 | 없음. Q Developer 종료 페이지 원문(April 30, 2027, "explore Kiro to access the latest models and features, including agentic coding, chat and MCP support", "everything you rely on today (inline suggestions, chat, and code generation) is available in Kiro")과 맞습니다 |
| 889 | "AI 에이전트가 지능적으로 작업하도록 … 형성합니다" → "형성해 AI 에이전트의 작업을 이끕니다" | 없음 |
| 910 | 표 셀 안 대시를 콜론으로 | 없음. 셀 수·순서 같음 |
| 1019~1034 | 8.4 "왜 더했는가" 열의 "~더했습니다" 정리 | 없음. 수치(24개월, 6개월, 12개월, 1.44.0, 2026년 8월 26일)와 이름 목록이 그대로입니다 |
| 1039 | 8.5 도입 문장 | 없음 |

### 확인 항목별 결과

- **교재 대조 문구(R6).** N장(976행~), 표기 설명, 목차 밖에서 "교재", "슬라이드", "강사 노트", "책에는", "오해"(en: courseware, slide, instructor note, misconception)를 찾았고 본문에는 없습니다. 따옴표로 교재 문장을 인용해 부정하는 구조도 없습니다.
- **날짜 없는 시점어(L5).** 3.4 boto3 리소스와 6.4 Q Developer의 "최신"은 확인일이 붙었습니다. 남은 "최신"(303·996행 "엔드포인트가 현재 지원하는 최신 버전의 서비스 API", 610·625행 "최신 테이블 정보")은 API 동작을 설명하는 말이라 날짜가 필요하지 않습니다. "최근", "새로운"은 없습니다.
- **헤딩·앵커.** 바뀐 헤딩이 없어 목차와 본문 참조가 그대로입니다. 구조 대응은 `check_parity.py`가 일치로 판정했습니다.
- **영어 본문 em dash.** 코드 블록과 출처 줄을 빼면 남은 em dash는 표의 빈 칸 표시(`| — |`)뿐입니다. 금지어 목록의 단어와 줄임말은 없습니다.
- **한국어 점수.** `protect_markup.py mask` 뒤 `prepare_monolith_input.py`(장르 report): 윤문 전 `risk_band low / score 1`, 윤문 뒤 `low / score 1`, `route_hint heavy`(31,672자라서). 결론 전환어 1→0, 어휘 tell 5→3. `lexical_diversity z=-4.72`는 같은 서비스·API 이름이 반복되는 기술 문서에서 나오는 수치입니다.

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | S-KO(어색함, 접속 반복) | `M03-Environment_Summary.md:263` | "기존 인터페이스는 boto3 수명 주기 동안 계속 동작하지만 2026년 12월 22일 확인한 문서 기준으로 서비스의 최신 기능은 **클라이언트 인터페이스**로 제공됩니다." | 앞 문장도 "떠올리기 쉽지만"으로 이어져 "~지만"이 두 번 연달아 나오고, 확인일이 절 사이에 끼어 어느 서술에 걸리는지 흐립니다. https://docs.aws.amazon.com/boto3/latest/guide/resources.html | "기존 인터페이스는 boto3 수명 주기 동안 계속 동작합니다. 2026년 12월 22일 확인한 문서 기준으로 서비스의 최신 기능은 **클라이언트 인터페이스**로 제공됩니다." 사실은 바뀌지 않습니다. en도 같이 맞춥니다 |
| 권고 | S-EN(쉼표 겹침) | `en/M03-Environment_Summary.md:263` | "The existing interface keeps working for the boto3 lifecycle, but, as of the documentation checked on December 22, 2026, the latest service features are delivered through the **client interface**." | "but," 뒤에 삽입구가 이어져 쉼표가 네 개 겹칩니다 | "The existing interface keeps working for the boto3 lifecycle. As of the documentation checked on December 22, 2026, the latest service features are delivered through the **client interface**." |
| 권고 | L3(한정어 누락, 윤문 전부터) | `M03-Environment_Summary.md:559`, `en/…:559` | "오류와 재시도를 처리하는 복원력은 클라이언트 측에 있다고 가정합니다" / "error and retry resilience is assumed to live on the client side" | 원문 대장 `pipeline/extracted/M03.txt:680` "오류 및 재시도를 처리하는 **일부** 복원력이 클라이언트 측에 구축되어 있다고 가정합니다". "일부"는 `eed5b97`에서 이미 빠져 있었고 윤문이 만든 문제는 아닙니다. 다만 이 줄을 윤문이 고쳤으므로 함께 적습니다. en은 "built into"를 "live on"으로 바꿔 원문의 "구축되어"에서 한 걸음 멀어졌습니다 | ko "오류와 재시도를 처리하는 복원력 일부가 클라이언트 측에 구축되어 있다고 가정합니다", en "and some error and retry resilience is assumed to be built into the client side" |
| 참고 | S-EN | `en/M03-Environment_Summary.md:214`, `:916` | "Worth knowing:" | no-ai-slop의 "it's worth noting" 계열에 가깝습니다. ko "알아 둘 점:"과 1:1 라벨이라 builder가 남겼습니다 | 고친다면 "Notes:" 정도. 그대로 두어도 됩니다 |
| 참고 | S-EN/S-KO | `en/…:191`, `M03-…:191` | "The benefits come down to **familiar tools, efficiency, and consistency.**" | 표 뒤에 붙는 요약 줄입니다. 강의 슬라이드의 세 단어 정리를 옮긴 것이라 남겨도 됩니다 | 없음 |
| 참고 | R3(윤문 범위 밖) | `en/M03-Environment_Summary.md:121` | "Note that the status code is on the response's start line, not in the request headers." | 바로 앞 문장과 같은 사실을 되풀이합니다. 이번 윤문이 건드리지 않은 줄입니다 | 윤문 다음 회차에서 한 문장으로 합칠지 검토 |
| 참고 | S-KO | `M03-Environment_Summary.md:1027~1033` | "…설명하려고 더했습니다", "…놓치므로 더했습니다" 등 5행 | builder가 리듬을 섞으려고 일부러 남긴 행입니다. en 같은 행도 "Added…/so we added it"으로 같습니다 | 없음 |
| 참고 | 점수 | ko 전체 | `risk_band low / score 1` (윤문 전과 같음) | `prepare_monolith_input.py` | 없음 |

## 5. 검증 불가, 판단 보류

### 검증 불가

없음. 다시 읽으려던 출처 7건을 모두 읽었습니다.

### 판단 보류

| 파일:줄 | 인용 | 보류 이유 | 제안 |
|---|---|---|---|
| `M03-Environment_Summary.md:28`, `en/…:28` | "그중 실무에서 가장 많이 쓰는 AWS SDK와 AWS CLI" / "the AWS SDKs and the AWS CLI that you use most in practice" | builder가 "출처 없는 주장"으로 표시한 줄입니다. 원문 대장(`pipeline/extracted/M03.txt`)에 "가장 많이 쓴다"는 서술이 없고 1장에 출처 줄도 없습니다. 다만 모듈 개요의 안내 문구이고 이번 윤문이 바꾼 줄이 아니어서, 근거 없는 단정(R4)으로 올릴지는 판단을 미룹니다 | "그중 이 모듈이 자세히 다루는 AWS SDK와 AWS CLI" / "the AWS SDKs and the AWS CLI, which this module covers in detail" |
