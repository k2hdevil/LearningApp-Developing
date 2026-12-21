---
name: module-consistency-review
description: >-
  Developing on AWS 정리 자료의 문서 사이 일관성을 점검한다. 각 모듈의 '교재 대비 변경 사항'
  장과 facts/deprecations/MNN.yaml 의 대응, M16 집계 표와 각 모듈의 건수, README 수치,
  ko·en 구조 대응, 내비게이션 제목과 H1, 문서 안 상호 참조와 검증일 표기가 서로 맞는지 본다.
  "일관성 검토", "집계 확인", "M16 다시 맞추기", "README 수치 확인", "ko en 대응 확인" 요청에
  쓴다. content-verifier 가 쓰며, 외부 사실 대조는 fact-check 가 맡는다.
---

# 모듈 일관성 리뷰

문서 **사이에서** 맞지 않는 곳을 찾는다. 주장이 AWS 문서와 맞는지는 `fact-check`가 본다. 게이트(`pipeline/validate.py`)가 이미 잡는 것(앵커, 펜스, 출처 누락, 도메인)은 다시 보지 않는다.

## 먼저 돌리는 스크립트

```bash
python3 pipeline/check_parity.py            # ko·en 구조: 헤딩, 표, 코드 블록, 출처 URL, 링크, 🆕/🔄
python3 pipeline/check_consistency.py --stats   # README 수치, M16 2.1 표 ↔ deprecations 건수
```

두 스크립트의 불일치는 그대로 발견 목록에 옮긴다(코드 C1, C2).

## 사람이 보는 항목

| 코드 | 찾는 것 | 확인 방법 |
|---|---|---|
| C1 | ko·en 구조 불일치 | `check_parity.py` 결과 |
| C2 | 집계 수치 불일치 | `check_consistency.py` 결과 |
| C3 | N장 ↔ deprecations 대응 | `deprecations/MNN.yaml`의 항목마다 모듈의 `N. 교재 대비 변경 사항` 표에 행이 있는지, 반대로 표의 행마다 YAML 항목이 있는지. 상태와 절이 맞는지(`incorrect`→N.1, `changed`→N.2, `discouraged`·`ended`→N.3) |
| C4 | M16 ↔ 모듈 서술 | M16이 옮겨 적은 항목의 날짜·대체 수단·상태가 원래 모듈 문서와 같은지 |
| C5 | 검증일 표기 | 모듈 문서 `표기 설명`의 검증일, `citations/MNN.json`의 `verified_on`, `deprecations/MNN.yaml`의 `verified_on`, README의 검증일이 서로 맞는지. 재검증 뒤에는 `rechecked_on`의 최댓값과 비교한다 |
| C6 | 제목 | `navigationTree.js`의 `title.ko`·`title.en`이 각 문서의 H1과 같은 모듈명인지, README 모듈 표와 같은지 |
| C7 | 상호 참조 | "모듈 N 참조", "[3.2절]" 같은 참조가 가리키는 모듈·절이 실제로 그 내용을 담고 있는지(앵커가 살아 있는 것은 게이트가 본다. 여기서는 내용이 맞는지 본다) |
| C8 | 문서 안 모순 | 같은 문서 안에서 한 사실(수치, 기본값, 날짜)을 두 곳에서 다르게 쓴 곳 |

## 보고

발견마다 `파일:줄`(양쪽), 코드, 두 곳의 서술, 어느 쪽이 맞는지(근거 파일 기준), 제안을 적는다. 어느 쪽이 맞는지 근거 파일로 정할 수 없으면 "판단 보류"로 두고 `fact-check` 감사 대상으로 넘긴다.

심각도는 `content-verifier` 에이전트 문서의 기준을 따른다. C1·C2·C3·C8은 `차단`, C4~C7은 보통 `권고`다.
