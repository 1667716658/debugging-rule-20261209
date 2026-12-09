"""Write the one-sentence debugging rule entry (revised, re-verified)."""

import os
from pathlib import Path

ENTRY = (
    "When code returns success but nothing changed, assert the side "
    "effect, not the status code \u2014 green returns lie, state doesn't."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("entry must be one sentence of 1-200 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
