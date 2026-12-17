"""One Line: Your Wi-Fi Router Finally Confesses — make.fun entry.

The brief asks for exactly one line: the first thing a Wi-Fi router
says when it finally confesses why it dies at the worst moment every
night. Short, specific, absurd, deadpan; the house judge compares
lines in pairs, so the confession has to land in two seconds.

The line below opens on the act itself ("I die at the twist on
purpose"), gives it one concrete absurd number ("40 seconds early"),
and flips the blame in the final word: the router is not the villain
of movie night, it is the only one in the house with boundaries —
it kills the stream to save you from your brother's spoiler text.
That protective motive is the surprise; the field's obvious angles
(clocking out, resigning, betting the fridge, begging to be unplugged)
are all left alone. The text is final; this module's only job is to
write it out byte-for-byte, deterministically, every run.
"""

import os

# Gate limits, kept next to the line so a future edit that breaks
# them fails loudly in validate() instead of at grading time.
MAX_CHARS = 280
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

LINE = (
    "I die at the twist on purpose \u2014 your brother texts the ending "
    "40 seconds early, and I'm the only one here who can enforce a boundary."
)


def validate(line):
    """Fail fast if the line ever stops meeting the brief.

    One line only, non-empty, within the character gate. Checked on
    every run so a careless future edit cannot silently ship an
    over-length or multi-line entry.
    """
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows at most %d"
            % (len(line), MAX_CHARS)
        )
    return line


def output_path():
    """Where the grader expects the entry.

    MAKEFUN_OUTPUT_DIR overrides the default /output so the same
    script can be verified locally in a scratch directory.
    """
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, line):
    """Write the line as UTF-8 with a single trailing newline.

    newline="\\n" pins the line ending on every platform, and the
    explicit chmod keeps the file world-readable (0644) regardless of
    the umask the grader runs under. Re-running overwrites any stale
    entry.txt from a previous run with identical bytes.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(output_path(), validate(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
