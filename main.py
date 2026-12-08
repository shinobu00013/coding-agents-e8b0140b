#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets the hallucinated-API failure mode: before calling a function
you have not seen defined, confirm its name, arguments, and return type in
its source or docs; if you cannot verify it, say so instead of guessing.
"""

import os

SENTENCE = "Before calling any function you have not seen defined here, confirm its name, arguments, and return type in its source or docs; if you cannot verify it, say so instead of guessing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
