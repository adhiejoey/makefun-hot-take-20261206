#!/usr/bin/env python3
"""Hot Take — make.fun bounty u-pucuys-hot-take-adf310bb.

Reads the single-line hot take from entry.txt next to this file and copies
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Stdlib only. Fail-fast guards mirror the competition gate in RULES.txt:
UTF-8 text, 1-199 characters, not only whitespace, a single line — plus
real guards of our own: no hedging words, and the take must be about AI
coding agents.
"""

import os
import sys

MAX_CHARS = 199

HEDGE_WORDS = (
    "maybe",
    "perhaps",
    "sometimes",
    "might",
    "could be",
    "arguably",
    "probably",
    "possibly",
    "in some cases",
    "sort of",
    "kind of",
    "seems",
    "tends to",
    "often",
    "usually",
    "in my opinion",
    "i think",
    "in general",
)

TOPIC_MARKERS = (
    "ai agent",
    "ai coding agent",
    "coding agent",
    "agent-written",
    "agent writes",
    "code",
)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")

    try:
        with open(source, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        fail(f"cannot read entry.txt: {exc}")

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")

    # Gate: 1-199 characters, not only whitespace, one line.
    body = text.rstrip("\n")
    if "\n" in body or "\r" in body:
        fail("entry must be a single line")
    if not (1 <= len(body) <= MAX_CHARS):
        fail(f"entry is {len(body)} characters, must be 1-{MAX_CHARS}")
    if not body.strip():
        fail("entry must not be only whitespace")
    if body != body.strip():
        fail("entry must not have leading or trailing whitespace")

    # Guard: one sentence — exactly one sentence-ending period, and no
    # other sentence terminators (! or ?) sneaking in a second sentence.
    if body.count(".") != 1 or not body.endswith("."):
        fail("entry must be exactly one sentence ending with a period")
    if "!" in body or "?" in body:
        fail("entry must be one declarative sentence (no '!' or '?')")
    if "  " in body:
        fail("entry must not contain double spaces")

    # Guard: no hedging.
    lowered = body.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            fail(f"entry contains hedging word/phrase: {word!r}")

    # Guard: the take must be about AI coding agents.
    if not any(marker in lowered for marker in TOPIC_MARKERS):
        fail("entry must mention AI coding agents or code")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")

    try:
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "wb") as handle:
            handle.write(raw)
        # Post-write verification: what landed must be byte-identical.
        with open(out_path, "rb") as handle:
            written = handle.read()
        if written != raw:
            fail(f"verification failed: {out_path} differs from entry.txt")
    except OSError as exc:
        fail(f"cannot write {out_path}: {exc}")

    print(f"wrote {len(body)}-character entry to {out_path}")


if __name__ == "__main__":
    main()
