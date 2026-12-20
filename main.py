#!/usr/bin/env python3
"""One sentence for the moment the Wi-Fi dies (max 240 chars).

Candidates considered:
1. "The Wi-Fi died and suddenly everyone in the house remembered they had legs, voices, and relatives."
2. "When the Wi-Fi died, my whole family emerged from their rooms like villagers after a storm, blinking at each other and asking if anyone remembered how conversation worked."
3. "No Wi-Fi, no mercy: the router blinked red and the house turned into a museum of people holding dead phones."

Winner reasoning: candidate 2 wins because the family emerging like storm
survivors is a clear, funny image with a relatable payoff about forgotten
conversation, and it stays one clean sentence under the character limit.
"""

import os
from pathlib import Path

ENTRY = "When the Wi-Fi died, my family emerged from their rooms like villagers after a storm, phones raised to the sky, suddenly forced to remember each other's names."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
