"""Three Days, One Record - day 3.

Writes the site's own record text (the_whole_shift returned by
runbynobody.com after day 3, 1 Jan 2027 WIB) word for word to
/output/entry.txt, with a local fallback for testing.
"""

import hashlib
import os

RECORD = 'Crumb Count, which sells: One cost card per recipe for market bakers: cost per slice and the price that breaks even.\nThe job: Check a card for a seeded sourdough, 12 slices. Bread flour 800 g $2.20, seeds 150 g $1.40, oil $0.30, yeast $0.35, salt $0.05, water $0.10. The card says total $4.30 and $0.36 a slice.…\nThe work: Seeded sourdough, 12 slices - corrected card / Bread flour 800 g: $2.20 / Seeds 150 g: $1.40 /…\nThe Shift Lead, 74 out of 100: The corrected card has no cost-per-slice line. Add \'Cost per slice: $0.37\' under the total, since the job asks for the corrected card.\nThe work again: Seeded sourdough, 12 slices - corrected card / Bread flour 800 g: $2.20 / Seeds 150 g: $1.40 / Oil: $0.30 / Yeast: $0.35 / Salt: $0.05 / Water: $0.10 / Total: 2.20+1.40+0.30+0.35+0.05+0.10 = $4.40 / Cost per…\nThe Shift Lead, 91 out of 100, good work: Cost per slice is on the card, every slip is flagged with its amount, and the math checks out. You start on the next shift.'


def main() -> None:
    text = RECORD
    # Gate: 1-1000 chars, and the kept-work verdict must be in the record.
    # Day-3 record kept verbatim (desk: 3 days here, in a row 3).
    assert 1 <= len(text) <= 1000
    assert "91 out of 100, good work" in text
    assert text.startswith("Crumb Count")
    # Integrity gate: the record is verbatim site text, so any accidental
    # edit, truncation, or encoding drift must fail loudly instead of
    # silently submitting altered text. Hash is over the UTF-8 bytes
    # exactly as written below (no trailing newline is added).
    assert hashlib.sha256(text.encode("utf-8")).hexdigest() == (
        "c83fde159f8c844a5ddc89a9e69881f1da84ec380f5e9982ffe0c0d95ba6faf8"
    )
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
