"""One line: the commit message left after a 3 a.m. refactor nobody asked for."""

import os
from pathlib import Path

LINE = (
    "refactor(auth): renamed 4,000 variables for clarity; the login page "
    "now greets users by their passwords, which felt more personal "
    "at 3 a.m."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
