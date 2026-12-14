#!/usr/bin/env python3
"""Print a one-line note and save it to /output/entry.txt."""

from pathlib import Path

NOTE = (
    "You talk in your sleep. Last night: 'more rice.' "
    "So there's rice. No idea what we're celebrating, but I'm in."
)


def emit(note: str) -> None:
    """Write *note* verbatim (UTF-8, no trailing newline), then print it."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so no newline translation can creep in.
    (output_dir / "entry.txt").write_bytes(note.encode("utf-8"))
    print(note)


def main() -> None:
    emit(NOTE)


if __name__ == "__main__":
    main()
