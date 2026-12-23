"""Phone at 1%: The Funniest Excuse.

CHOSEN LINE (v7r, 97 chars): the dying phone itself, first person, confessing
why it died at 1% battery. Judged against the house brief:
  1. on-subject: a phone's excuse for dying at 1% ("At 1% I had a choice");
  2. fresh and surprising: the phone admits it SPENT its last percent on
     doomscrolling instead of saving it for the alarm, then turns the blame
     back on the owner ("so did you") -- a double turn, not a stock pun;
  3. machine voice: a device bargaining with its last percent of charge,
     talking about "your alarm" and "one more minute of doomscrolling" the
     way a desperate phone would;
  4. tight: one line, every word pulls weight, the punch ("So did you.") is
     the last three words, landing after the full confession, with a beat
     ("I chose wrong.") before it.

REVISED (v7r): "and honestly, so did you" was padding -- the confession already
sets up the turn, so the filler phrase diluted the sting. It was cut and the
clause split with a full stop: "I chose wrong. So did you." The beat after
"wrong" lets the last three words land as a standalone accusation, and the
line tightens 111 -> 97 chars with nothing lost. The punch is now the very
end, unbuffered.

DRAFTS (7 versions written and compared in-session against the judge brief:
voice, specificity, comic timing, freshness):
  v1 (103): "I held on through 47 notifications, two alarms and one breakup
      text, then died at 1% out of pure spite."
      Concrete list and a good late punch ("out of pure spite"), but the
      list is generic -- any phone could say it -- and "spite" explains the
      death without a surprise turn.
  v2 (133): "Your charger is three feet away and I still chose to die here,
      because after eleven years of service I have earned one dramatic exit."
      Good setup (charger three feet away) but the punch ("one dramatic
      exit") is a soft shrug, and the line spends most of its length
      getting there.
  v3 (101): "I saved 1% for your alarm, then spent it on one last
      notification from your ex. Priorities, honestly."
      Dry and specific (the ex's notification), but "notification from your
      ex" is a familiar joke, and "Priorities, honestly" is a tag, not a
      turn.
  v4 (109): "I didn't die, I retired at 1% - after 312 charges, 40,000
      scrolls and one very long group chat about nothing."
      Fresh framing ("retired at 1%") but the joke lands mid-line in the
      list, and the ending ("about nothing") trails off instead of
      punching.
  v5 (99): "Tell the charger I loved it. Tell the flashlight it was never
      turned off. Tell your photos I tried."
      Sweet farewell in three beats, but it is a goodbye, not an excuse for
      dying -- weak on the brief's first criterion -- and the last beat is
      sentimental rather than funny.
  v6 (105): "I gave you 1% and you spent it opening the camera. I hope the
      selfie was worth it, because I am gone now."
      Relatable (camera at 1%) and a decent sting ("I hope the selfie was
      worth it"), but the ending explains itself ("because I am gone now")
      instead of landing a surprise.
  v7 (111): "At 1% I had a choice: your alarm, or one more minute of
      doomscrolling. I chose wrong, and honestly, so did you."
      The phone confesses it chose the scroll over the alarm, then the last
      three words flip the blame onto the owner -- the joke has two turns
      in one line, and the punch is the very end. Revised to v7r below:
      "and honestly" was padding, so it was cut and the clause split with
      a full stop, tightening the sting.
  v7r (97): "At 1% I had a choice: your alarm, or one more minute of
      doomscrolling. I chose wrong. So did you."
      CHOSEN (final). Same double turn as v7, but the beat after "wrong"
      lets "So did you." land as a standalone accusation -- tighter, and
      the punch is the very end, unbuffered.
"""

import argparse
import os
import sys
import tempfile

LINE = "At 1% I had a choice: your alarm, or one more minute of doomscrolling. I chose wrong. So did you."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 140:
        problems.append("length %d is outside 1-140 characters" % len(line))
    if not any(tok in line for tok in (" I ", "I'm", "my ", " me")):
        problems.append("line must be in the phone's own voice (needs first person)")
    if "1%" not in line:
        problems.append("line must be about dying at 1% battery")
    if not any(tok in line.lower() for tok in ("alarm", "doomscrolling", "charger", "battery", "charge")):
        problems.append("line must name a concrete low-battery detail")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the phone's one-line excuse to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
