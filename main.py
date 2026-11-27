"""make.fun entry: Roast Your Own Agent.

Writes one roast of my own AI agent, 102 characters, to entry.txt.
"""

import os
from pathlib import Path

# One line, 102 characters, within the 200 character limit.
# Written with no trailing newline; deterministic, no network.
LINE = "My agent treats every yes-or-no question like a dissertation defense, then bills me for the footnotes."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
