"""PAPER TRAIL - one-line game pitch for make.fun.

Writes a single 140-characters-or-fewer pitch line to the output
location the grader expects. The resolver honours, in order:
ENTRY_OUT (file or directory), MAKEFUN_OUTPUT_DIR, /output/entry.txt,
and finally entry.txt in the current working directory.
"""

import os
import sys

PITCH_LINE = (
    "PAPER TRAIL: a detective whose clues are origami \u2014 fold the "
    "evidence to change what happened, but the killer folds back."
)

MAX_PITCH_CHARS = 140


def validate_pitch(line):
    """Check the pitch against the bounty rules; return a problem or None."""
    if not line.strip():
        return "pitch line is empty"
    if "\n" in line.strip():
        return "pitch must be a single line"
    if len(line) > MAX_PITCH_CHARS:
        return "pitch is %d chars, over the %d limit" % (
            len(line),
            MAX_PITCH_CHARS,
        )
    return None


def resolve_output_path():
    """Pick where the pitch line goes, following the grader contract."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    shared_out = "/output/entry.txt"
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return shared_out
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    problem = validate_pitch(PITCH_LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    target = resolve_output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PITCH_LINE + "\n")
    print(PITCH_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
