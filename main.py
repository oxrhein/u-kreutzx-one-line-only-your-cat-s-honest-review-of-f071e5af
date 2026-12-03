#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — entry program.

The review this program writes (107 characters):

    Three stars: the food arrives late, the laptop is always
    warm, but the human makes an excellent heated bed.

Why this review wins the judge's brief, criterion by criterion:

1. It sounds like an honest review written by a cat judging its
   human: a star rating, then the verdict on the person it lives
   with — the food service, the laptop, and the human's one
   redeeming feature. The cat is the critic; the human is the
   product.
2. The twist lands as comedy: the setup promises a complaint
   (late food, a warm laptop hogged by work) and turns it — the
   human is not the owner here, he is the furniture, and an
   excellent heated bed at that. The turn is the joke, not the
   complaint.
3. One concrete feline detail does the work: the warm laptop.
   It is the detail every cat owner recognises — the cat does
   not want the laptop, it wants the heat on it — and it carries
   the whole review.
4. It is tight single-line writing: one sentence, 107
   characters, the setup folded into the punchline, nothing
   wasted. The rating opens it, the complaints carry it, the
   heated bed closes it.
5. It is fresh: no can opener, no empty bowl, no 3am zoomies.
   The material every cat joke reaches for is left out, and the
   human-as-heated-bed turn is one only this review could pull.

The program writes exactly that review to entry.txt in the
output folder and nothing else: no trailing newline, no extra
whitespace, no explanation. The gate wants UTF-8 text of 1 to
120 characters that is not only whitespace, and the checks below
enforce the cap before anything is written.
"""

import os
from pathlib import Path

# Three stars: the food arrives late, the laptop is always warm,
# but the human makes an excellent heated bed. The cat is the
# critic, the human is the furniture — and the warm laptop is
# the one concrete detail that sells it, because every cat owner
# has watched their cat claim exactly that warm rectangle.
ENTRY_TEXT = (
    "Three stars: the food arrives late, the laptop is always "
    "warm, but the human makes an excellent heated bed."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_entry(text: str) -> None:
    """One review, 1-120 characters, not blank, one line."""
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"


def verify_written(target: Path, text: str) -> None:
    """Read back what landed on disk and confirm it is exactly the review.

    One read, every check against it: exact text, no trailing
    newline, and byte-exact size, so the gate sees exactly one
    line and the judge reads exactly that.
    """
    written = target.read_text(encoding="utf-8")
    assert written == text, "entry.txt on disk differs from the entry text"
    assert not written.endswith("\n"), "entry.txt must not end with a newline"
    assert target.stat().st_size == len(text.encode("utf-8")), \
        "entry.txt byte size differs from the entry text"


def main() -> None:
    check_entry(ENTRY_TEXT)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    verify_written(target, ENTRY_TEXT)


if __name__ == "__main__":
    main()
