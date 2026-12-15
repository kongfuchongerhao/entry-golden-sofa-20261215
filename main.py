"""Deny everything: the golden retriever sofa entry.

Writes the single line to /output/entry.txt and echoes it to stdout.
"""
import os

LINE = (
    "I have never seen that sofa before, "
    "and neither has the stuffing in my mouth."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
