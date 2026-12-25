"""Elf label mixup — write the one-line entry to ``entry.txt``.

Santa's excuse gets a generous 200 characters, but it is still one line
and one line only. :func:`_validate` guards that contract — no embedded
newlines, non-empty, within budget — before :func:`main` writes anything,
so a careless edit cannot produce a disqualified submission.

The file goes to ``/output/entry.txt`` for the bounty runner, or to
``./output/entry.txt`` when ``/output`` cannot be used. The exit code is
``0`` on success and ``1`` if validation fails.
"""

import sys
from pathlib import Path

LINE = "The elves mixed up the labels after the reindeer bumped the sack — your gift is currently delighting a very confused penguin."
MAX_CHARS = 200
ENTRY_FILENAME = "entry.txt"
PRIMARY_OUTPUT_DIR = Path("/output")


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(PRIMARY_OUTPUT_DIR)
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
