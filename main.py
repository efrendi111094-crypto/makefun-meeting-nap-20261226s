"""Synergy, 19 Times: a clean one-line excuse for a meeting nap."""

from pathlib import Path

OUT = Path("/output/entry.txt")

TEXT = (
    "Sorry, I woke at 2:47 p.m. thinking the budget slide was a lullaby; "
    "my notes just say 'synergy' 19 times and a drawing of soup."
)


MAX_CHARS = 160


def validate(text: str) -> str:
    """Gate guard: one clean line of 1-160 characters, no links."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    if "\n" in cleaned or "http" in cleaned:
        raise ValueError("entry must be a single line with no links")
    return cleaned


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(validate(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
