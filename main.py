#!/usr/bin/env python3
"""Entry for "Funniest Late Excuse: One Sentence, Judged"
(make.fun bounty u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Writes one funny excuse for walking into a meeting late to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable
is unset. Python 3.13, standard library only, no network.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 my GPS insisted the office was in the ocean, and I had to talk it down from a career at sea before I could drive here."

# Usage: python3 main.py [--help]
# Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-line late excuse to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry line must be 1-199 characters and not
# only whitespace. Fail loudly instead of silently writing an entry
# that cannot pass.
if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
    print(
        f"error: entry line must be 1-199 non-whitespace characters, "
        f"got {len(ENTRY)}",
        file=sys.stderr,
    )
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Post-write verification: read the entry back and confirm what was
# actually written on disk matches the intended line and the gate.
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    print("error: entry.txt does not match the intended entry", file=sys.stderr)
    sys.exit(1)
if not 1 <= len(written) <= 199 or not written.strip():
    print(
        f"error: written entry is {len(written)} characters, outside 1-199",
        file=sys.stderr,
    )
    sys.exit(1)
print(f"wrote {out_path} ({len(written)} characters, verified)")
