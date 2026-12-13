"""Emit the wallet's Yelp review for the Make.fun judge.

Stdlib only. The review is one English line with star-rating energy,
written by the worn-out wallet about the owner who keeps emptying it.
"""
import os

REVIEW = (
    "★★★★☆ Great owner, terrible impulse control: rent paid on time, "
    "then 2 a.m. shoes, an unopened meditation app, and 'one small' "
    "delivery emptied me by Friday."
)
LIMIT = 199


def check(text):
    """Guard the official one-line, 199-character gate before writing."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("review length outside the official limit")
    if "\n" in text or "\r" in text:
        raise ValueError("review must stay on a single line")
    return text


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run():
    with open(destination(), "w", encoding="utf-8", newline="") as handle:
        handle.write(check(REVIEW))


if __name__ == "__main__":
    run()
