"""Late-work entry: funniest one-line excuse for being late, <=140.

He beat the traffic, celebrated with coffee, then realised the cafe
was farther from work than his house. Victory, treat, geography.
"""

from pathlib import Path

ENTRY = "Sorry I'm late: I beat the traffic, celebrated with coffee, then realised the cafe was farther from work than my house."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140
MAX_WORDS = None
BEATS = ('late', 'traffic', 'coffee', 'cafe')


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, cap is {MAX_WORDS}")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"entry lost its {beat!r} beat")
    if "http" in text.lower() or "#" in text:
        raise ValueError("no URLs or hashtags")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if "  " in text:
        raise ValueError("single spaces only, it is one spoken excuse")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"late-work ready ({len(final)}/{MAX_CHARS} chars, {len(final.split())} words): {final}")


if __name__ == "__main__":
    main()
