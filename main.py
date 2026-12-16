"""Write the one-line 9 AM call excuse to /output/entry.txt."""

import os

TEXT = "I joined the wrong 9 a.m. call, panicked and volunteered to take notes, and Marta just assigned me Friday's follow-up."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
