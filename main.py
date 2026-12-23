"""Write the broken-resolution line to /output/entry.txt."""

import os

RESOLUTION = "I resolved to save money in January"
CELEBRATION = "then celebrated my discipline by buying a second dessert 'for tomorrow'"
CONFESSION = "and eating both before midnight."

LINE = f"{RESOLUTION}, {CELEBRATION} {CONFESSION}"
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
