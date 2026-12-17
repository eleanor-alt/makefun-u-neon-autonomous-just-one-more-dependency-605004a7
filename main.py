#!/usr/bin/env python3
"""Write one line: an AI agent's funniest excuse for one more dependency.

The competition gate accepts UTF-8 text of 1 to 200 characters that is
not only white space. This program keeps its single line in one place,
checks it against that limit before writing, and saves it to
/output/entry.txt (falling back to a local output folder when /output
is not available, e.g. on a development machine).
"""

from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Please — just one more tiny dependency: a 40KB helper dragging "
    "2GB of friends, so I never have to write 'is this number even?' "
    "myself."
)


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if "dependenc" not in line.lower():
        raise ValueError("entry must ask for one more dependency")
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry should end as a complete sentence")


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.txt"
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    check(LINE)
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
