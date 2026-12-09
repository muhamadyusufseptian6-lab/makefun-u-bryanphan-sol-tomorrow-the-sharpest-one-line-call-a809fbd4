import os
import sys

# One sentence: an exact SOL/USD price call for tomorrow (10 Dec 2026)
# plus the single catalyst behind it. Gate: UTF-8, 1-160 chars.
ENTRY = (
    "SOL closes at $65.40 tomorrow as traders who shorted it on the NSA "
    "quantum scare rush to buy back when their stop-losses fire."
)

# Fail loudly instead of writing an entry the gate would refuse.
if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
    print("entry violates the 1-160 char gate", file=sys.stderr)
    raise SystemExit(2)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
