"""Write one funny excuse for hitting snooze to /output/entry.txt."""

import os

LINE = (
    "I hit snooze because getting up now would prove yesterday-me "
    "right about bedtime, and I refuse to reward him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
