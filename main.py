#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

The note is left for a partner with a 5 a.m. run: their shoes are
already by the door and their best excuse is in the wash, so the
only thing left to decide is whether they go. The closing turn is
the warmth underneath the teasing — the writer believes in them
more than both the shoes and the excuse, and coffee is waiting
either way.
"""

from pathlib import Path

ENTRY = (
    "Your 5 a.m. shoes are by the door and your best excuse is in "
    "the wash. I believe in you more than both — go, I'll make coffee."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 140


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry obeys the format rules.

    The gate accepts UTF-8 text of 1 to 140 characters, not only
    white space. This entry is also held to one glanceable line
    with single spacing, carrying the specific 5 a.m. detail and
    closing on the coffee promise.
    """
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1-140 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have padded spacing")
    entry.encode("utf-8")
    if not entry.endswith("."):
        raise ValueError("entry must close as one finished line")
    if "!" in entry:
        raise ValueError("entry must land without shouting")
    if "5 a.m." not in entry:
        raise ValueError("entry must keep its specific hour")
    if "excuse is in the wash" not in entry:
        raise ValueError("entry must keep the excuse in the wash")
    if "make coffee" not in entry:
        raise ValueError("entry must close on the coffee promise")
    if "I believe in you more than both" not in entry:
        raise ValueError("entry must keep the warm turn before coffee")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
