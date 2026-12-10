"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes the competition's one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then reads the file back and verifies its
contents are byte-identical to the punchline and within the 1-140
character gate. No network, no dependencies, fully deterministic.
"""

import os
import sys

# The joke, exactly as entered. One line, 95 ASCII characters, no
# trailing newline: the gate reads /output/entry.txt as UTF-8 and
# requires 1-140 characters that are not whitespace only.
PUNCHLINE = (
    "My phone died at 1% and my thumb kept scrolling the black "
    "screen. It hadn't heard the news yet."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text):
    """Check one candidate entry line against the competition gate."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        return False, (
            "entry is %d characters, must be %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    if not text.strip():
        return False, "entry is whitespace only"
    if any(ord(ch) > 127 for ch in text):
        return False, "entry must be plain ASCII"
    return True, ""


def output_path():
    """Resolve the output file from the environment, with the default."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    """Write the punchline with no trailing newline, then verify it."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    # Read the file back and verify it is exactly what we meant to write.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        return False, "written file differs from the punchline"
    ok, reason = validate(written)
    if not ok:
        return False, reason
    return True, ""


def main():
    """Validate the punchline, write it, and verify the written file."""
    ok, reason = validate(PUNCHLINE)
    if not ok:
        print("invalid punchline: %s" % reason, file=sys.stderr)
        return 1

    path = output_path()
    ok, reason = write_entry(path, PUNCHLINE)
    if not ok:
        print("failed to write entry: %s" % reason, file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(PUNCHLINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
