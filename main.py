"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

The program writes one programmer joke to entry.txt: a standup that
ran long, told in a single line of at most 140 characters.
"""

import os
import sys

JOKE = "Standup ran so long that by the time it was my turn, the thing I was blocked on had fixed itself and broken again."

LIMIT = 140
EXPECTED_BYTES = 114


def validate(line):
    """Check a candidate line against the bounty gate.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason).
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > LIMIT:
        return False, f"line is {len(line)} characters, over the 140 limit"
    nbytes = len(line.encode("utf-8"))
    if nbytes != EXPECTED_BYTES:
        return False, f"line is {nbytes} bytes, expected {EXPECTED_BYTES}"
    return True, ""


def main():
    ok, reason = validate(JOKE)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = JOKE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(JOKE)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
