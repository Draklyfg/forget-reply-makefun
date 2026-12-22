"""One late-reply excuse, delivered as a plain text file."""

import os
from pathlib import Path

# tightened: exact photo count up front, punchline parked on the last word
ENTRY = (
    "Sorry, your text got buried under 214 family-group photos of my "
    "aunt's tomatoes, and by the time I dug it out, the tomatoes had a sequel."
)


def drop_the_excuse() -> None:
    outbox = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outbox.mkdir(parents=True, exist_ok=True)
    (outbox / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    drop_the_excuse()
