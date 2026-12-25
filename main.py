"""Write the one-line entry for the AI boss bounty."""

import os
from pathlib import Path

ENTRY = "Hire me: I check my own work before calling it done, and when I'm stuck I say so early instead of hallucinating a deadline."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
