#!/usr/bin/env python3
"""
콘텐츠 게이트 (파이프라인 3단계)

사람이 놓치는 실수를 기계적으로 잡습니다. 게시 전에 반드시 통과해야 합니다.

검사 항목
  1. VERIFY 마커 잔존      - 1단계 초안의 <!-- VERIFY:... --> 가 남아 있으면 실패
  2. 링크 생존             - 본문의 모든 http(s) 링크가 응답하는지 확인
  3. 목차 앵커             - 목차 링크가 실제 헤딩과 일치하는지 확인
  4. 코드 블록 언어 태그   - ``` 뒤에 언어가 없으면 실패
  5. 폐기 항목 등장        - deprecations/*.yaml 의 state: ended 항목이 본문에 등장하면 경고.
                             남겨 두는 것이 규칙이고, 지원 종료 표시가 있는지는 content-verifier 가 봅니다
  6. 출처 누락             - 🆕 또는 🔄 가 있는 H2 섹션에 출처 링크가 없으면 실패
  7. 출처 도메인           - 출처 인용이 source-domains.yaml 의 tier1·tier2 인지(실패),
                             그 밖의 본문 링크가 목록 밖이면 경고.
                             path_prefix 가 있는 항목은 그 경로 아래만 허용합니다
  8. 근거 대장             - facts/citations/*.json 의 fetched_with·url 도메인,
                             재검증 필드(verdict·rechecked_on·recheck_note) 검사. 한 번만 실행
  9. ko/en 구조 대응       - check_parity.py 로 헤딩·표·코드·출처·링크·표기 기호·그림 비교(실패)
 10. 다이어그램 이미지     - ![설명](/diagrams/…png) 의 파일 존재, 설명(alt) 유무, 언어 접미사(실패)

사용법
  python3 pipeline/validate.py                       # app/public/content/*.md 전부
  python3 pipeline/validate.py M05-Storage1_Summary  # 특정 파일
  python3 pipeline/validate.py --skip-links          # 링크 확인 생략(오프라인)
  python3 pipeline/validate.py --skip-parity         # ko/en 구조 대응 생략(번역 전 한국어만 볼 때)
"""

from __future__ import annotations

import concurrent.futures
import re
import ssl
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

from check_parity import compare as compare_parity

# macOS의 python.org 배포판은 시스템 인증서 저장소를 사용하지 않아
# HTTPS 검증이 실패합니다. certifi 번들이 있으면 그것을 사용합니다.
try:
    import certifi

    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CONTEXT = ssl.create_default_context()

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "webapp" / "public" / "content"
FACTS_DIR = Path(__file__).resolve().parent / "facts"
SOURCE_DOMAINS = FACTS_DIR / "source-domains.yaml"
# 근거와 폐기 항목은 모듈별 파일로 나눠 둡니다.
# 한 파일에 모으면 여러 모듈을 동시에 작업할 때 서로 덮어씁니다.
CITATIONS_DIR = FACTS_DIR / "citations"
DEPRECATIONS_DIR = FACTS_DIR / "deprecations"

# citations.json 의 fetched_with 에 쓸 수 있는 값
#   mcp         AWS Documentation MCP 로 페이지를 읽었다
#   web_fetch   web_fetch 로 페이지를 읽었다 (MCP 가 다루지 않는 공식 도메인)
#   link_check  URL 이 살아 있는지만 확인했다. 페이지 내용은 읽지 않았다.
#               'URL 이 유효하다' 자체가 주장인 경우에만 쓸 수 있다.
FETCH_METHODS = {"mcp", "web_fetch", "link_check"}

# 재검증 판정 라벨(content-rules 2-3). 항목에 verdict 가 있으면 이 값 중 하나여야 합니다.
#   confirmed       확인됨. 문서가 주장과 일치
#   partial         부분 확인. 핵심은 맞지만 표현·범위·수치 수정이 필요
#   refuted         반박됨. 문서가 주장과 다름
#   not_found       근거 없음. 같은 내용을 담은 공식 문서를 찾지 못함
#   time_sensitive  시점 의존. 지금은 맞지만 날짜가 지나면 다시 봐야 함
VERDICTS = {"confirmed", "partial", "refuted", "not_found", "time_sensitive"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

USER_AGENT = "Mozilla/5.0 (compatible; ContentValidator/1.0)"
LINK_TIMEOUT = 20

VERIFY_RE = re.compile(r"<!--\s*VERIFY:([^\s]+)")
# 인라인 마크다운 링크. 이미지(![...]) 는 제외
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((https?://[^)\s]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
# 목차 리스트뿐 아니라 본문 안의 모든 인라인 앵커 링크를 검사한다.
# 목차만 검사하면 "([3.7절](#37-기본-암호화-))" 같은 본문 참조의 오타를 놓친다.
ANCHOR_RE = re.compile(r"\]\(#([^)\s]+)\)")
FENCE_RE = re.compile(r"^```(.*)$")
# 다이어그램 이미지(아키텍처 그림). 파일은 webapp/public/diagrams/ 에 있습니다.
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\((/diagrams/[^)\s]+)\)")
PUBLIC_DIR = ROOT / "webapp" / "public"
# 출처 인용 관례: '> — 출처: [제목](url)' 또는 '> — Source: [title](url)'
# 키워드만 보지 않고 실제 링크가 붙어 있는지까지 확인합니다.
SOURCE_RE = re.compile(
    r"^\s*>\s*—\s*(?:출처|Source)\s*:.*\]\(https?://",
    re.IGNORECASE | re.MULTILINE,
)


def slugify(text: str) -> str:
    """
    앵커 슬러그.

    webapp/src/components/MarkdownRenderer.jsx 의 slugify 와 동작이 일치해야 합니다.
    한쪽만 바꾸면 링크가 조용히 깨지므로 함께 수정하세요.

    규칙: 소문자화 -> 유니코드 문자/숫자/공백/하이픈만 남김 -> 공백을 하이픈으로
          -> 앞뒤 하이픈 제거
    """
    text = unicodedata.normalize("NFC", text).strip().lower()
    # \w 는 밑줄을 포함하므로 JS 의 \p{L}\p{N} 과 맞추기 위해 따로 제거한다
    text = text.replace("_", "")
    text = re.sub(r"[^\w\s\-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


def split_code_and_prose(lines: list[str]) -> tuple[list[tuple[int, str]], list[str]]:
    """(줄번호, 본문줄) 목록과 코드 펜스 언어 오류 목록을 반환한다."""
    prose: list[tuple[int, str]] = []
    fence_errors: list[str] = []
    in_code = False

    for number, line in enumerate(lines, start=1):
        fence = FENCE_RE.match(line)
        if fence:
            if not in_code:
                if not fence.group(1).strip():
                    fence_errors.append(f"  L{number}: 코드 블록에 언어 태그가 없습니다")
                in_code = True
            else:
                in_code = False
            continue
        if not in_code:
            prose.append((number, line))

    if in_code:
        fence_errors.append("  닫히지 않은 코드 블록이 있습니다")
    return prose, fence_errors


def check_link(url: str) -> tuple[str, int | str]:
    """링크 하나를 확인한다. HEAD를 먼저 시도하고 거부되면 GET으로 재시도."""
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(
            url, method=method, headers={"User-Agent": USER_AGENT}
        )
        try:
            with urllib.request.urlopen(
                request, timeout=LINK_TIMEOUT, context=SSL_CONTEXT
            ) as response:
                return url, response.status
        except urllib.error.HTTPError as error:
            # 405/403 은 HEAD 거부일 수 있으므로 GET 으로 한 번 더 시도
            if method == "HEAD" and error.code in (403, 405, 400):
                continue
            return url, error.code
        except Exception as error:  # noqa: BLE001 - 네트워크 계열 오류 전체를 문자열로 보고
            if method == "HEAD":
                continue
            return url, type(error).__name__
    return url, "UNKNOWN"


class SourceDomains:
    """
    source-domains.yaml 의 허용 목록입니다.

    항목은 도메인 하나이고, path_prefix(문자열 또는 목록)가 있으면 그 경로 아래만 허용합니다.
    github.com 처럼 AWS 가 운영하지 않는 호스트 안에 AWS 소유 저장소가 있을 때 씁니다.
    호스트만 넣으면 그 호스트의 모든 저장소가 근거로 통과하기 때문입니다.
    """

    TIERS = ("tier1", "tier2", "informational")

    def __init__(self, data: dict) -> None:
        # tier -> {host: None(전체 허용) 또는 [경로 접두어, ...]}
        self.rules: dict[str, dict[str, list[str] | None]] = {t: {} for t in self.TIERS}
        for tier in self.TIERS:
            for entry in data.get(tier) or []:
                if not isinstance(entry, dict) or not entry.get("domain"):
                    continue
                host = entry["domain"].lower()
                prefixes = entry.get("path_prefix")
                if prefixes is None:
                    self.rules[tier][host] = None
                    continue
                if isinstance(prefixes, str):
                    prefixes = [prefixes]
                known = self.rules[tier].get(host, [])
                if known is not None:
                    self.rules[tier][host] = known + [p.rstrip("/") for p in prefixes]

    def __bool__(self) -> bool:
        return bool(self.rules["tier1"] or self.rules["tier2"])

    def tier_of(self, url: str) -> str | None:
        """URL 이 속한 계층. 어느 목록에도 없으면 None."""
        parsed = urllib.parse.urlparse(url)
        host = (parsed.hostname or "").lower()
        path = parsed.path or "/"
        for tier in self.TIERS:
            if host not in self.rules[tier]:
                continue
            prefixes = self.rules[tier][host]
            if prefixes is None:
                return tier
            # 접두어 경계를 지킵니다. /awslabs/aidlc-workflows 가 /awslabs/aidlc-workflows-x 를 허용하면 안 됩니다
            if any(path == p or path.startswith(p + "/") for p in prefixes):
                return tier
        return None


def load_source_domains() -> SourceDomains:
    """
    source-domains.yaml 을 읽습니다.
    파일이 없으면 빈 목록을 돌려주어 도메인 검사를 건너뜁니다.
    검사를 조용히 끄지 않도록 호출부에서 안내 문구를 출력합니다.
    """
    if not SOURCE_DOMAINS.is_file():
        return SourceDomains({})
    return SourceDomains(yaml.safe_load(SOURCE_DOMAINS.read_text(encoding="utf-8")) or {})


def host_of(url: str) -> str:
    """URL 에서 호스트명을 소문자로 뽑아냅니다."""
    return (urllib.parse.urlparse(url).hostname or "").lower()


def check_citations_registry(domains: SourceDomains) -> list[str]:
    """
    facts/citations/*.json 을 검사합니다.

    본문 검사와 달리 파일마다 돌 필요가 없어 한 번만 실행합니다.
      - 모든 항목에 fetched_with 가 있는지 (어떤 도구로 조회했는지 남겨야 재검증이 됩니다)
      - url 도메인이 허용 목록에 있는지
      - tier1 도메인인데 web_fetch 로 가져왔다고 되어 있으면 경고
      - 재검증 필드가 있으면 값이 맞는지 (verdict 는 VERDICTS, rechecked_on 은 YYYY-MM-DD,
        partial·refuted·not_found 에는 recheck_note 필수)
    """
    if not CITATIONS_DIR.is_dir():
        return []

    import json

    problems: list[str] = []
    for path in sorted(CITATIONS_DIR.glob("*.json")):
        label = f"citations/{path.name}"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            problems.append(f"  {label}: JSON 파싱 실패 - {error}")
            continue

        entries = data.get("citations", [])
        if not entries:
            problems.append(f"  [경고] {label}: citations 항목이 비어 있습니다")

        for entry in entries:
            cid = entry.get("id", "(id 없음)")
            url = entry.get("url", "")
            method = entry.get("fetched_with")

            if not method:
                problems.append(f"  {label}[{cid}]: fetched_with 가 없습니다")
            elif method not in FETCH_METHODS:
                problems.append(
                    f"  {label}[{cid}]: fetched_with={method!r} 는 허용값이 아닙니다 "
                    f"({', '.join(sorted(FETCH_METHODS))})"
                )

            if not url:
                problems.append(f"  {label}[{cid}]: url 이 없습니다")
                continue

            verdict = entry.get("verdict")
            if verdict is not None and verdict not in VERDICTS:
                problems.append(
                    f"  {label}[{cid}]: verdict={verdict!r} 는 허용값이 아닙니다 "
                    f"({', '.join(sorted(VERDICTS))})"
                )
            rechecked = entry.get("rechecked_on")
            if rechecked is not None and not DATE_RE.match(str(rechecked)):
                problems.append(
                    f"  {label}[{cid}]: rechecked_on={rechecked!r} 는 YYYY-MM-DD 형식이 아닙니다"
                )
            if verdict in ("refuted", "partial", "not_found") and not entry.get("recheck_note"):
                problems.append(
                    f"  {label}[{cid}]: verdict={verdict} 인데 recheck_note 가 없습니다 "
                    f"(무엇이 다른지, 본문을 어떻게 고쳤는지 적어야 합니다)"
                )

            host = host_of(url)
            tier = domains.tier_of(url)
            if domains and tier not in ("tier1", "tier2"):
                problems.append(
                    f"  {label}[{cid}]: 허용 목록에 없는 출처 {host}{urllib.parse.urlparse(url).path} "
                    f"(source-domains.yaml 에 추가하거나 근거를 교체하세요)"
                )
            elif tier == "tier1" and method == "web_fetch":
                problems.append(
                    f"  [경고] {label}[{cid}]: {host} 는 MCP 로 조회할 수 있습니다. "
                    f"fetched_with=mcp 가 맞는지 확인하세요"
                )

    return problems


def item_state(item: dict) -> str | None:
    """폐기 항목의 상태를 읽습니다.

    대장 파일이 상태 키를 `state` 로 쓰기도 하고 `status` 로 쓰기도 합니다.
    한쪽만 읽으면 다른 쪽 모듈의 ended 항목이 조용히 검사에서 빠집니다.
    실제로 그런 일이 있었으므로 둘 다 받습니다.
    """
    return item.get("state") or item.get("status")


def load_ended_terms() -> list[dict]:
    """facts/deprecations/*.yaml 에서 지원 종료(ended) 항목을 모읍니다."""
    if not DEPRECATIONS_DIR.is_dir():
        return []
    items: list[dict] = []
    for path in sorted(DEPRECATIONS_DIR.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        items.extend(i for i in data.get("items", []) if item_state(i) == "ended")
    return items


def validate(
    path: Path,
    skip_links: bool,
    domains: SourceDomains,
) -> list[str]:
    """파일 하나를 검사하고 오류 메시지 목록을 반환한다. 빈 목록이면 통과."""
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    errors: list[str] = []
    warnings: list[str] = []

    prose, fence_errors = split_code_and_prose(lines)
    prose_text = "\n".join(line for _, line in prose)
    errors.extend(fence_errors)

    # ── 1. VERIFY 마커 잔존 ──
    for number, line in enumerate(lines, start=1):
        for marker in VERIFY_RE.finditer(line):
            errors.append(
                f"  L{number}: 미해결 VERIFY 마커 '{marker.group(1)}' "
                f"(2단계 검증을 마쳐야 게시할 수 있습니다)"
            )

    # ── 10. 다이어그램 이미지 ──
    locale = "en" if path.parent.name == "en" else "ko"
    for number, line in prose:
        for image in IMAGE_RE.finditer(line):
            alt, src = image.group(1).strip(), image.group(2)
            if not (PUBLIC_DIR / src.lstrip("/")).is_file():
                errors.append(f"  L{number}: 그림 파일이 없습니다: {src}")
            if not alt:
                errors.append(f"  L{number}: 그림 설명(alt)이 비어 있습니다: {src}")
            if not src.endswith(f".{locale}.png"):
                errors.append(f"  L{number}: {locale} 문서의 그림은 .{locale}.png 여야 합니다: {src}")

    # ── 3. 목차 앵커 ──
    headings = {
        slugify(m.group(2))
        for line in (l for _, l in prose)
        if (m := HEADING_RE.match(line))
    }
    for number, line in prose:
        for anchor in ANCHOR_RE.finditer(line):
            target = anchor.group(1)
            if target not in headings:
                hint = ""
                # 자주 나는 실수: 헤딩 끝의 이모지 때문에 생긴 여분의 하이픈
                if target.rstrip("-") in headings:
                    hint = f" (→ '#{target.rstrip('-')}' 로 보입니다)"
                errors.append(
                    f"  L{number}: 앵커 '#{target}' 에 해당하는 헤딩이 없습니다{hint}"
                )

    # ── 5. 지원 종료 항목 등장 ──
    for item in load_ended_terms():
        title = item.get("title", "")
        if title and title in prose_text:
            warnings.append(
                f"  지원 종료 항목 '{title}' 이 본문에 등장합니다. "
                f"본문에 남겨 두되 그 자리에 지원 종료 사실과 대체 수단을 적어야 합니다"
                f"(content-rules 3-1). 현재 기능처럼 설명했다면 수정하세요."
            )

    # ── 6. 🆕/🔄 섹션의 출처 누락 ──
    section_title = "(문서 서두)"
    section_start = 0
    section_lines: list[str] = []

    def close_section() -> None:
        body = "\n".join(section_lines)
        # 🆕/🔄 표기 여부는 인용문(>) 밖에서만 판정한다.
        # 표기 범례처럼 기호 자체를 설명하는 인용 블록이 오탐을 만들기 때문이다.
        # 반면 출처는 '> — 출처:' 형태의 인용문에 두므로 전체에서 찾는다.
        claims = "\n".join(l for l in section_lines if not l.lstrip().startswith(">"))
        if ("🆕" in claims or "🔄" in claims) and not SOURCE_RE.search(body):
            errors.append(
                f"  L{section_start}: '{section_title}' 섹션에 🆕/🔄 표기가 있으나 "
                f"출처 인용이 없습니다 (관례: '> — 출처: [제목](url)' 또는 "
                f"'> — Source: [title](url)')"
            )

    for number, line in prose:
        heading = HEADING_RE.match(line)
        if heading and len(heading.group(1)) == 2:
            close_section()
            section_title = heading.group(2)
            section_start = number
            section_lines = []
        else:
            section_lines.append(line)
    close_section()

    # ── 7. 출처 도메인 ──
    # 출처 인용에 쓰인 링크와 그 밖의 참고 링크를 구분해서 판정합니다.
    # 사실의 근거로 쓰는 인용은 AWS 공식 도메인이어야 하고(실패),
    # 참고용 링크는 목록에 없으면 알려만 줍니다(경고).
    if domains:
        for number, line in prose:
            is_citation = bool(SOURCE_RE.match(line))
            for match in LINK_RE.finditer(line):
                url = match.group(1)
                host = host_of(url)
                if not host:
                    continue
                tier = domains.tier_of(url)
                if is_citation:
                    if tier not in ("tier1", "tier2"):
                        errors.append(
                            f"  L{number}: 출처 인용에 허용되지 않은 도메인 {host} "
                            f"(AWS 공식 도메인만 근거로 쓸 수 있습니다. "
                            f"필요하면 facts/source-domains.yaml 에 추가하세요)"
                        )
                elif tier is None:
                    warnings.append(
                        f"  L{number}: 목록에 없는 도메인 {host} 로 링크했습니다. "
                        f"참고용이면 source-domains.yaml 의 informational 에 등재하세요."
                    )

    # ── 2. 링크 생존 ──
    if not skip_links:
        urls = sorted({m.group(1) for m in LINK_RE.finditer(prose_text)})
        if urls:
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
                for url, status in pool.map(check_link, urls):
                    if status != 200:
                        errors.append(f"  링크 응답 {status}: {url}")

    for warning in warnings:
        print(f"  [경고]{warning}")

    return errors


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    skip_links = "--skip-links" in sys.argv
    skip_parity = "--skip-parity" in sys.argv

    if not CONTENT_DIR.is_dir():
        print(f"[오류] 콘텐츠 디렉터리가 없습니다: {CONTENT_DIR}", file=sys.stderr)
        return 1

    # rglob 로 로케일 하위 디렉터리(en/ 등)까지 함께 검사합니다.
    # 인자로 파일명을 주면 모든 로케일의 같은 이름 파일을 검사합니다.
    targets = (
        sorted(CONTENT_DIR.rglob(f"{args[0].removesuffix('.md')}.md"))
        if args
        else sorted(CONTENT_DIR.rglob("*.md"))
    )

    if not targets:
        print("[오류] 검사할 파일이 없습니다", file=sys.stderr)
        return 1

    domains = load_source_domains()
    if not domains:
        print(
            f"[경고] {SOURCE_DOMAINS.name} 을 읽을 수 없어 출처 도메인 검사를 건너뜁니다"
        )

    failed = 0

    # citations.json 은 파일마다 볼 필요가 없으므로 한 번만 검사합니다.
    registry_problems = check_citations_registry(domains)
    if registry_problems:
        blocking = [p for p in registry_problems if "[경고]" not in p]
        print("\n=== facts/citations ===")
        for problem in registry_problems:
            print(problem)
        if blocking:
            failed += 1
            print(f"  실패 ({len(blocking)}건)")
        else:
            print("  통과 (경고만)")

    for path in targets:
        if not path.is_file():
            print(f"[오류] 없는 파일: {path}", file=sys.stderr)
            return 1
        print(f"\n=== {path.relative_to(CONTENT_DIR)} ===")
        errors = validate(path, skip_links, domains)
        # ko/en 구조 대응. 한국어 파일을 검사할 때 같은 이름의 영어본이 있으면 비교합니다.
        # 영어본이 아직 없으면(번역 전) 건너뜁니다. 영어 파일 쪽에서는 중복으로 돌리지 않습니다.
        en_pair = CONTENT_DIR / "en" / path.name
        if not skip_parity and path.parent == CONTENT_DIR and en_pair.is_file():
            errors.extend(f"  [ko↔en] {p}" for p in compare_parity(path, en_pair))
        if errors:
            failed += 1
            print(f"  실패 ({len(errors)}건)")
            for error in errors:
                print(error)
        else:
            print("  통과")

    checked = len(targets) + (1 if registry_problems else 0)
    print(f"\n{checked}개 대상 검사 완료 · 통과 {checked - failed} · 실패 {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
