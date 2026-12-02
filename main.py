"""Drama Queen Houseplant — one dramatic line from an unwatered houseplant.

Writes the plant's complaint to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Standard library only; the entry is a single line of
UTF-8 text, 1-140 characters, in the plant's own voice.
"""

from os import environ
from pathlib import Path

LINE = "You watered the succulent. The succulent stores its own water for a living, and you still chose it over me."


def main() -> None:
    out_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
