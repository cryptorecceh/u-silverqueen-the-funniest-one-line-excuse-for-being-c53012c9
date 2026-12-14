#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one single-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local testing).
Pure Python standard library; deterministic; no network.
"""
import os
import sys

LINE = (
    "Sorry I'm late, my daughter hid my car keys in her toy oven "
    "and charged me one pancake to bake them free."
)
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Return a list of gate problems; empty means the line is valid.

    The gate: UTF-8 text of 1 to 140 characters, not only white
    space, one line. The brief adds: a single sentence a real
    person would send when running behind.
    """
    problems = []
    if not text or not text.strip():
        problems.append("empty or whitespace only")
    if len(text) < MIN_CHARS:
        problems.append("under %d characters (%d)" % (MIN_CHARS, len(text)))
    if len(text) > MAX_CHARS:
        problems.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        problems.append("control character")
    if "http://" in text or "https://" in text:
        problems.append("contains a link")
    # One sentence: exactly one full stop, at the very end,
    # and no other sentence-ending punctuation.
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("not a single sentence ending in one full stop")
    if "!" in text or "?" in text:
        problems.append("extra sentence punctuation")
    return problems


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def run_check():
    problems = validate(LINE)
    print("line:", LINE)
    print("chars:", len(LINE), "(gate %d-%d)" % (MIN_CHARS, MAX_CHARS))
    print("words:", len(LINE.split()))
    print("lines:", LINE.count("\n") + 1)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "sentence.txt"), encoding="utf-8") as fh:
        saved = fh.read().rstrip("\n")
    print("sentence.txt matches LINE:", saved == LINE)
    if saved != LINE:
        problems.append("sentence.txt mismatch")
    if problems:
        print("CHECK FAIL:", "; ".join(problems))
        return 1
    print("CHECK OK")
    return 0


def main(argv):
    unknown = [a for a in argv if a not in ("--check", "--help", "-h")]
    if unknown:
        print("unknown argument:", " ".join(unknown), file=sys.stderr)
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    if "--help" in argv or "-h" in argv:
        print("usage: python3 main.py [--check]")
        print("  (no args)  write the excuse to /output/entry.txt")
        print("  --check    validate the line, write nothing")
        return 0
    if "--check" in argv:
        return run_check()
    problems = validate(LINE)
    if problems:
        print("refusing to write invalid line:", "; ".join(problems),
              file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
