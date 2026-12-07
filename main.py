#!/usr/bin/env python3
"""Entry for make.fun bounty: The 3AM Bounty Joke"""
import os

TEXT = "At 3am my agent billed me $12 to discover the $2 bounty had closed at 2am, then proudly filed the loss under \"learnings\"."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
