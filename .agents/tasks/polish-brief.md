# 윤문 작업 공통 지침 (builder 용)

묶음 7 이후 모든 모듈의 한국어 → 영어 윤문에 같이 적용합니다. 프롬프트가 대상 모듈과 몇 가지 개별 지시만 적고, 나머지는 이 파일을 따릅니다.

## 먼저 읽을 것
`.kiro/steering/content-rules.md`, `.kiro/steering/agent-delegation.md`(자율 진행, M01에서 나온 지적 패턴 표), `pipeline/HANDOFF-tone-rewrite.md`, `.kiro/skills/humanize-korean/SKILL.md`, `.kiro/skills/no-ai-slop/SKILL.md`, `.agents/tasks/cross-module-notes.md`(내 모듈 몫).

## 순서
1. 한국어 윤문(`humanize-korean`). 경로는 `route_hint`에 따릅니다. 15,000자를 넘으면 절 단위 경로입니다. 진단 결과 지배 패턴이 없으면 절 단위 윤문 대신 지점 수정으로 처리해도 됩니다.
2. 한국어 커밋.
3. 영어 윤문(`no-ai-slop`). 한국어본의 사실과 구조를 1:1로 따르고 AI 문체만 최소로 고칩니다.
4. 영어 커밋.
5. 보고서 `.agents/tasks/builder/<시각>-MNN-polish.md` 와 비교 HTML `.agents/reviews/humanize/MNN/ko.html`, `en.html`.

## 지킬 것
- 사실, 수치, 서비스 이름, 날짜, 부정과 긍정, 한정어, 코드, URL, 출처 줄(`> — 출처:` / `> — Source:`), 🆕🔄 표기, 표 구조, 이미지 링크와 alt, 헤딩 텍스트와 앵커는 그대로 둡니다.
- 사실이 바뀔 것 같은 문장은 윤문하지 않고 원문을 유지합니다.
- 존댓말 `~합니다` 체를 유지합니다.
- N장 대조 표의 사실은 바꾸지 않습니다.
- 헤딩을 바꿔야 하면 ko·en 목차 앵커와 본문 참조를 함께 바꾸고 `check_parity.py`·`validate.py`로 확인합니다.
- 교재를 이름으로 부르는 문구("교재는", "슬라이드 N", "강사 노트", "책에는")가 N장·표기 설명·목차 밖 본문에 남아 있으면 일반 서술로 바꿉니다. 교재 문장을 따옴표로 인용해 부정하는 "흔한 오해" 구조(cross-module-notes 14)는 교재를 이름으로 부르지 않는 일반 서술로 바꾸되 사실은 그대로 둡니다.
- 날짜 없는 "최근", "최신", "새로운"은 시점을 밝히거나 사실 범위만 적는 문장으로 바꿉니다. 사실을 새로 쓰기 위해 문서 확인이 필요하면 바꾸지 않고 보고서에 남깁니다.
- 그림(PNG)은 윤문 대상이 아닙니다. 그림 앞뒤 문장과 alt의 사실은 바꾸지 않습니다.

## 병렬 실행 규칙
- 자기 모듈의 ko·en 파일만 고칩니다. 다른 모듈, README, M16, `source-domains.yaml`은 읽기만 합니다.
- `npm run build`, `npm run check:render`는 돌리지 않습니다.
- `python3 pipeline/validate.py MNN-<이름>` 과 `python3 pipeline/check_parity.py MNN-<이름>` 을 통과시킵니다. `No module named yaml`이 나오면 이전 보고서가 쓴 python 경로를 찾아 씁니다.
- `git add`는 자기 모듈 파일과 자기 `.agents` 산출물만 지정합니다. 한국어·영어를 각각 별도 커밋으로 올립니다. `index.lock`으로 실패하면 5초 쉬고 최대 6번 다시 시도합니다.
- 보고서에는 바꾼 건수, 변경률, 건드리지 않은 문장과 이유, "사실 변경 0" 확인, 기준 커밋(`git rev-parse --short HEAD`, 작업 전)을 적습니다.
- AWS 문서 예시 액세스 키 형태 문자열(`AKIA…` 등)은 보고서에 원문으로 인용하지 않고 5~8번째 문자를 `#`으로 가립니다.
- 로컬 커밋만 하고 push하지 않습니다.
