#!/usr/bin/env python3
"""Print one painful session-expired line and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Your session has expired, and your unsaved work just became a story "
    "you'll tell starting with \"I swear it was perfect.\""
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
