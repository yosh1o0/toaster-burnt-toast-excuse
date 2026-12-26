"""One-line excuse from a toaster that burnt the breakfast toast.

Draft candidates:
1. Sorry, I got distracted and the toast paid for it.
2. You haven't emptied my crumb tray since Easter, so I promoted
   your toast to charcoal and called it the only honest setting left.
3. The dial said golden, my heart said revenge, and the smoke alarm
   got the final review.

Candidate 2 names a specific grudge, the neglected crumb tray;
candidate 1 is generic and candidate 3 spreads the joke too thin.

Revision: candidate 2's ending was abstract, so the final line
makes the toaster confess it held the toast down and ends on the
petty payoff of finally feeling heard.
"""

import os
from pathlib import Path

LINE = (
    "You haven't emptied my crumb tray since Easter, so I held your "
    "toast down, turned it to charcoal, and finally felt heard."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
