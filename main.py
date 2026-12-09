#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (128 characters) describing Maro, an orange tabby with a
torn left ear, to /output/entry.txt. The line carries the whole cat: how
he looks, how he acts, and what he has done.
"""
import os

LINE = (
    "Maro, my orange tabby with a torn left ear, stole my armchair in 2023 "
    "and wakes me at 4 a.m. by dropping my own sock on my face."
)


def main():
    # Gate in competition.yaml: 1-200 UTF-8 characters, one line.
    assert 1 <= len(LINE) <= 200, f"entry line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
