"""make.fun entry: Prediction - Solana's Lowest Price in the Next 24 Hours.

Reads entry.txt (next to this file) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, printing it as well.
Gate: UTF-8 text, 1 to 180 characters, single line.
"""

import os

MAX_CHARS = 180


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(here, "entry.txt")
    if not os.path.isfile(entry_path):
        raise SystemExit("entry.txt not found next to main.py")
    with open(entry_path, encoding="utf-8") as f:
        text = f.read().strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(text)} outside gate 1..{MAX_CHARS}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 and ch not in "\n\t\r" for ch in text):
        raise SystemExit("entry contains control characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
