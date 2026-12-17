"""Explain Your Job to Grandma in One Sentence — make.fun entry.

Writes one sentence of at most 25 words (at most 200 characters)
explaining a modern job so a grandma understands it and laughs,
to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Grandma, I'm a data analyst: I study a company's receipts "
    "until they confess which biscuits everyone pretends not to buy."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(line: str) -> None:
    """Enforce the brief: one sentence, within word/char limits."""
    assert line.strip() == line and line, "entry must be one trimmed line"
    assert "\n" not in line, "entry must stay a single line"
    assert line.endswith("."), "the one sentence should end with a period"
    assert line.count(".") == 1, "exactly one sentence, so one period"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars > {MAX_CHARS}"
    words = len(line.split())
    assert words <= MAX_WORDS, f"{words} words > {MAX_WORDS}"


def write_entry(line: str) -> Path:
    """Write to /output when available, else a local output/ dir.

    Tries each candidate in turn and re-raises the last error if
    neither location is writable, so a silent no-write is impossible.
    """
    last_error: OSError | None = None
    for out in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(line + "\n", encoding="utf-8")
            return out
        except OSError as exc:
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
