"""Entry for "Your Cat's Name and Why It's Called That: One Line".

Writes one line of plain text -- the cat's name and the real reason
behind it -- to the output file, then proves the write byte-identical.

Output: $MAKEFUN_OUTPUT when set (a file path, or a directory holding
entry.txt), otherwise /output/entry.txt.

Gate (from RULES.txt): UTF-8 text of 1 to 280 characters, not only
white space, exactly one line.
"""

import hashlib
import os
import sys

ENTRY = (
    "Lem \u2014 named after glue, because the night I was sick he climbed "
    "onto my chest and refused to move, stuck to me like he'd been glued "
    "there to keep me warm."
)

MAX_CHARS = 280


def output_path() -> str:
    """Resolve the output file path from the environment."""
    raw = os.environ.get("MAKEFUN_OUTPUT", "").strip()
    if not raw:
        return "/output/entry.txt"
    if raw.endswith(".txt"):
        return raw
    return os.path.join(raw, "entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("entry must not contain control characters")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # Prove the write: re-read and compare bytes, so repeated runs are
    # byte-identical by construction, not by hope.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("verification failed: file differs from entry")
    digest = hashlib.sha256(written).hexdigest()
    print("entry: %s" % ENTRY)
    print("wrote %d characters (%d bytes) to %s" % (len(ENTRY), len(data), path))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
