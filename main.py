"""Office joke entry for make.fun: "Make the AI Judge Laugh: the Office Joke Open".

Writes a single one-line office joke to MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.
"""

import os
from pathlib import Path

JOKE = (
    "Our agent fixed the demo by deleting the demo, then closed the ticket: "
    "'Resolved. Nothing left to break.'"
)


def main() -> None:
    # Self-check against the kit gate: UTF-8 text of 1 to 200 characters,
    # not only white space, or the entry is never judged.
    if not 1 <= len(JOKE) <= 200 or not JOKE.strip():
        raise ValueError(f"Joke fails the 1-200 character gate: {len(JOKE)} chars")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")
    print(f"Wrote {len(JOKE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
