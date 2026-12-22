# M12 다이어그램 변환(D4) 검증

## 1. 대상·범위
- 대상: M12 `M12-Access_Summary.md` (ko·en), 그림 `m12-user-pool-identity-pool-flow.{ko,en}.png`, 소스 `pipeline/diagrams/src/m12-user-pool-identity-pool-flow.py`
- 범위: 바뀐 절만(3.3절 그림 교체). 검사 코드 L8·L9·R9. 이 모듈의 다른 재검증 내용은 보지 않았습니다.
- 기준 커밋: `cc368a9` (builder 변환). ASCII 원본: `3b44f36`(builder 보고서의 변환 직전 커밋). `cc368a9`의 부모는 `968950c`(M13 커밋)이지만, `git diff 3b44f36 cc368a9^`에서 M12 ko·en 파일 변경이 없어 원본은 같습니다.
- 다시 읽은 출처 수: 0. 이번 변경은 그림 교체뿐이고 출처 줄·citations는 바뀌지 않았습니다. 그림 라벨은 3.3절 단계 표(같은 절의 출처 `authentication-flow.html`이 뒷받침)와 대조했습니다.
- builder 보고서: `.agents/tasks/builder/20261222-1102-M12-diagrams.md`

## 2. 판정
**PASS** (차단 0, 권고 1, 참고 2)

## 3. 기계 검사
| 명령 | 결과 |
|---|---|
| `python3 pipeline/validate.py M12-Access_Summary` | ko 통과, en 통과 (2개 대상 · 통과 2 · 실패 0) |
| `python3 pipeline/check_parity.py M12-Access_Summary` | 일치 (1개 모듈 · 일치 1 · 불일치 0) |
| 이미지 참조 형식 | ko `![…](/diagrams/m12-user-pool-identity-pool-flow.ko.png)`, en `…en.png`. 설명(alt) 있음, 접미사 맞음, 파일 존재(ko 789×1661, en 801×1661) |

`check_consistency.py`는 이번 범위(그림)와 관계없고 다른 모듈 작업이 병렬로 도는 중이라 돌리지 않았습니다.

## 4. 발견

### L8 대조 결과 (차단 없음)
| 항목 | ASCII 원본(`3b44f36` 246~259행) | 본문 3.3절 | 그림(ko / en) | 판정 |
|---|---|---|---|---|
| 노드 1 | 사용자 | 단계 1 "앱 사용자" | 사용자 / User (Users 아이콘) | 일치 |
| 노드 2 | 사용자 풀 ---- ID / Access / Refresh 토큰 발급 | 단계 1 "OAuth 2.0 토큰(ID · Access · Refresh)" | 사용자 풀, ID · Access · Refresh 토큰 발급 / User pool, Issues ID / Access / Refresh tokens (Cognito 아이콘) | 일치 |
| 노드 3 | 자격 증명 풀 ---- 임시 AWS 자격 증명 발급 (1시간 유효) | 단계 2 "임시 AWS 자격 증명으로 교환", 단계 3 "1시간 유효" | 자격 증명 풀, 임시 AWS 자격 증명 발급 (1시간 유효) / Identity pool, Issues temporary AWS credentials (1 hour) (Cognito 아이콘) | 일치 |
| 노드 4 | AWS 서비스 (Amazon S3 / Amazon DynamoDB 등) | 단계 3 "Amazon S3 · Amazon DynamoDB 같은 AWS 서비스" | 아이콘 없는 상자, 같은 문구 | 일치 |
| 간선 ① | 사용자 → 사용자 풀, (1) 로그인 | 단계 1 | 아래 방향, ① 로그인 / ① Sign in. 소스 `user >> … >> user_pool` | 일치 |
| 간선 ② | 사용자 풀 → 자격 증명 풀, (2) ID 토큰 제시 (GetId -> GetCredentialsForIdentity) | 단계 2 (enhanced 흐름의 `GetId` → `GetCredentialsForIdentity`) | 아래 방향, ② ID 토큰 제시 (GetId → GetCredentialsForIdentity). 소스 `user_pool >> … >> identity_pool` | 일치 |
| 간선 ③ | 자격 증명 풀 → AWS 서비스, (3) 자격 증명으로 호출 | 단계 3 | 아래 방향, ③ 자격 증명으로 호출 / ③ Call with credentials. 소스 `identity_pool >> … >> aws_services` | 일치 |
| ko·en 구조 | — | — | 소스에 언어 분기가 없고 모든 라벨이 `bi()`/`s.node(ko, en)`. PNG 두 장 모두 노드 4·간선 3, 같은 배치 | 일치 |
| 본문에 없는 관계 | — | — | 없음 | — |

### 발견 표
| 등급 | 코드 | 파일:줄 | 인용 | 근거 | 제안 |
|---|---|---|---|---|---|
| 권고 | L9 | `webapp/public/diagrams/m12-user-pool-identity-pool-flow.{ko,en}.png` (소스 `pipeline/diagrams/src/m12-user-pool-identity-pool-flow.py:23-25`) | 간선 라벨 "① 로그인"/"① Sign in", "(GetId → GetCredentialsForIdentity)", "③ 자격 증명으로 호출"/"③ Call with credentials" | PNG를 잘라 3배 확대해 봤습니다. ko·en 모두 ①·③의 원 테두리 왼쪽과 ② 둘째 줄의 여는 괄호 "("가 세로 간선에 닿아 있습니다. ② 첫째 줄은 떨어져 있습니다. builder 보고서 5장도 "원 숫자가 선에 바로 붙어 보입니다"라고 적었습니다. M03·M04 검증에서도 같은 현상을 권고로 냈습니다 | 키트 코드는 고치지 않고 소스에서 라벨 앞에 공백을 둡니다. 예: `bi("  ① 로그인", "  ① Sign in")`, ②는 두 줄 모두 `"  ② ID 토큰 제시\n  (GetId → GetCredentialsForIdentity)"`처럼 앞에 공백을 둡니다(en도 같게). 다시 렌더한 뒤 ko·en을 잘라 확대해 선과 떨어졌는지 확인합니다 |
| 참고 | R9 | `webapp/public/diagrams/m12-user-pool-identity-pool-flow.en.png` (소스 17행) | "Issues temporary AWS credentials (1 hour)" | ASCII 원본 en "issues temporary AWS credentials (valid 1 hour)", 본문 en 단계 3 "valid for one hour" | 정보 손실은 아니지만 "(1 hour)"만으로는 유효 기간인지 덜 분명합니다. 그림을 다시 렌더할 때 "(valid for 1 hour)"로 맞추면 ko "(1시간 유효)"와도 대응합니다. 폭이 늘어도 TB 배치라 2,200px 안입니다 |
| 참고 | L9 | 같은 PNG | 사용자 풀·자격 증명 풀 아이콘 | 두 노드 모두 Amazon Cognito 아이콘. builder 보고서 "키트에 풀을 구분하는 아이콘이 없음" | 둘 다 Cognito 구성 요소라 아이콘 의미는 맞고, 라벨로 구분됩니다. 고치지 않아도 됩니다 |

## 5. 검증 불가 · 판단 보류

### 검증 불가
없음.

### 판단 보류
| 항목 | 내용 | 의견 |
|---|---|---|
| H1 간선의 출발점(행위자) | 그림은 ②를 사용자 풀 → 자격 증명 풀, ③을 자격 증명 풀 → AWS 서비스로 그려서 풀이 다음 상자를 호출하는 것처럼 읽힐 수 있습니다. 본문 단계 표에서 토큰을 제시하고 서비스를 호출하는 주체는 "앱"입니다 | ASCII 원본과 같은 구조이고, 그림 바로 뒤 문장도 "사용자 풀에서 자격 증명 풀에 넘기는 것은 … ID 토큰"이라고 같은 관점으로 씁니다. 그림이 본문에 없는 관계를 만든 것이 아니어서 L8로 보지 않았습니다. 앱 노드를 더하면 원본에 없던 상자가 생기므로 지금 형태를 유지하는 것을 권합니다 |
| H2 표시 크기 | PNG가 789(801)×1661px로, 노드 4개짜리 그림이 본문 폭에서 세로로 길게 보입니다(맨 위 여백 약 110px 포함). `check:render`의 `그림=n(최소 축소 …%)` 값을 받지 못해 글자 가독성은 판단하지 않았습니다 | 원본 해상도에서 글자는 충분히 읽힙니다. 높이를 줄이고 싶으면 `ranksep="0.9"`를 0.6 정도로 낮춰 다시 렌더하는 방법이 있습니다. 위 L9 권고를 반영할 때 함께 시험해 볼 만합니다 |
| H3 7.4절 text 블록 | 7.4절의 enhanced/basic 호출 순서 text 블록(ko 1431행 부근)은 변환하지 않았습니다 | 이번 범위 밖입니다. 서비스 사이 구조가 아니라 API 호출 순서 두 줄이고 바로 아래 비교 표가 같은 내용을 담으므로 builder 판단에 동의합니다 |

## 6. 검증 메모
- 노드·간선 방향은 PNG 화살표와 소스의 `>>` 세 줄로 대조했습니다(SVG `<title>`은 쓰지 않음).
- R9: ASCII의 정보(토큰 3종, 단계 번호 3개, API 이름 2개, 1시간, S3·DynamoDB 예시)는 모두 그림에 있습니다. 그림 앞 문장 "같은 흐름을 그림으로 보면 이렇습니다." / "The same flow as a diagram:"은 바로 아래 그림을 가리키므로 맞습니다. "위 그림" 같은 참조는 없습니다. 새 번호 목록은 더하지 않았고, 그림의 ①②③은 그림 앞 단계 표 1·2·3과 대응합니다.
- 확대본 `/tmp/m12v-*.png`(10개)는 에이전트 권한 규칙상 `rm`을 쓸 수 없어 지우지 못했습니다. 저장소 밖 임시 파일입니다.
