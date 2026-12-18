"""Meeting excuse entry.

Writes the chosen one-sentence excuse into the output folder and
then audits the file: one line, inside the character gate, inside
the word gate, and identical to the sentence picked in
CANDIDATES.md.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I set 14 alarms and labeled it 'do not forget,' then "
    "spent the meeting wondering what I wasn't forgetting."
)


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    return target


def audit(target: Path) -> None:
    written = target.read_text(encoding="utf-8")
    words = written.split()
    assert "\n" not in written, "the excuse must stay a single line"
    assert written == EXCUSE, "file on disk differs from the chosen sentence"
    assert 1 <= len(written) <= 150, f"length {len(written)} breaks the gate"
    assert len(words) <= 20, f"{len(words)} words breaks the word gate"
    print(f"audited entry.txt: {len(written)} characters, {len(words)} words, one sentence")


if __name__ == "__main__":
    audit(emit())
