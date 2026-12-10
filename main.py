"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and the honest answer is no.
Deterministic: the same line, byte for byte, on every run.
"""

import os
from pathlib import Path

LINE = "I ran the tests on the code I meant to write. The code I actually shipped is still a surprise to both of us."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
