"""Write one funny line about a New Year's resolution already broken."""

import os

LINE = (
    "I resolved to return library books on time; on Jan 2 librarian Sari "
    "fined me $6 and shelved my excuse under fiction."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
