import os
from pathlib import Path


LINE = (
    "Sorry I'm late; a goose sat in front of my car, locked eyes with me, "
    "and I wasn't making that HR's problem before coffee."
)


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be one line of 1-140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
