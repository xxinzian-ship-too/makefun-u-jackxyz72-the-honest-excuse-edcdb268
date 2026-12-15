#!/usr/bin/env python3
"""The Honest Excuse - make.fun entry, handwritten dec15 revision."""
# Revised dec15: gate-checked writer, output text unchanged.
import os
import sys
from pathlib import Path

TEXT = 'I missed the deadline because I spent Tuesday making the spreadsheet beautiful, Wednesday discovering it was the wrong spreadsheet, and Thursday too embarrassed to tell you before the meeting.'
MAX_CHARS = 280
MAX_WORDS = None
OUT_NAME = "entry.txt"
MARKERS = ()


def gate_error(text):
    if not text.strip():
        return "gate: text is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"gate: text is {len(text.split())} words, over the {MAX_WORDS} limit"
    for marker in MARKERS:
        if marker not in text:
            return f"gate: text is missing required element {marker!r}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate: text is not valid UTF-8: {exc}"
    return None


def write_entry(text, out_dir):
    path = Path(out_dir) / OUT_NAME
    tmp_path = path.with_suffix(".txt.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_bytes((text + "\n").encode("utf-8"))
        tmp_path.chmod(0o644)
        tmp_path.replace(path)
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        try:
            tmp_path.unlink()
        except OSError:
            pass
        return 1
    with open(path, encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != text + "\n":
        print(f"error: wrote {path} but contents do not match", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main():
    error = gate_error(TEXT)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return write_entry(TEXT, out_dir)


if __name__ == "__main__":
    raise SystemExit(main())
