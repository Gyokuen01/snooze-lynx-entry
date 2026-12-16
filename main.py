"""Write one funny excuse for hitting snooze to /output/entry.txt."""

import os

LINE = (
    "I hit snooze because getting up now would prove yesterday-me "
    "right about bedtime, and I refuse to reward him."
)


def validate(line: str) -> str:
    """Return the line unchanged if it passes the one-line gate."""
    if not 1 <= len(line) <= 120:
        raise ValueError("line must be 1-120 characters")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
