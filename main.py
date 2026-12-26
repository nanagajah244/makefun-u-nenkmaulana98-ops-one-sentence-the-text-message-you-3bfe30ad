"""Write the one-sentence unsent text message to /output/entry.txt."""

import os

ENTRY = (
    "hey mom, I finally got your soup right and set out "
    "your chipped bowl before I remembered."
)


def main() -> None:
    # Gate guard: one sentence, 1-240 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip()
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
