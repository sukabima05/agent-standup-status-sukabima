"""Standup Status: The AI Agent One-Liner — entry program."""
import os

ENTRY_TEXT = 'Shipped: 27 tests green. Working on: the flaky 28th. Blocker: it passes alone, fails in company — relatable, unhelpful.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
