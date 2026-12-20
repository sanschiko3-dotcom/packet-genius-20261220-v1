"""
One genius upgrade for instant noodles: how I chose.

The obvious contenders, and why each lost:
  * A jammy six-minute egg. Lovely, but it sits on top like a guest who
    arrived after the party; the noodles underneath stay exactly as
    sad as the packet intended, and everyone has seen this photo.
  * Chili crisp by the spoonful. Heat and crunch, sure, yet it mostly
    shouts over the seasoning instead of transforming it, and half the
    audience already keeps a jar by the stove.
  * Kewpie mayo stirred through. Rich and clever, but the result reads
    as a hack, and the flavor turns heavy rather than fragrant.
  * Garlic brown butter. This is the one that changes the dish's
    identity. Butter foams, milk solids toast, garlic perfumes the fat,
    and the drained strands get lacquered instead of merely sauced.
    The packet seasoning still does its salty work, now carried by a
    nutty, toasty gloss that smells far more expensive than it is.

The sentence therefore follows the cooking order: drain, toss in the
sizzling butter, watch each springy strand glisten, then land on the
aroma. Toasted hazelnuts name the brown-butter flavor precisely, and
the Paris bistro comparison sells the upgrade in four words without
pretending a dorm-room packet became haute cuisine.

Length check: 174 characters against a 180 cap, one single sentence,
one final period, no exclamation or question marks. The restraint is
deliberate; a confident upgrade does not need to yell.
"""

import os
import sys
from pathlib import Path

BUTTERED_VERDICT = (
    "Toss the drained noodles and seasoning in sizzling garlic brown "
    "butter until each springy strand glistens, nutty and toasty, "
    "smelling of toasted hazelnuts and a Paris bistro."
)
CEILING = 180
MEASURED = 174


def proof_the_sentence(candidate):
    """Check the entry the way a cook proofs dough: thoroughly."""
    if not candidate:
        raise ValueError("an empty upgrade upgrades nothing")
    if candidate != candidate.strip():
        raise ValueError("trim the edges before serving")
    if any(mark in candidate for mark in ("\n", "\r", "\t")):
        raise ValueError("one line only, no breaks or tabs")
    if len(candidate) > CEILING:
        raise ValueError(f"past the {CEILING}-character ceiling")
    if len(candidate) != MEASURED:
        raise ValueError("sentence drifted from its measured 174 chars")
    if not candidate.endswith(".") or candidate.count(".") != 1:
        raise ValueError("exactly one period, and it closes the sentence")
    if "!" in candidate or "?" in candidate:
        raise ValueError("no shouting punctuation in a bistro")
    # Guard the actual thesis: if the brown butter or the bistro aroma
    # ever gets edited out, the sentence stops arguing its case.
    for anchor in ("garlic brown butter", "hazelnuts", "Paris bistro"):
        if anchor not in candidate:
            raise ValueError(f"missing the load-bearing phrase: {anchor}")
    if "  " in candidate:
        raise ValueError("double spaces would break the measured length")
    return candidate


def plate_it(sentence):
    """Serve the entry as UTF-8 with no trailing newline garnish."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    destination.mkdir(parents=True, exist_ok=True)
    plated = destination / "entry.txt"
    plated.write_text(sentence, encoding="utf-8")
    return plated


def main():
    sentence = proof_the_sentence(BUTTERED_VERDICT)
    where = plate_it(sentence)
    print(f"upgrade plated at {where} ({len(sentence)} chars)")
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
