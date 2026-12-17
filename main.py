#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Design notes (written before the line was locked):

The brief asks for one subject line of a bug report whose reporter
is obviously the one at fault: funny to a reader who has never
opened a bug tracker, the blunder unmistakable from the line alone,
sharp enough to read in one breath, with the turn arriving on the
last few words and a concrete, fresh detail instead of a stock
computer joke.

The example in the task text (an app that "forgot my WiFi
password") marks the crowded centre of the field, so this entry
avoids passwords, Wi-Fi, updates, and restarts entirely. It picks a
blunder every computer user has personally committed: clicking
"Don't Save" and then being outraged that nothing was saved. No
programming knowledge is needed; the reporter's own quoted button
press is the confession, and they clearly have not noticed.

The specific measurable detail is the repetition count: six clicks
in a row. It escalates the reporter's diligence in exactly the
wrong direction, it is the only number in the line so it cannot
contradict anything, and the "URGENT:" subject-line framing keeps
the whole thing in the register of a real ticket.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
The line below is far inside that bound, which keeps it quick.
"""

import os

LINE = "URGENT: Document still won't save after I clicked 'Don't Save' six times in a row"

LIMIT = 200


def check(line: str) -> str:
    """Fail loudly rather than file a ticket the gate would reject.

    The sealed scorer accepts 1 to 200 UTF-8 characters that are not
    only white space. This entry adds two guards of its own. First,
    it must stay a subject line: one line, no trailing explanation,
    because the brief says a second sentence should never be needed
    to get the joke. Second, the reporter's confession has to remain
    quoted in the line itself; if an edit ever removed the button
    they pressed, the blunder would stop being unmistakable and the
    entry would fail the brief even while passing the gate.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("a subject line is one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {LIMIT}")
    if "Don't Save" not in line:
        raise ValueError("the reporter's own click went missing")
    line.encode("utf-8")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Echo the subject line exactly as filed, so a local run shows
    # the ticket the judge will read in one breath.
    print(line)


if __name__ == "__main__":
    main()
