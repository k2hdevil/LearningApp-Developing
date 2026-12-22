# M17 윤문 검증 보고 (바뀐 절만)

## 1. 대상과 범위

| 항목 | 값 |
|---|---|
| 대상 | `webapp/public/content/M17-AIDLC_Summary.md`(ko), `webapp/public/content/en/M17-AIDLC_Summary.md`(en) |
| 범위 | 바뀐 절만(윤문 검증과 분량 권고 R2·R3·R7·R8 반영 확인). `git diff b355be4 50b88c9 -- 두 M17 파일`에 나온 줄 전부와 그 줄이 속한 H2 장(1, 2, 5, 6, 7, 8, 9장) |
| 기준 커밋 | 윤문 전 `b355be4`, ko 윤문 `8e77932`, en 윤문 `50b88c9`. 검증 시점 HEAD `057b18e`(M17 파일의 마지막 변경은 `50b88c9`) |
| builder 보고서 | `.agents/tasks/builder/20261222-1434-M17-polish.md`, 비교 HTML `.agents/reviews/humanize/M17/` |
| 1차 검증 | `.agents/reviews/verify/20261222-1116-M17/report.md`(PASS, 권고 10건) |
| 다시 읽은 출처 | 12건. 바뀐 장이 인용한 서로 다른 페이지 전부입니다. tier1 1건(AWS Overview 백서 ML·AI 페이지, `@aws-docs` MCP), tier2 11건(`web_fetch`): README, 00-introduction, 01-getting-started, 03-spaces-and-intents, 04-phases-and-stages, 06-agents, 07-interaction-modes, workflow-profiles, harnesses/kiro, v2.12.0 릴리스 페이지, AWS DevOps 블로그 두 편. 바뀐 문장이 기대는 대목(Kiro 정의, 하네스 이름, 약한 모델 경고, 폴더 신뢰, Bedrock 문제 해결 행, 7장 스테이지별 담당·지원 에이전트와 산출물, Infrastructure 프로필, 팀 버전 호환)은 원문 문장과 직접 대조했습니다 |

## 2. 판정

**PASS** (차단 0, 권고 1, 참고 4)

## 3. 기계 검사

| 검사 | 결과 |
|---|---|
| `python3 pipeline/validate.py M17-AIDLC_Summary` | 통과 2 · 실패 0(링크 검사 포함). 경고 없음 |
| `python3 pipeline/check_parity.py M17-AIDLC_Summary` | 일치(1개 모듈 · 일치 1 · 불일치 0) |
| `python3 pipeline/check_consistency.py` | 집계 검사: 불일치 0건 |

### 사실 토큰 대조 (b355be4 → 50b88c9)

| 항목 | ko | en |
|---|---|---|
| 헤딩(앵커) | 같음 | 같음 |
| 출처 줄(47개) | 같음 | 같음 |
| 🆕 개수, H1의 🆕, H1 아래 출처 두 줄 | 같음 | 같음 |
| 코드 블록(언어 태그 포함, 채팅 입력 블록의 `bash`) | 같음 | 같음 |
| 그림 링크·alt | 없음(같음) | 없음(같음) |
| 외부 URL 집합 | 같음 | 같음 |
| 더해진 링크 | 내부 앵커 4개(`#8-…`, `#22-…`, `#23-…`, `#63-…`), 모두 실제 헤딩과 일치(게이트 2번 통과) | 같은 4개(영어 슬러그) |
| 사라진 인라인 코드 | `.kiro`(8장 폴더 신뢰 행, 6.3 1번 항목에 남음), `--harness kiro-ide`·`--harness kiro`·`kiro-v2`(6.4 하네스 이름 행 축약, R8 제안대로) | ko와 같음 |
| 사라진 숫자 | `2.11.4`, 프리뷰 날짜 2026-11-04·2026-11-05(6.4, R8 제안대로), 8장 "릴리스마다 바뀝니다" 행의 `v2.12.0`(표기 설명 넷째 항목과 9.5 마지막 행에 같은 내용이 남음) | ko와 같음 |
| 더해진 숫자 | 절·장 번호(2.2, 2.3, 6.3, 6.5, 3, 8)뿐 | ko와 같음 |
| 표 행 | 196 → 191(8장 −1, 9.4 9행 → 5행) | ko와 같음 |

### 변경 줄별 결과

| 줄(ko·en 같음) | 변경 | 사실 영향 |
|---|---|---|
| 35 | "방법론에서 출발했고 … 이것을 구현합니다" → "방법론을 … 저장소가 구현합니다" | 없음. 00-introduction "It originated from the AWS AI-DLC methodology. This repository implements it natively"의 범위 안입니다 |
| 43 | "이렇습니다" → "다음과 같습니다" | 없음 |
| 200 | 조사 "스테이지가" → "스테이지에" | 없음 |
| 388 | Bedrock 실패 조치 문장 삭제 | 없음. 8장 문제 해결 표 "Amazon Bedrock 접근 실패" 행에 같은 조치가 남고, README Troubleshooting 표("Bedrock access fails / Enable the configured models and verify AWS credentials and region")와 맞습니다 |
| 408 | Kiro 정의 축약, "모듈 3의 6.5절" 참조 추가 | 없음. 백서 원문 "Kiro is an agentic development system from AWS … Kiro is available as an IDE, CLI, and as an autonomous web agent"와 맞습니다. M03 ko·en 873행에 6.5 Kiro 절이 실제로 있습니다(C7 확인) |
| 417 | 약한 모델 경고를 8장 링크로 대체 | 사실은 그대로입니다. 8장 "모델에 따라 의식이 줄어듭니다" 행이 Kiro 가이드 원문("Weaker models skip optional steps (the reviewer pass and the learnings ritual) and may rush gates")을 담습니다. 다만 ko에서 주어가 빠졌습니다(권고 1) |
| 434 | 하네스 이름 행 축약 | 없음. Kiro 가이드·README 원문 "AI-DLC 2.11.3 and earlier … Kiro is --harness kiro-ide … --harness kiro-ide names Kiro on those releases and on this one"과 맞습니다. 빠진 내용은 참고 1에 적었습니다 |
| 446~457 | 7장 산출물 열 삭제, 2.2·2.3절 링크 추가 | 없음. 8개 스테이지의 산출물이 2.2 표(1.3)와 2.3 표(3.4, 4.1~4.5, 4.7)에 원문(Phases and Stages의 Key Artifacts 열)과 같게 남아 있습니다. 담당·지원 에이전트 칸은 바뀌지 않았고 원문 Lead·Supporting 열과 맞습니다 |
| 475 | 폴더 신뢰 행 내용을 6.3절 링크로 | 없음. 6.3 1번 항목이 Kiro 가이드 원문("Trusting lets the folder's .kiro hooks run commands on your machine")을 담고, 행 제목도 남아 있습니다 |
| (삭제) | 8장 "릴리스마다 바뀝니다" 행 | 없음. 표기 설명 넷째 항목("명령·버전·단계 수는 v2.12.0 기준")과 9.5 마지막 행이 같은 내용입니다 |
| 505~509 | 9.4 표 행 합치기 | 없음. 링크 12개(ko·en)가 그대로이고 항목 목록도 같습니다 |
| (삭제) | `---`와 "수고하셨습니다." / "Well done." | 없음 |

### 확인 항목별 결과

- **교재 대조 문구(R6).** ko에서 "교재는", "슬라이드 N", "강사 노트", "책에는", en에서 courseware says, slide N, instructor note를 찾았습니다. 표기 설명과 9장 밖의 본문에는 없습니다.
- **날짜 없는 시점어.** ko "최근·최신·새로운"은 없습니다. en의 `latest`는 설치 스크립트 URL(`releases/latest`)과 백서 URL 경로 안에만 있습니다.
- **헤딩·앵커.** 바뀐 헤딩이 없습니다. 새 내부 링크 4개는 ko·en 슬러그가 각 로케일 헤딩과 맞습니다.
- **조심된 한정어.** "~만", "필요할 때만", "~일 뿐입니다", "할 수 있다고 적습니다" 같은 한정어는 바뀐 줄에서 사라지지 않았습니다. 6.2에서 지운 "선택 단계(optional steps)"라는 한정은 8장 행이 "리뷰어 단계와 학습 의식"으로 같은 범위를 적고 있어 의미 손실이 없습니다.
- **분량 권고(R2, R3, R7, R8).** 1차 검증 보고서의 제안대로 반영됐습니다. R3 제안 중 "Windows PATH 재시작이 5.2·6.3·8장에 세 번" 부분은 반영하지 않았지만, 6.3은 Kiro 전용 안내이고 8장은 README 문제 해결 표를 옮긴 것이어서 남겨도 됩니다(새 지적으로 올리지 않음).

### 문체 잔존 점수

| 로케일 | 도구 | 결과 |
|---|---|---|
| ko | `humanize-korean` `protect_markup.py mask`(보호 343개, 28,654자 → 19,121자) → `prepare_monolith_input.py --genre report` | `risk_score` 1, `risk_band` low, `route_hint` heavy. 윤문 전(`b355be4`)도 `risk_score` 1, heavy입니다. heavy는 길이(15,000자 초과)에서 나온 힌트이고 위험 점수는 낮습니다 |
| en | `no-ai-slop` detect | 금지어, 군더더기 부사·구, 본문 em dash, 줄임말, `make sure`·`ensure`·`please`가 없습니다. 이항 대조 후보는 446행 "AI-DLC is not a methodology only for AWS services. Still, …" 하나이고, 윤문 전부터 있던 문장입니다(1차 검증 판단 보류 L2) |

## 4. 발견

| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | S-KO | `webapp/public/content/M17-AIDLC_Summary.md:417` | "Claude Opus 5.5. 워크플로를 시작하기 전에 채팅 모델을 Opus 5.5로 맞추라고 안내합니다." | 윤문 전에는 앞 문장의 "문서는"이 주어였는데 그 문장을 지우면서 "안내합니다"의 주어가 사라졌습니다. en 417은 "The documentation says to set …"로 주어를 유지해 ko·en 문장이 어긋납니다. 원문: https://github.com/awslabs/aidlc-workflows/blob/v2.12.0/docs/guide/harnesses/kiro.md ("Set the chat model to Claude Opus 5.5 before starting a workflow.") | "Claude Opus 5.5. Kiro 가이드는 워크플로를 시작하기 전에 채팅 모델을 Opus 5.5로 맞추라고 안내합니다."처럼 주어를 넣습니다. en은 "The documentation"을 그대로 두거나 "The Kiro guide"로 맞춥니다 |
| 참고 | R8 | ko·en `:434` | "2.11.3 이하 릴리스는 Kiro에 `--harness kiro-ide`를 씁니다. `kiro-ide`는 v2.12.0에서도 Kiro를 가리킵니다" | 1차 검증 제안 문장 그대로라 지적하지 않습니다. 다만 축약으로 "옛 릴리스에서는 `--harness kiro`가 Kiro CLI (V2)를 가리킨다"는 반대 방향 주의가 빠졌습니다. 6.3 2번 항목이 `aidlc config --harness kiro`를 쓰므로, 2.11.3 이하를 쓰는 독자는 다른 배포를 받게 됩니다. 원문: Kiro 가이드·README(v2.12.0) "Kiro is --harness kiro-ide and Kiro CLI (V2) is --harness kiro" | 문서가 v2.12.0 기준이라 지금 문장으로 충분합니다. 옛 릴리스 사용자를 고려하려면 "그 릴리스에서 `--harness kiro`는 Kiro CLI (V2)를 가리킵니다" 한 문장을 덧붙입니다 |
| 참고 | S-KO | `webapp/public/content/M17-AIDLC_Summary.md:35` | "AWS의 AI-DLC 방법론을 `awslabs/aidlc-workflows` 저장소가 구현합니다." | 목적어를 앞에 둔 어순이라 조금 어색합니다. en 35("The `awslabs/aidlc-workflows` repository implements the AWS AI-DLC methodology.")는 주어가 앞에 옵니다 | "`awslabs/aidlc-workflows` 저장소가 AWS의 AI-DLC 방법론을 구현합니다." |
| 참고 | 기록 | `.agents/tasks/builder/20261222-1434-M17-polish.md` 3장 | "9.4 표 \| 9행을 4행으로 합침" | 실제로는 9행 → 5행입니다(표 줄 196 → 191, 8장 1행과 9.4 4행이 줄어듦). 본문에는 영향이 없습니다 | 보고서 기록만 바로잡습니다 |
| 참고 | 문체 | ko 전체 | `risk_score` 1(low) | 3장 "문체 잔존 점수" 참조 | 조치 필요 없음 |

## 5. 검증 불가, 판단 보류, 범위 밖

- **검증 불가**: 없음. 12개 출처를 모두 읽었습니다.
- **판단 보류**: 이번 윤문에서 새로 생긴 것은 없습니다.
- **범위 밖(1차 검증에서 이월, 이번 윤문이 손대지 않음)**: L7(8장 `AIDLC_SKIP_HUMAN_PRESENCE_GUARD`와 "건너뛴 스테이지에는 게이트도 없습니다"의 출처 Phases and Stages가 8장 출처 줄에 없음), L1(5.4 `kiro-cli --v2`의 "Kiro CLI 2.21.4 이상" 조건 누락, README 원문 "kiro-cli --v2 (Kiro CLI 2.21.4 or later …)"로 이번에도 확인), L3(6.4 수동 복사 조건 등), L2 판단 보류(7장 첫 문장), C7(7장 3.4 행 관련 모듈 `—`). builder 보고서 6장에 적힌 대로 다음 수정 단계에서 다룰 항목이며 이번 판정에는 넣지 않았습니다.
- **작업 흔적**: 점수 계산용 임시 폴더 `_workspace/2026-12-22-020-6513/`(gitignore 대상)이 남아 있습니다. verifier 권한으로는 `rm`이 막혀 지우지 못했습니다. 콘텐츠 파일은 고치지 않았습니다.
