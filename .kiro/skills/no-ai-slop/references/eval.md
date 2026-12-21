# No AI slop eval (Developing on AWS 영어판)

업스트림 eval.md(`upstream/eval.md`)를 이 프로젝트용으로 고친 것이다. 편집한 절마다 pass/fail로 답한다. 하나라도 fail이면 고치고 다시 검사한다. "writer"는 사이트의 단일 문체로 읽고, "draft"는 영어 번역본의 절이다.

detect 요청이면 찾은 패턴마다 인용한 줄과 짧은 수정안이 있고, 다시 쓰거나 점수를 매기거나 AI가 썼다고 단정하지 않았는지만 본다.

## 이 프로젝트의 불변 조건 (업스트림에 없음, 먼저 확인)

1. 마스크 상태에서 `protect_markup.py check`가 exit 0인가(자리표시자 유실·중복 없음)?
2. `pipeline/check_parity.py`가 한국어본과의 구조 차이 0을 보고하는가(헤딩, 표 행·열, 코드 블록, 출처 URL, 🆕/🔄, 본문 링크)?
3. 숫자, API 이름, 기본값, 한도, 날짜, 지원 상태, 조건, 부정·긍정, 인과가 바뀌지 않았고 한국어본에 없는 사실이 더해지지 않았는가?
4. 서비스·기능 이름이 인용한 AWS 문서 표기와 같고, 같은 개념에 다른 단어를 쓰지 않았는가?
5. 출처 줄(`> — Source:`)이 그대로이고, 본문에는 em dash가 없는가?
6. 출처 없는 주장은 지우거나 바꾸지 않고 보고서에 표시했는가?
7. 문장을 길이 때문에 쪼개거나 합치지 않았는가(사용자 원칙: 길이 제한 없음, 자연스러운 표현 우선)?
8. 줄임말(don't, it's)이 없는가?

## Editing principles
1. Does the edit preserve the Korean source's point without adding claims, examples, stats, quotes, or opinions?
2. Does it keep the site's single register (second person, can/may/must/should following the Korean modality, no contractions)?
3. Does it leave sentences that are already plain technical English alone?
4. Is the amount of cutting proportional to the actual slop (a "no change needed" section is a valid result)?
5. Does each section lead with what the reader needs, with the Notation block and table captions untouched?
6. Do sentences earn their place, with concrete facts, protected details, and direct verbs where the text supports them?
7. Does every generic sentence pass the portability test, or did the Korean source have content there?
8. Does the text use active voice with named actors where the Korean implies one?
9. Are genuinely tangled sentences fixed without splitting for length alone?

## Words to cut
1. Are banned words, filler phrases, often-empty adverbs, and the translation-specific additions (`Please`, `be sure to`, `make sure that`, `it should be noted that`) removed unless quoted?

## Patterns to cut
1. Are binary contrasts, negative listings, rhetorical setups, and throat-clearing openers removed (except contrasts the Korean source states as two facts)?
2. Are faux-insight setups, colon reveals (outside template labels), superficial analysis, fake-strong verbs, synonym cycling, dramatic fragments, and robotic rhythm fixed?
3. Are importance puffery and weasel attribution replaced with plain facts, or flagged in the report when no source exists?
4. Is interpretive metadiscourse removed, except real cautions the Korean source states?
5. Are fake-profound kickers and summary-recap endings cut, without cutting warnings, source lines, or cross-references?
6. Is decorative mid-sentence bold that the Korean source lacks removed, while headings, 🆕/🔄, lists, tables, and bold label lines were left alone?
7. Are em dashes absent from prose (source lines excepted)?

## Final read
1. Does the section avoid robotic symmetry and stacked punchy fragments (step lists excepted)?
2. Would a sharp colleague find it natural when read aloud?
3. Does the report include the edited copy path, the What changed list, the flagged items, and the diff HTML?
4. For detect requests, does the response name each pattern with a quoted line and a short fix, without rewriting, scoring, or claiming AI authorship?
