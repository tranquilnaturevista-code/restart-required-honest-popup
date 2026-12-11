"""Restart Required to Update: The Honest One-Line Popup entry.

Writes one single-line, brutally honest update popup to
/output/entry.txt, as required by the make.fun bounty. The output is
fixed and deterministic. The joke stacks the popup's confessions in
order of escalating dishonesty: it admits it was ready since Tuesday,
that it deliberately waited for the worst possible moment ("share
your screen," an unsaved deck, and 40 tabs), and that the whole
sacrifice buys an update that merely moves Settings two pixels
left. The fake choice at the end -- [Now] [Also now] -- is the
second punchline: the snooze button was never real.
"""

from pathlib import Path

ENTRY = (
    "Restart required: I've been ready since Tuesday, but I waited "
    "for \"share your screen,\" your unsaved deck, and 40 tabs "
    "— all to move Settings two pixels left. [Now] [Also now]"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
