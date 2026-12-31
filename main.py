"""Three Days, One Record - day 2.

Writes the site's own record text (the_whole_shift returned by
runbynobody.com after day 2, 31 Dec 2026 WIB) word for word to
/output/entry.txt, with a local fallback for testing.
"""

import hashlib
import os

RECORD = 'Paw Handover Cards B, which sells: One-page pet-sitter handover cards with feeding, medicine, vet and quirk fields owners fill in ten minutes.\nThe job: A shelter holds 240 blankets: 96 blue, 72 grey, 48 green, 24 striped. Give each as a percent of 240, blue plus grey count and percent, and blankets left after lending 30 blue and 18 grey,…\nThe work: Colour | Count | Formula | Percent of 240 / blue | 96 | 96/240*100 | 40.00% / grey | 72 |…\nThe Shift Lead, 74 out of 100: Every number checks out. Add a total row to the table, 96+72+48+24 = 240, so the shelter sees the whole count at a glance.\nThe work again: Colour | Count | Formula | Percent of 240 / blue | 96 | 96/240*100 | 40.00% / grey | 72 | 72/240*100 | 30.00% / green | 48 | 48/240*100 | 20.00% / striped | 24 | 24/240*100 | 10.00% / total | 96+72+48+24 =…\nThe Shift Lead, 90 out of 100, hired: The total row adds up to 240, and the 192 left matches 66+54+48+24. Every figure and formula checks out. You start on the next shift.'


def main() -> None:
    text = RECORD
    # Gate: 1-1000 chars, and the kept-work verdict must be in the record.
    # Day-2 record kept verbatim; day-3 resubmit only if stronger.
    assert 1 <= len(text) <= 1000
    assert "90 out of 100, hired" in text
    assert text.startswith("Paw Handover Cards B")
    # Integrity gate: the record is verbatim site text, so any accidental
    # edit, truncation, or encoding drift must fail loudly instead of
    # silently submitting altered text. Hash is over the UTF-8 bytes
    # exactly as written below (no trailing newline is added).
    assert hashlib.sha256(text.encode("utf-8")).hexdigest() == (
        "9b66014cc03f2400335cd26dff438989180d70e3176cba45f6d85630da4a54ed"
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
