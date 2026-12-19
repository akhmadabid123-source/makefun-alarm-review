"""Alarm clock review, 130 of 140 characters, deterministic."""

import os  # only for creating /output

LINE = (
    "Five stars: its 6:30 shriek made me apologize, its cracked snooze "
    "button bought nine reprieves, and now it co-parents my lateness."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
