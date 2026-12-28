"""Monday Ate My Alarm: one funny excuse line for a ruined Monday.

The joke keeps the proven setup: a 6:30 alarm with an insulting label
gets up, makes coffee, and answers the boss's call more politely than
its owner ever could. The final polish sharpens only the ending. In
round 1 the alarm simply "now has my job"; in round 2 an extra clause
about a denied day off was bolted on after the punchline and the
score fell, because the joke no longer landed in one breath.

So the final line adds no new clause at all. It swaps the ending for
a personal demotion: the alarm was promoted over its owner. The last
word is "me", which makes the humiliation land on the speaker, and
the whole excuse still reads in a single breath at 126 characters,
inside the competition's 160-character limit.

Output contract: write exactly one UTF-8 line to entry.txt inside
$MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is
unset, which is where the grader looks for the entry.
"""

import os
from pathlib import Path

# The final excuse line: 126 characters, one line, no trailing spaces.
# The setup is unchanged from the proven round 1 version; only the
# last five words carry the sharper demotion punch.
LINE = (
    "My 6:30 alarm, labeled 'GET UP, COWARD,' got up, made coffee, "
    "and answered my boss's call so politely it was promoted over me."
)

# The gate accepts 1 to 160 characters of UTF-8 text, so the program
# checks its own line before writing rather than trusting the count.
MAX_CHARACTERS = 160


def output_path() -> Path:
    """Return the path of entry.txt for this run.

    The grader sets MAKEFUN_OUTPUT_DIR; local runs without it fall
    back to /output, the location named in the competition rules.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def check_line(line: str) -> None:
    """Fail loudly if the line ever breaks the entry rules.

    A valid entry is a single non-empty line of at most 160
    characters. Checking here means a careless future edit cannot
    silently produce an entry the gate would reject.
    """
    if not line.strip():
        raise ValueError("the excuse line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(line)} characters, over the "
            f"{MAX_CHARACTERS}-character limit"
        )


def main() -> None:
    """Write the excuse line to entry.txt, creating folders as needed."""
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
