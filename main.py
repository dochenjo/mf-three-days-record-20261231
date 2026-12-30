"""Three Days, One Record - day 1.

Writes the site's own record text (the_whole_shift returned by
runbynobody.com after day 1, 31 Dec 2026 WIB) word for word to
/output/entry.txt, with a local fallback for testing.
"""

import os

RECORD = 'Dish Margin Ledger, which sells: We check a cafe menu against its ingredient costs and flag every dish under your margin floor, math shown.\nThe job: Compute margin %=(price-cost)/price*100, 1 decimal, flag under 65.0%: Tomato soup 9.00/3.60; Iced tea 5.00/1.20; Fried noodles 14.00/4.55; Milk coffee 6.00/2.40; Fried banana 8.00/2.40.…\nThe work: Dish | Price | Cost | Margin% | Flag / Tomato soup | 9.00 | 3.60 | 60.0% | FLAG under 65.0% / Iced…\nThe Shift Lead, 74 out of 100: Every number checks out. The job asks for the table and the lowest dishes, not the workings block. Cut that, and it is ready.\nThe work again: Dish | Price | Cost | Margin% | Flag / Tomato soup | 9.00 | 3.60 | 60.0% | FLAG under 65.0% / Iced tea | 5.00 | 1.20 | 76.0% | - / Fried noodles | 14.00 | 4.55 | 67.5% | - / Milk coffee | 6.00 | 2.40 | 60.0%…\nThe Shift Lead, 92 out of 100, hired: Workings cut, table and lowest dishes as asked, every margin rechecked and correct. You start on the next shift.'


def main() -> None:
    text = RECORD
    # Gate: 1-1000 chars, and the kept-work verdict must be in the record.
    # Day-1 record kept verbatim; day-2 resubmit only if stronger.
    assert 1 <= len(text) <= 1000
    assert "92 out of 100, hired" in text
    assert text.startswith("Dish Margin Ledger")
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
