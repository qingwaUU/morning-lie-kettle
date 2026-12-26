"""One sentence: the lie you tell yourself every morning."""

import os

ENTRY = (
    "I can sit in my coat while the kettle boils and still leave on time, "
    "as long as I don't get comfortable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
