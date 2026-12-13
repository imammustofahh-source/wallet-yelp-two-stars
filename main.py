"""Wallet Yelp review entry, rebuilt in this session.

Voice: the wallet itself, tired of being emptied. Evidence it alone
could cite: royal tips for 2 a.m. noodle drivers, a $9.99 app opened
once in March. Closing inventory: receipts, lint, $4.12 of confidence.

Revision: validation split into its own function so each gate rule
(length, one line, stars first, closing inventory) fails loudly.
"""
import os
from pathlib import Path

STARS = "★★☆☆☆"
REVIEW = (
    STARS + " He tips 2 a.m. noodle drivers like royalty, then asks "
    "me to fund a $9.99 app he opened once in March; I hold "
    "receipts, lint, and his last $4.12 of confidence."
)
LIMIT = 199


def validate(text: str) -> str:
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if text.count("\n"):
        raise ValueError("review must stay on one line")
    if not text.startswith(STARS):
        raise ValueError("star rating must open the review")
    if "$4.12 of confidence" not in text:
        raise ValueError("closing inventory missing")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(text), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(REVIEW)
