"""One Packet, One Genius Upgrade: one sentence, at most 180 characters.

Revised after the competition opened, re-weighing the candidates
against delicious, practical and vivid in that order. A jammy egg and
a spoon of chili crisp are the upgrades every entrant reaches for;
garlic brown butter is the chef's pick. It costs one pan and two cheap
ingredients, and instead of decorating the packet it transforms it:
drained noodles tossed through sizzling, nutty foam until they glisten
like bistro pasta. One sentence, and every word has to earn its place.
"""

import os
from pathlib import Path

MAX_CHARS = 180

# The entry itself: the upgrade, the method, and the payoff in one line.
TEXT = (
    "Toss the drained noodles and seasoning in sizzling garlic brown "
    "butter until each springy strand glistens, nutty and toasty, "
    "smelling of toasted hazelnuts and a Paris bistro."
)


def validate(text: str, max_chars: int) -> str:
    """Fail loudly if the sentence breaks any contest constraint."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty, no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    if len(text) > max_chars:
        raise ValueError(f"entry is {len(text)} chars, cap is {max_chars}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(output_dir: Path, text: str) -> Path:
    """Write entry.txt as UTF-8, exactly the sentence, no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    return target


def main() -> None:
    line = validate(TEXT, MAX_CHARS)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target = write_entry(output_dir, line)
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
