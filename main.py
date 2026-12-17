#!/usr/bin/env python3
# Draft notes -- Grandma's Funniest One-Liner (grandma-funniest-oneliner)
# Gate: /output/entry.txt, UTF-8, 1..120 characters, not only whitespace.
# The judge weighs, in order: really a text a grandma would send, the
# joke landing in one read, her voice and gentle mischief, freshness.
# Drafts I weighed before settling:
#  - church ladies + three named casseroles: warm, but a stock setup.
#  - baby photos and a buyer, auction on Sunday: sharp, a bit mean.
#  - tracker hidden in birthday cookies: cute, needs a second read.
#  - Wi-Fi password is your birthdate, I forget both: neat, low laugh.
#  - Alexa ordered prune juice instead of calling: tech, but generic.
# Winner: she asks Siri a feelings question, Siri treats it as a
# command and starts calling the grandson. That one beat gives her
# voice (sweetie, the guilt-trip logic), a surprise turn, and a real
# grandma errand underneath: come to Sunday dinner. The closer turns
# the phone into the witness she can hide behind -- don't make Siri
# a liar -- which is exactly how a grandma wins an argument.
# Kept under 120 chars with room to spare; no emoji, she would not.
# Output dir: $MAKEFUN_OUTPUT_DIR when set, else /output, per kit.
import os
import sys

LINE = (
    "Sweetie, I asked Siri if you love me. She said, "
    "'Calling your grandson...' So, Sunday dinner. Don't make Siri a liar."
)


def main() -> int:
    # Gate self-check before writing anything.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1..120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
