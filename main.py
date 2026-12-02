"""Sunscreen for a Vampire — a one-line entry for make.fun.

The pitch that gets a six-hundred-year-old night owl to finally
buy sunscreen: after centuries of dodging daylight, one bottle
buys him brunch — the one meal immortality never covered.
"""

import os
from pathlib import Path

LINE = "Six centuries of dodging the sun, and one bottle fixes it — SPF 50, so you can finally attend your own brunch. Cape optional, daylight included."

MAX_CHARS = 199

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"LINE must be at most {MAX_CHARS} characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
