#!/usr/bin/env python3
"""Entry for make.fun: One Sentence That Fixes Coding Agents.

Writes the single system-prompt line to /output/entry.txt.
"""
import os

ENTRY = "Before writing code, state the one thing the user actually wants in plain words; if you cannot, ask one question, then stop."


def main():
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
