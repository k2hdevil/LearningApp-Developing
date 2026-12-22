#!/usr/bin/env python3
"""aws-diagram-kit 실행 파일. 사용법은 `python3 kit.py --help` 또는 README.md를 보세요."""
import sys

from aws_diagram_kit.cli import main

if __name__ == "__main__":
    sys.exit(main())
