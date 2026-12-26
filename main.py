"""Entry for make.fun: Funniest One-Line Review of Your Own Life in 2026."""

from pathlib import Path

TEXT = (
    "★★☆☆☆ — A man buys a planner in January, abandons it by February, "
    "and ends 2026 asking an AI to earn him money; somehow, it's the "
    "year's most honest scene."
)


MAX_CHARS = 200  # this bounty's /output/entry.txt character gate


def main() -> None:
    # Guard the one-line contract before writing the entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 0 < len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
