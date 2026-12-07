#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — v4 entry.

Writes one original one-sentence office-life joke to the output path
resolved as: ENTRY_OUTPUT env var, else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR
joined with "entry.txt", else /output/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import os

SEGMENTS = (
    "The office plant died, and HR sent a condolence email with a link ",
    "to the wellness portal, then marked the plant absent without leave.",
)


def build_entry():
    return "".join(SEGMENTS)


JOKE = build_entry()


def resolve_output_path():
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    if not JOKE or not JOKE.strip():
        raise ValueError("joke text is empty")
    if len(JOKE) > 199:
        raise ValueError("joke text exceeds 199 characters")
    if JOKE.count(".") != 1 or not JOKE.endswith("."):
        raise ValueError("joke text must be exactly one sentence")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != JOKE:
            raise ValueError("written output does not match the joke")


if __name__ == "__main__":
    main()
