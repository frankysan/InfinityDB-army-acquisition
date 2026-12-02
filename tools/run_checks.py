"""Run the full hermetic suite or a focused batch of whole test modules."""

import argparse
from pathlib import Path
import re

import pytest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="*", metavar="tests/test_NAME.py")
    targets = parser.parse_args(argv).targets
    if len(targets) > 8 or len(set(targets)) != len(targets):
        parser.error("select at most eight distinct test modules")
    for target in targets:
        if not re.fullmatch(r"tests/test_[A-Za-z0-9_]+\.py", target):
            parser.error("select whole test modules under tests/")
        path = Path(target)
        if path.is_symlink() or not path.is_file():
            parser.error("selected test module must be an existing regular file")
    return int(pytest.main(["-q", *targets]))


if __name__ == "__main__":
    raise SystemExit(main())
