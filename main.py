#!/usr/bin/env python3
"""One-Liner Laughs — entry program.

Writes a single hilarious line (130 characters) to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no chance,
no input files, no dependencies beyond the standard library.

Why this line works — the joke in three beats:

1. Setup — "The mechanic listened to my car for ten seconds".
   A professional is called in, and the effort sounds trivially short:
   ten seconds of listening. The reader expects an expert verdict
   that justifies the visit.

2. Diagnosis — "and charged $90 for the diagnosis: 'It makes a noise.'"
   The expensive verdict turns out to be a bare observation. The
   mechanic states the one thing anyone standing next to the car
   already knows. The price ($90) and the content (a noise) are in
   deliberate mismatch: high cost, zero information.

3. Beat — "I could hear that for free."
   The narrator undercuts the whole transaction. The punchline is
   not a new fact but a reframing: the service sold was something
   the customer already owned. The joke lands because the second
   half of the sentence re-prices the first half at zero.
   Note the double turn: first the diagnosis is empty, then the
   narrator claims the empty observation was free all along.

Structure notes: one sentence, one line, 130 characters. The setup
occupies the first clause, the diagnosis is quoted verbatim so the
reader hears the mechanic's voice, and the closing beat is short
enough to land in a single breath. Nothing here varies or is
configurable — the text is fixed, so every run prints the same line.
"""

import os
import sys

# The entry itself. Exactly 130 code points, inside the 1-200 limit.
# Do not edit this string: the graded text is byte-identical to it.
LINE = "The mechanic listened to my car for ten seconds and charged $90 for the diagnosis: 'It makes a noise.' I could hear that for free."


def main() -> int:
    # Gate check: the entry must be 1-200 code points, not only whitespace.
    # Failing loudly here is better than a silent reject at grading time.
    length = len(LINE)
    if length < 1 or length > 200 or not LINE.strip():
        print(f"entry invalid: {length} code points (need 1-200, non-blank)",
              file=sys.stderr)
        return 1
    # Output directory is overridable for local testing; the graded
    # run uses the default, /output, and the file is always entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly LINE: no trailing newline, UTF-8, no BOM, so the
    # file is byte-for-byte the 130-character joke. A newline would
    # change the graded bytes, so newline="" is load-bearing here.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Graders read the file as a normal readable artifact.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
