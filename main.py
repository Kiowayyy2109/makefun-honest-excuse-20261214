"""Write the one-line honest-excuse entry to /output/entry.txt.

Candidates weighed against the judge's brief (funny first, then honest,
then a recognisable working week; slightly too honest to be safe, never
a complaint, and charming enough to actually get someone off the hook):
  - renamed it final_v2_REAL on Monday, brain took that as sworn proof
  - finished it in my head on Monday, typing felt like doing it twice
  - easy 90% done Monday, last 10% walked past like a sleeping dog
  - kept open in a tab all week as a sign of respect, not real work
  - waited for a clear two-hour block, used it to recover from waiting
  - protected the boss from every draft, including the finished one
  - beautiful spreadsheet Tuesday, admired Wednesday, no numbers Thursday
  - top of the to-do list all week, mistook seeing it for progress
  - every "just two minutes" paid out of this deadline (complaint risk)
  - opened it every morning, nodded at it like a colleague in the
    hallway, counted that as keeping it moving; it was just very well
    greeted -- chosen: one spoken confession, a recognisable week of
    ritual file-opening, and a punchline a boss can laugh at.
"""

import os

LINE = (
    "I opened it every morning this week, nodded at it like a colleague "
    "in the hallway, and counted that as keeping it moving. It wasn't "
    "moving \u2014 it was just very well greeted."
)


# Gate guard: one line, UTF-8 text of 1-280 characters, not only space.
assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
