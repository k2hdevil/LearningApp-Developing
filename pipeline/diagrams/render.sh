#!/usr/bin/env bash
# kit.py 실행용 얇은 래퍼입니다. 실제 동작은 모두 kit.py(Python, 표준 라이브러리만 사용)에 있습니다.
# 사용: ./render.sh new|render|list|check|clean ...   (자세히: ./render.sh --help)
# 종료 코드: 0 성공 / 1 개별 실패 / 2 도구 없음·사용법 오류
set -eu
here="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
for py in python3 python; do
  if command -v "$py" >/dev/null 2>&1; then
    exec "$py" "$here/kit.py" "$@"
  fi
done
echo "render.sh: python3가 필요합니다" >&2
exit 2
