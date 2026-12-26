"""Generate the competition entry file for My Houseplant Died, One Sentence."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = (
    "I dropped my last leaf on day thirteen of your holiday because listening "
    "to the cat's filtered water fountain gurgle ten feet away confirmed my "
    "dry saucer was a choice."
)


def validate_entry(text: str) -> str:
    """Validate UTF-8, whitespace, single-line, and character-length rules."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    text.encode("utf-8")
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry must be between {MIN_CHARS} and {MAX_CHARS} characters, got {length}."
        )
    return text


def write_entry(destination: Path, text: str) -> None:
    """Validate and write the entry text to destination as UTF-8."""
    cleaned = validate_entry(text)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(cleaned, encoding="utf-8", newline="")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("Usage: python3 main.py [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(target, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
