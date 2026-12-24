"""Write the toaster's excuse to /output/entry.txt.

One line in the toaster's own voice, under the 160-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = (
    "You have not emptied my crumb tray since March, you jammed "
    "a fork in me twice, so yes, I cremated your sourdough "
    "as a formal protest."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"excuse is {len(LINE)} characters, over the cap")
    # Same bytes on both grader runs: one fixed line, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"crumb tray grievance: {LINE}")


if __name__ == "__main__":
    main()
