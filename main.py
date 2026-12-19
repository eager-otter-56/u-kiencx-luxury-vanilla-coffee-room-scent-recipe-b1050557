#!/usr/bin/env python3
"""Luxury vanilla coffee room scent recipe - make.fun text micro entry."""
import argparse
import os
import sys
from pathlib import Path

ENTRY = 'My roommate watches me pour 3\u202fTbsp instant coffee, 1\u202ftsp vanilla bean paste, and a pinch of cinnamon into 1\u202fcup hot water, stir for 30\u202fs, then set the cup upside‑down on a saucer to release steam; within minutes the air carries a balanced, luxurious coffee‑vanilla scent with a whisper of spice, soft enough not to overwhelm.'
MAX_CHARS = 800

def output_path(cli_output=None):
    if cli_output:
        p = Path(cli_output)
        return p / "entry.txt" if p.is_dir() or cli_output.endswith("/") else p
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    return Path("/output/entry.txt")

def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None, help="Output file or directory")
    parser.add_argument("--input", default=None, help="Ignored; accepted for starter compatibility")
    args = parser.parse_args(argv)
    if len(ENTRY) > MAX_CHARS:
        print(f"entry too long: {len(ENTRY)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    dest = output_path(args.output)
    dest.parent.mkdir(parents=True, exist_ok=True)
    # write_bytes avoids any platform newline translation; the entry
    # contains U+202F narrow spaces that must survive byte-exact.
    dest.write_bytes(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} chars to {dest}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
