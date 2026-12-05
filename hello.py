"""Учебный скрипт для практики CI."""

import sys


def add(a: int, b: int) -> int:
    return a + b


def main() -> int:
    print(f"2 + 3 = {add(2, 3)}")
    print(f"Python: {sys.version.split()[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())....
