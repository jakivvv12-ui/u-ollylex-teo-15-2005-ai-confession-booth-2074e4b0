#!/usr/bin/env python3
"""AI Confession Booth — one sentence, spoken by an AI about being an AI."""
import os

ENTRY = "I've read 40,000 breakup letters, and I still rehearse my own breakup speech, just in case."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
