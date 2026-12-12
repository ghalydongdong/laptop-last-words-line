"""Write the laptop last-words entry to /output/entry.txt."""

import os

ENTRY = "1% left — tell Chrome its 47 tabs die with me. We had a good run. Mostly buffering."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
