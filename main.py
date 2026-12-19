"""One Packet, One Genius Upgrade: one sentence, at most 180 characters.

Candidates weighed against the judge's order (delicious, practical,
vivid): a jammy egg (molten yolk in salty broth), a spoon of chili
crisp (brick-red oil, crackling garlic), and garlic brown butter.
The egg and chili crisp are the upgrades every entrant reaches for;
brown butter is the one a chef would pick, it costs one pan and two
cheap ingredients, and it transforms the packet instead of decorating
it: drained noodles tossed in the sizzling, nutty foam until they
glisten like a bistro pasta. One sentence, no wasted words.
"""

import os
from pathlib import Path

MAX_CHARS = 180

TEXT = (
    "Toss the drained noodles and seasoning in sizzling garlic brown "
    "butter until each springy strand glistens, nutty and toasty, "
    "smelling of toasted hazelnuts and a Paris bistro."
)


def validate(text: str, max_chars: int) -> str:
    """Guard the contest constraints before anything is written."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or not text:
        raise ValueError("entry must be non-empty with no outer whitespace")
    if len(text) > max_chars:
        raise ValueError(f"entry is {len(text)} chars, cap is {max_chars}")
    return text


validate(TEXT, MAX_CHARS)


def write_entry(output_dir: Path, text: str) -> Path:
    """Write the one-line entry as UTF-8 with no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target = write_entry(output_dir, TEXT)
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
