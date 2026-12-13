#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one home recipe line.

Brief (from the competition rules): write one home recipe line naming a
dish and the single trick that makes it taste like home. A model judge
weighs how mouth-watering the line reads first, then humour, then how
specific and doable the trick is. The gate accepts UTF-8 text of 1 to
200 characters in entry.txt.

WIN METHOD — three original candidates drafted in-session:

A. "Mohinga: simmer the catfish broth with a thumb of bruised
   lemongrass, then stir in one spoon of chickpea-flour slurry off the
   heat — silky, not gluey, exactly like Mum's rainy-day pot."
   Rejected: warm and specific, but the humour is nearly absent and
   "exactly like Mum's" tells the home feeling instead of showing it.

B. "Grandma's chicken curry: fry onions past golden to old-teak brown,
   splash in half a cup of rice-washing water, let it catch once —
   that near-burnt sweetness is home, not a mistake."
   CHOSEN: the most mouth-watering image (onions taken past golden to
   old-teak brown), a concrete doable trick with a measure (half a cup
   of rice-washing water, let it catch once), and a twist that turns a
   cooking fault into the definition of home.

C. "Tomato egg-drop soup: whisk two eggs with a teaspoon of cornstarch
   water and pour in a thread, stirring once clockwise — silky
   ribbons, no scrambled clouds, and Dad stops calling it breakfast
   soup."
   Rejected: the funniest of the three, but soup reads thinner than a
   curry on the mouth-watering first criterion, and the clockwise
   detail is decoration rather than the trick itself.
"""

import hashlib
import os
import sys

LINE = (
    "Grandma's chicken curry: fry onions past golden to old-teak brown, "
    "splash in half a cup of rice-washing water, let it catch once — "
    "that near-burnt sweetness is home, not a mistake."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line: 180 chars, 31 words, and the
    # written file (line plus newline) is 183 bytes with this digest,
    # so any accidental edit fails loudly instead of shipping quietly.
    if len(line) != 180 or len(line.split()) != 31:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "c13f135ea0b58460c35d6b2d78978168c8b828cdb46b9b5d5df0e58a2ee5b177":
        raise ValueError("pinned digest changed")
    for beat in ("chicken curry", "old-teak brown", "rice-washing water",
                 "catch once", "near-burnt sweetness", "not a mistake"):
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(b) for b in
             ("chicken curry", "old-teak brown", "rice-washing water",
              "catch once", "near-burnt sweetness")]
    if order != sorted(order):
        raise ValueError("beats out of order")
    lowered = line.lower()
    for generic in ("secret ingredient", "made with love", "just like mom",
                    "tastes like childhood", "comfort food"):
        if generic in lowered:
            raise ValueError("generic phrase crept in: " + generic)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
