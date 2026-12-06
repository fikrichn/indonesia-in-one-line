"""Indonesia in One Line — entry program.

Writes the one-line entry text to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "From sunrise over Bromo's sea of sand to sunset rendang in Padang, "
    "Indonesia is seventeen thousand islands of volcanoes, jungle, and "
    "warm smiles \u2014 come once, and you'll spend forever planning your return."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
