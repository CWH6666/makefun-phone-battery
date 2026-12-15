#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — make.fun entry.

Drafts considered (one line, <=25 words, battery at its last 3%):
  1. "I'm at 3% because you spent 41 minutes choosing a takeaway,
      ordered the usual, then asked me for directions to your own sofa."
      Specific, but the sofa gag lands softer than a relationship twist.
  2. "Last 3%: you charged me to 100%, left the cable at home, and
      called it 'living in the moment.'" Neat, a little too tidy.
  3. "I'm dying at 3% while you watch 'How to Save Battery' at full
      brightness." Meta, but anyone could write it.
  4. Chosen: a four-minute sunset video (where the charge actually
     went), a one-letter reply to mum (the owner's real priorities),
     then the battery turning the accusation around — commitment
     issues. Concrete scene + object + small twist, deadpan witness.
"""
import os
from pathlib import Path

# Revision: split into two sentences so "3% left." lands as the deadpan
# verdict first, and the evidence (sunset, 'k') follows as the charge sheet.
ENTRY = (
    "3% left. You filmed a four-minute sunset, replied 'k' to your mum, "
    "and somehow I'm the one with commitment issues."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words, limit 25"
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
