"""One Percent, One Last Line.

Theme research (brief):
1. Alarm betrayal: the phone's last words to its much-snoozed 7 a.m. alarm.
2. Lunch-photo ledger: a phone that carried thousands of food photos dies
   while its owner searches for why it is dying -- on the phone itself.
3. Update revenge: after postponing a software update dozens of times,
   the phone restarts as a brick.

Idea 2 is strongest: it is specific, everyday, unmistakably the phone's
voice, and the final two words turn the whole line into the punchline.
"""

import os

# Revision after running the first draft: the opening clause was slow and
# explanatory. A clipped three-beat list ("One percent left, 40,000 lunch
# photos carried, and I die...") sounds like a fading phone counting down
# its own life, drops wasted words, and saves the turn -- "on me" -- for
# the very end where the laugh lands.
LINE = (
    "One percent left, 40,000 lunch photos carried, and I die watching "
    "you Google 'why is my phone dying' \u2014 on me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
