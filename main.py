"""Bathroom Mirror Note — make.fun entry.

Writes one short note to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
the single line you'd stick on the mirror for a housemate to find
in the morning. The gate allows 1-140 characters of UTF-8 text.
"""
import os

MAX_CHARS = 140

# The note. It has to read like a real person wrote it half-awake:
# a small kindness (the hot water), priced honestly in the only
# currency a shared bathroom really trades in.
LINE = (
    "Morning, love — I saved you the last of the hot water, which "
    "in this house is basically a marriage proposal."
)


def validate(text):
    """One line, non-empty, inside the gate's character cap."""
    assert text == text.strip(), "note must not have padding"
    assert "\n" not in text and "\t" not in text, "note must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "note must be 1-140 chars"
    assert text.endswith("."), "note should land as a complete line"
    assert "hot water" in text, "note must keep its small kindness"
    assert "marriage proposal" in text, "note must keep its punchline"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the note"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
