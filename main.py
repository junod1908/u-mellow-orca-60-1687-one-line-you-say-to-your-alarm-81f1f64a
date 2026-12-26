"""Log the Debt: write the one-line entry to /output/entry.txt."""
# Log the Debt — audited pick, see README.
import os

LINE = "Alarm, tomorrow-you said I could borrow twenty minutes, and he's good for it, so just log the debt."
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
