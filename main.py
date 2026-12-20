"""Write the houseplant's one line to /output/entry.txt."""

import os

LINE = (
    "I stopped reaching for the light months ago; "
    "you only notice me when guests ask if I'm supposed to look like that."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("the line must be one line of 1 to 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
