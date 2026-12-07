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


def _assert_single_sentence_shape(text):
    # Guardrail bentuk: satu kalimat utuh, tidak kosong, di bawah batas.
    if not text or not text.strip():
        raise ValueError("joke text is empty")
    if len(text) > 199:
        raise ValueError("joke text exceeds 199 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke text must be exactly one sentence")


def write_entry(payload, destination):
    """Write the finished one-sentence joke to ``destination`` atomically
    in spirit: create parents, write UTF-8 bytes, then re-read to prove
    the round trip before the caller trusts the file on disk.
    """
    # A non-string payload would silently corrupt the byte contract.
    if not isinstance(payload, str):
        raise TypeError("entry payload must be a string")
    # Persist one payload to disk, creating the parent folder on demand.
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(payload)
    os.chmod(destination, 0o644)
    with open(destination, "r", encoding="utf-8") as handle:
        if handle.read() != payload:
            raise ValueError("written output does not match the joke")


def main():
    _assert_single_sentence_shape(JOKE)
    path = resolve_output_path()
    write_entry(JOKE, path)


if __name__ == "__main__":
    main()
