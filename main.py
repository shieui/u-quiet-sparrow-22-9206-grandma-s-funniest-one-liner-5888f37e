"""Grandma's Funniest One-Liner — one text, at most 120 characters.

Writes the single judged line to /output/entry.txt in the grader,
falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 120

# Revised: grandma voice in three beats — she found the internet,
# it agrees with her, and soup for the neighbours is already made.
LINE = (
    "Love, I found the internet. It says you're too thin. "
    "Sunday, bring Tupperware — soup's made for the neighbours too."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(line):
    """Guard the gate: one line, at most 120 characters."""
    if "\n" in line or not line.strip() or line != line.strip():
        raise ValueError("entry must be one clean non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main():
    check(LINE)
    path = output_path()
    # Byte-exact UTF-8 with one trailing newline, every run.
    # Only our file is chmodded 0644; /output itself never is.
    payload = (check(LINE) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
