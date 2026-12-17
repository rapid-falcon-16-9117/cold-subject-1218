"""One reusable cold-email subject-line formula, with a filled example."""

from os import environ, makedirs
from os.path import join

FORMULA_AND_EXAMPLE = (
    "Formula: Saw [specific leak] at [Company] — [number]-minute fix for [metric] "
    "/ Example: Saw checkout drop-off at Bloomly — 12-minute fix for cart recovery"
)


def emit() -> None:
    words = FORMULA_AND_EXAMPLE.split()
    assert len(words) < 40, "formula plus example must stay under 40 words"
    assert len(FORMULA_AND_EXAMPLE) <= 280, "subject-line entry over 280 characters"
    folder = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as stream:
        stream.write(FORMULA_AND_EXAMPLE + "\n")


if __name__ == "__main__":
    emit()
