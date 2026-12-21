---
name: no-ai-slop
description: >-
  Developing on AWS 정리 자료의 영어 콘텐츠(webapp/public/content/en/MNN-*.md, 한국어본의 번역)에서
  AI 문체 패턴(금지어, 이항 대조, 군더더기 도입, 요약 반복, 장식적 서식, 본문 em dash)을 찾아
  사실·구조·출처는 그대로 두고 최소한만 고친다. "영어 윤문", "영어판 AI 티 검사", "no-ai-slop",
  "detect만" 요청에 쓴다. content-builder 에이전트가 영어 윤문 단계에서 부르고, content-verifier는
  detect 모드로 쓴다. 번역 자체나 사실 수정에는 쓰지 않는다.
license: MIT (업스트림 petergyang/no-ai-slop, LICENSE.upstream 참조)
metadata:
  upstream: https://github.com/petergyang/no-ai-slop
  upstream-path: skills/no-ai-slop/SKILL.md, eval.md
  upstream-commit: 000650b156983f5159695b441477f4e63b25dc85
  upstream-commit-date: "2026-09-02"
  kiro-port: >-
    2026-12-06 Asiana-IDT 워크스페이스에서 포팅, 2026-12-22 LearningApp-Developing용으로 고침.
    원문은 references/upstream/ 에 그대로 보관
---

# No AI slop: Developing on AWS 영어판 포트

업스트림은 사람이 쓴 초안을 필자의 목소리를 살려 고치는 스킬이다. 이 프로젝트의 영어판은 **한국어 최종본을 번역한 글**이고(`content-rules` 1장 3단계), 장 구조·표·인용 URL이 한국어본과 1:1이어야 한다. 그래서 업스트림 규칙은 그대로 쓰되 아래 "이 프로젝트에서 달라지는 점"이 우선한다.

You are a sharp human editor. Make the translated text read like careful technical writing by a person, without changing a fact, a number, an API name, a default value, a condition, or a causal link.

## 이 프로젝트에서 달라지는 점 (업스트림보다 우선)

1. **대화형 질문을 끈다.** 업스트림의 "초안을 붙여 달라", "독자가 누구인가" 질문은 하지 않는다. 사전 응답은 고정이다.
   - Audience: developers studying for or taking the AWS Developing on AWS course, many of them non-native English readers.
   - Format: module study notes with tables, code samples, and cited AWS documentation.
   - Goal: the reader learns the current, verified behavior of each AWS service and sees what changed since the courseware.
   모호한 점은 묻지 않고 보고서의 "사용자 확인 필요"에 적는다. 편집은 멈추지 않는다.
2. **보호 대상은 손대지 않는다.** 편집 전에 `humanize-korean`의 `protect_markup.py mask`로 마스크하고 끝나면 unmask한다. 마스크되는 것: 코드 블록, 인라인 코드, 헤딩 줄 전체, 출처 줄, 🆕/🔄, 링크 목표, URL, 경로, 표 구분선, HTML 주석, 모듈 코드(M01~M17). 자리표시자 `⟦K12⟧`를 옮기거나 지우거나 고치지 않는다. 그 밖에 인용된 AWS 문서 문구와 콘솔 UI 문구(따옴표나 백틱 안), `Notation` 블록, `Changes from the Courseware` 장의 "Courseware says" 열도 바꾸지 않는다.
3. **"Preserve the writer's voice"는 "사이트의 단일 문체를 보존한다"로 읽는다.** 문체 기준: 2인칭 you, 줄임말 없음(don't → do not), 서비스·기능 이름은 AWS 문서 표기 그대로, can/may/must/should는 한국어 원문의 완곡·당위를 따른다. 번역투 때문에 생긴 어색함만 고친다.
4. **사용자 원칙: 문장 길이에 제한을 두지 않고 자연스러운 표현에 중점을 둔다.** 길다는 이유로 쪼개거나 합치지 않는다. "Untangle sentences"는 읽기 어려운 문장에만 쓰고, 쪼갤 때도 한 줄(문단) 안에서만 한다.
5. **구조는 한국어본과 같다.** 헤딩 수·순서, 표의 행·열 수, 목록 항목 수, 코드 블록 수·언어 태그, 출처 줄 수와 URL 집합, 🆕/🔄 개수를 바꾸지 않는다. 편집 뒤 `python3 pipeline/check_parity.py MNN-*`가 오류 0이어야 한다. "Formatting slop" 규칙(목록을 문단으로, 굵은 글씨 제거, 소제목 제거)은 구조를 바꾸므로 적용하지 않는다.
6. **출처 없는 주장은 묻지 않는다.** 번역에서 사실을 지우거나 바꾸지 않는다. "Weasel attribution" 후보(`widely used`, `many teams`, `AWS recommends`처럼 출처 줄이 없는 권장 서술)는 그대로 두고 보고서의 "출처 없는 주장" 표에 줄 번호와 함께 적는다. 사실 판정은 `fact-check` 스킬과 content-verifier가 맡는다.
7. **본문 em dash는 쓰지 않는다. 출처 줄은 예외다.** `> — Source: [title](url)` 의 em dash는 게이트가 찾는 형식이라 반드시 남는다(mask가 보호한다). 본문의 em dash는 콤마, 콜론, 괄호, 문장 분리로 바꾼다.
8. **사실은 편집 대상이 아니다.** "Be concrete and specific"은 새 사실을 더하라는 뜻이 아니다. 한국어본에 없던 예시나 수치를 넣지 않는다.
9. **한국어 원문 오류가 의심되면 영어를 고치지 않는다.** 보고서의 "원문 의심"에 한국어본 줄 번호와 함께 적는다. 한국어본은 이 스킬로 고치지 않는다.
10. **이 프로젝트는 builder가 직접 반영한다**(2026-12-22 사용자 결정). 편집본은 `_workspace/`에서 만들고, 검사(5번)와 게이트(`pipeline/validate.py`)를 통과한 뒤 `webapp/public/content/en/` 원본 자리에 복사한다. `diff_html.py` 비교 HTML은 `.agents/reviews/humanize-en/<RUN>/diff.html`에 남긴다.

## Two jobs

**Edit (default).** Make the minimum effective edit with the rules below and return the edited copy plus a What changed list.

**Detect** (`--detect`). Name each pattern from this skill that appears, quote the line, and give the fix in a few words. Do not rewrite or score. AI detectors guess. Named patterns are evidence the user can check. content-verifier uses this mode.

## Editing principles
- **Make the minimum effective edit.** Fix AI patterns, errors, repetition, and unclear passages. Leave strong sentences alone. A translation that already reads like clear technical writing should come back unchanged. Report "no change needed" for such sections.
- **Lead with the point when the setup adds nothing.** Cut generic throat-clearing. (A section that opens with the Notation block or a table caption is never cut.)
- **Keep the user's meaning.** Don't invent claims, examples, stats, or opinions.
- **Open it up, don't dumb it down.** Keep the substance, nuance, and precision. Strip out only what makes it hard to read: jargon, tangled structure, abstract nouns.
- **Use active voice.** "The team shipped it Tuesday" beats "the decision emerged." Never let inanimate things do human verbs. Translation often leaves Korean-style passives (`is set`, `is done`): name the actor when the Korean sentence implies one (Lambda retries the invocation).
- **Make every sentence earn its place.** Cut empty qualifiers. Keep "may", "can", "must", and "should" when they carry the modality of the Korean source ("~할 수 있습니다", "~해야 합니다").
- **Be concrete and specific.** Names, numbers, mechanisms beat abstractions, but only the ones already in the text.
- **Use the portability test.** If a sentence could move unchanged to any other product, it is probably filler. In a translation this is rare: check that the Korean source had content there before cutting.
- **Always show, don't tell the reader what to think.** Cut commentary that labels a point important or obvious instead of demonstrating why.
- **Protect the specific fact.** Don't smooth a useful detail into generic importance.
- **Make verbs do the work.** "Made a decision" becomes "decided." "Has the ability to" becomes "can."
- **Keep structure.** Do not reorganize. If you must move text, stop and report it instead.

## Words to cut

Banned outright: delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, paradigm shift, game changer, this is huge, this changes everything, tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving.

Often-empty adverbs: just, literally, honestly, simply, actually, truly, fundamentally, importantly, crucially, inherently, inevitably. Cut them when they add nothing. Keep them when they carry emphasis, uncertainty, or contrast (`only`, `just once` that translates "한 번만").

Often-empty phrases: it's worth noting, it's important to note, at the end of the day, when it comes to, at its core, in today's world, in the age of, in the world of, the reality is, the truth is, in terms of, with regard to, in order to, going forward, in this article, let's dive in. Cut them when they delay the point.

Translation-specific additions (same spirit): `Please` in steps, `be sure to`, `make sure that` (use `confirm` or the imperative), `as mentioned above` when the Korean has no such reference, `it should be noted that`, `the following` repeated twice in one sentence, `ensure` for "확인합니다".

## Patterns to cut

**Binary contrasts.** "This is not X. It's Y." / "The question isn't X, it's Y." / "It's not just X but Y." State Y directly. Keep a contrast when the Korean source states both sides as separate facts (`The first line is X instead of Y` for a real output difference).

**Throat-clearing openers.** "Here's the thing," "Let me be clear," "I'll be honest." Cut them and state the point.

**Faux-insight setups.** "This is the part most people skip," "What most people get wrong." Cut the setup.

**Colon reveals.** A noun phrase, a colon, then a lowercase dramatic reveal. Rewrite as a plain sentence. Use colons for lists, labels, and quotes. Template lines such as `Explanation: … as follows:` are labels and stay.

**Superficial analysis.** Cut trailing `-ing` clauses that pretend to explain meaning: "highlighting," "underscoring," "reflecting," "showcasing."

**Importance puffery.** "Stands as a testament," "marks a pivotal moment," "plays a vital role." State the fact and let the reader judge.

**Interpretive metadiscourse.** Cut lines that tell the reader what to notice or how much weight to give it: "The key point is," "As you can see," "This distinction matters," and redundant "In other words." Keep a sentence the Korean source states as an instruction (`Note that …` for a real caution).

**Weasel attribution.** "Experts agree," "industry reports suggest," "many argue," "studies show." Name the source or flag it. Here: flag, never invent, never delete (see rule 6).

**Fake-strong verbs.** Prefer "is" and "has" when they are clearer. "Serves as" becomes "is."

**Synonym cycling.** If the clear word is right, repeat it. The AWS documentation term wins: use the service and feature names exactly as the cited page spells them (`Amazon S3`, `general purpose bucket`, `execution role`).

**Negative listing.** "Not a X. Not a Y. A Z." Just say Z.

**Dramatic fragmentation.** "X. And Y. And Z." Use complete sentences.

**Robotic rhythm.** Avoid repeated sentence shapes and stacked punchy fragments. In this corpus many bullets share one shape on purpose (rule lists, step lists); leave them alone.

**Rhetorical setups.** "What if I told you...", "Think about it:". Drop them.

**Fake-profound kickers and summary-recap endings.** Cut a closing line that turns the point into a metaphor or restates the section ("In conclusion," "Ultimately," "Overall"). Sections that end on a warning, a source line, or a cross-reference are not recaps.

**Formatting slop (reduced).** Only decorative bold mid-sentence that the Korean source does not have (see rule 5). 🆕/🔄 in headings are notation, not decoration.

**Em dashes.** None in prose. Source lines (`> — Source: …`) keep theirs (see rule 7).

## Workflow (batch mode)

1. Read `references/eval.md`. Find the Korean counterpart (`webapp/public/content/<same name>`).
2. Copy the English file to `_workspace/<run>/00_source.md` and mask it with `protect_markup.py mask`. For files over 15,000 characters after masking, split by `## ` with `split_sections.py split` and edit one section at a time.
3. Per section: scan for the patterns above. For each hit decide edit, keep (with a reason: template, Korean-source fact, quoted UI text), or flag (unsourced claim, suspected source error).
4. Make the minimum effective change. Do not rewrite sentences that are already plain.
5. Check the section against `references/eval.md`. If a check fails, fix and check again.
6. Join, run `protect_markup.py check` on the pre-unmask file (exit 0 required), then `unmask`.
7. Copy into `webapp/public/content/en/`, then run `python3 pipeline/check_parity.py <name>` and `python3 pipeline/validate.py <name> --skip-links`. Both must pass. If either fails, copy `00_source.md` back and report.
8. Write the What changed list (section, before, after, rule), the keep list, the flagged items, and the diff HTML to `.agents/reviews/humanize-en/<RUN>/`.
