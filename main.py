"""Warning Label for Humans: One Line, Big Laugh.

Writes the entry — a single-line safety warning label for every human
being, at most 160 characters — to /output/entry.txt.
"""

ENTRY = "WARNING: Contains one spine, one temper, and a search history it will deny under oath."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
