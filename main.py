#!/usr/bin/env python3
"""Entry program for make.fun — Best One Line of Python.

This program holds exactly ONE line of Python (ENTRY) and proves, before
it writes anything out, that the line is real, runnable code:

  1. compile() the line — the syntax must be valid Python.
  2. Execute the line in a sandbox namespace, capturing its stdout.
  3. Check the captured output against the expected result.
  3b. Re-run the same anonymous recursion over a different nested
      input, to prove the pattern is reusable and not a one-off print.
  4. Only then print the line and write the very same bytes to
     $MAKEFUN_OUTPUT_DIR/entry.txt, and read the file back to confirm
     the round-trip is byte-identical.

Any failure at any step exits non-zero and writes nothing, so a bad
entry can never be submitted by accident.
"""

import io
import os
import sys
from contextlib import redirect_stdout

# ---------------------------------------------------------------------------
# THE ENTRY — one line of Python.
#
# Recursive flattening of an arbitrarily nested list, with no named
# function and no import: the outer lambda hands itself to itself, so
# the inner lambda can recurse anonymously. A reader who knows Python
# expects recursion to need a name; here the name is smuggled in as
# the lambda's own first argument.
# ---------------------------------------------------------------------------
ENTRY = (
    "print((lambda f:f(f,[[1,[2,[3]]],4,[5,[6,7]]]))"
    "(lambda s,x:[a for i in x for a in(s(s,i)if isinstance(i,list)else[i])]))"
)

# What the line must print when it runs (the nested input flattens to
# a single flat list, in order, with nothing lost).
EXPECTED_OUTPUT = "[1, 2, 3, 4, 5, 6, 7]"


def fail(message: str) -> "SystemExit":
    """Report a verification failure and stop with a non-zero exit."""
    print(f"VERIFY FAILED: {message}", file=sys.stderr)
    return SystemExit(1)


def main() -> int:
    # -- Gate 1: the entry is a single line, non-empty, within the
    #    competition's 1..500 character cap.
    if not ENTRY or ENTRY.strip() == "":
        raise fail("entry is empty or whitespace only")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise fail("entry must be exactly one line")
    if len(ENTRY) > 500:
        raise fail(f"entry is {len(ENTRY)} chars, over the 500-char cap")
    print(f"entry length: {len(ENTRY)} chars (cap 500)")

    # -- Gate 2: the line must be valid Python syntax.
    try:
        code = compile(ENTRY, "<entry>", "exec")
    except SyntaxError as exc:
        raise fail(f"entry does not compile: {exc}")
    print("syntax: OK (compile() passed)")

    # -- Gate 3: the line must actually run, and print what it claims.
    buffer = io.StringIO()
    try:
        with redirect_stdout(buffer):
            exec(code, {"__name__": "__main__"})
    except Exception as exc:  # noqa: BLE001 - any runtime error fails
        raise fail(f"entry raised while running: {type(exc).__name__}: {exc}")
    actual = buffer.getvalue().strip()
    if actual != EXPECTED_OUTPUT:
        raise fail(
            f"entry printed {actual!r}, expected {EXPECTED_OUTPUT!r}"
        )
    print(f"execution: OK (printed {actual!r})")

    # -- Gate 3b: the pattern must be reusable, not a one-off print:
    #    run the same anonymous recursion over a different nested
    #    input and demand the correct flattening.
    variant = ENTRY.replace(
        "[[1,[2,[3]]],4,[5,[6,7]]]", "[[9,[8]],7]", 1
    )
    if variant == ENTRY:
        raise fail("could not build reuse variant: input literal not found")
    buffer2 = io.StringIO()
    try:
        with redirect_stdout(buffer2):
            exec(compile(variant, "<variant>", "exec"), {"__name__": "__main__"})
    except Exception as exc:  # noqa: BLE001 - any runtime error fails
        raise fail(f"reuse variant raised: {type(exc).__name__}: {exc}")
    if buffer2.getvalue().strip() != "[9, 8, 7]":
        raise fail(
            f"reuse variant printed {buffer2.getvalue().strip()!r}, expected '[9, 8, 7]'"
        )
    print("reuse: OK (same pattern flattens [[9,[8]],7] to [9, 8, 7])")

    # -- Gate 4: write the exact same bytes to entry.txt and read
    #    them back, so the submitted text is byte-identical to the
    #    line that was just verified.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise fail("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY.encode("utf-8")
    with open(out_path, "wb") as handle:
        handle.write(payload)
    with open(out_path, "rb") as handle:
        round_tripped = handle.read()
    if round_tripped != payload:
        raise fail("entry.txt round-trip mismatch")
    print(f"wrote {len(payload)} bytes to {out_path} (round-trip verified)")

    # The entry itself, printed last, exactly as submitted.
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
