"""Assemble, validate, and export the Rename the Planet competition entry."""

from pathlib import Path
import sys


PLANET = "Jupiter"
NEW_NAME = "The Never-Ending Meeting"
REASON = (
    "its Great Red Spot storm has raged for 300 years "
    "and nobody knows how to end it."
)
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARACTERS = 1
MAX_CHARACTERS = 200


def assemble_entry(planet: str, new_name: str, reason: str) -> str:
    """Combine the named parts using the exact competition sentence format."""
    parts = {"planet": planet, "new name": new_name, "reason": reason}
    for label, value in parts.items():
        if not isinstance(value, str):
            raise ValueError(f"The {label} must be text.")
        if not value.strip():
            raise ValueError(f"The {label} must contain non-whitespace text.")
    return f"{planet} — rename it {new_name}, because {reason}"


def validate_entry(entry: str, planet: str, new_name: str, reason: str) -> bytes:
    """Validate content and return the strict UTF-8 representation to export."""
    if not entry.strip():
        raise ValueError("The entry must contain non-whitespace text.")
    if len(entry.splitlines()) != 1:
        raise ValueError("The entry must be a single line.")
    if any(character in entry for character in "\r\n"):
        raise ValueError("The entry cannot contain a line terminator.")
    character_count = len(entry)
    if not MIN_CHARACTERS <= character_count <= MAX_CHARACTERS:
        raise ValueError("The entry must contain between 1 and 200 characters.")
    if not planet or not entry.startswith(f"{planet} — rename it "):
        raise ValueError("The entry must start with the planet name followed by ' — rename it '.")
    if not new_name or new_name not in entry:
        raise ValueError("The entry must contain the new name.")
    why_marker = ", because "
    if why_marker not in entry:
        raise ValueError("The entry must contain a why-clause beginning with because.")
    explanation = entry.partition(why_marker)[2]
    if not reason.strip() or explanation != reason:
        raise ValueError("The why-clause must contain the complete reason.")
    encoded = entry.encode("utf-8", errors="strict")
    if encoded.decode("utf-8", errors="strict") != entry:
        raise ValueError("The entry must round-trip through UTF-8 unchanged.")
    return encoded


def write_entry(destination: Path, content: bytes) -> None:
    """Create the output directory and write exact bytes without a newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    bytes_written = destination.write_bytes(content)
    if bytes_written != len(content):
        raise OSError("The output write did not include the complete entry.")


def main() -> int:
    """Build and export the entry, reporting validation or filesystem errors."""
    try:
        entry = assemble_entry(PLANET, NEW_NAME, REASON)
        encoded = validate_entry(entry, PLANET, NEW_NAME, REASON)
        write_entry(OUTPUT_PATH, encoded)
    except (ValueError, UnicodeError, OSError) as error:
        print(f"Entry generation failed: {error}", file=sys.stderr)
        return 1
    print(entry)
    print(f"Character count: {len(entry)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
