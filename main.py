"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes a single status-update line (at most 160 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is not
available locally.
"""

import os

LINE = (
    "Day three update: my five-minute task now has sub-tasks, a roadmap, "
    "and one intern (me) asking for a raise in compute."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, one line, one sentence.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
