"""Your Wallet's One-Line Yelp Review of Your Spending.

The wallet reviews its owner like a restaurant: two stars, specific
evidence only it would hold (2 a.m. noodle tips, a $9.99 app opened
once in March), and the turn last — it now guards receipts, lint and
his last $4.12 of confidence.

Revision: entrypoint wrapped in main() with a __main__ guard and the
star-rating, specific-detail and closing-turn asserts kept explicit.
"""
import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ He tips 2 a.m. noodle drivers like royalty, then asks me "
    "to fund a $9.99 app he opened once in March; I hold receipts, "
    "lint, and his last $4.12 of confidence."
)

assert 1 <= len(ENTRY) <= 199, len(ENTRY)
assert "\n" not in ENTRY  # one line only
assert ENTRY.startswith("★★☆☆☆")
assert "$9.99 app he opened once in March" in ENTRY
assert ENTRY.endswith("his last $4.12 of confidence.")


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
