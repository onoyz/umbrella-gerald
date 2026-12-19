"""The umbrella explains where it went.

Not lost: retired to a cafe stand on 4th Street, after being
opened indoors twice, blamed for bad luck, and left dripping
beside a mop named Gerald. In the umbrella's own voice.
"""

from pathlib import Path

ALIBI = (
    "I didn't vanish; I retired to the café stand on 4th Street "
    "after you opened me indoors twice, blamed me for bad luck, "
    "and left me dripping beside a mop named Gerald."
)
MAX_CHARS = 280
ENTRY = Path("/output/entry.txt")


def check_shape(line):
    """At most 280 characters, one line, no ragged edges."""
    if not line:
        raise ValueError("the umbrella said nothing")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line runs {len(line)} chars, max {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has stray edge whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line")


def confess():
    check_shape(ALIBI)
    ENTRY.parent.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(ALIBI, encoding="utf-8")
    if ENTRY.read_text(encoding="utf-8") != ALIBI:
        raise OSError("stored line does not match the source")
    print(f"umbrella alibi stored: {len(ALIBI)} of {MAX_CHARS} chars, {len(ALIBI.split())} words")


if __name__ == "__main__":
    confess()
