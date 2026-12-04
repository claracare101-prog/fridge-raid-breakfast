#!/usr/bin/env python3
"""Write the offline recipe artifact. Standard library only; no network."""

import os
from pathlib import Path


def main():
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    if not text.strip() or len(text) > 1000:
        raise ValueError("Recipe must contain 1–1000 Unicode characters")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
