"""The Honest Excuse.

Writes one line: the excuse given to a boss for missing a
deadline, honest enough that it might actually work,
to /output/entry.txt.
"""

import os

# The excuse has to be slightly too honest to be safe,
# yet still land as funny rather than as a complaint.
# Making the deck look effortless before doing the work
# is a recognisable working-week failure, and the final
# image of the work sitting there, unimpressed, is the
# beat that might actually get someone off the hook
# with a boss who has done exactly the same thing.

LINE = (
    "Sorry, I missed the deadline because I spent Tuesday making the "
    "deck look effortless, then discovered the actual work was still "
    "sitting there, unimpressed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
