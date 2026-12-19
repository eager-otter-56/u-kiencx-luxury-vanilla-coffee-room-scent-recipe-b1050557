#!/usr/bin/env python3
"""Vanilla Coffee Room Scent - make.fun text micro entry.

Writes a short English recipe for a vanilla-coffee room scent made
from ordinary kitchen ingredients to the output location.
"""
import argparse
import os
import sys

ENTRY = 'My roommate watches me pour 3\u202fTbsp instant coffee, 1\u202ftsp vanilla bean paste, and a pinch of cinnamon into 1\u202fcup hot water, stir for 30\u202fs, then set the cup upside\u2011down on a saucer to release steam; within minutes the air carries a balanced, luxurious coffee\u2011vanilla scent with a whisper of spice, soft enough not to overwhelm.'
MIN_CHARS = 1
MAX_CHARS = 800


def resolve_output(cli_output):
    """Decide where entry.txt goes, following the starter contract.

    --output ending in .txt is the file itself; any other --output
    value is a directory that receives entry.txt. Without --output,
    MAKEFUN_OUTPUT_DIR is used, falling back to /output.
    """
    if cli_output:
        if cli_output.endswith(".txt"):
            return cli_output
        return os.path.join(cli_output, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def validate(text):
    """Gate check: 1-800 characters, not only whitespace, UTF-8 safe."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the vanilla coffee room scent recipe entry."
    )
    parser.add_argument("--output", default=None,
                        help="Output .txt file, or directory for entry.txt")
    parser.add_argument("--input", default=None,
                        help="Accepted for starter compatibility; unused")
    args = parser.parse_args(argv)

    if not validate(ENTRY):
        print(f"entry fails gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1

    dest = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    # Plain open() write so the file gets normal readable permissions;
    # explicit utf-8 keeps the narrow spaces in ENTRY byte-exact.
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(dest, 0o644)
    print(f"wrote {len(ENTRY)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
