"""The Friday Afternoon Alibi.

Writes one line -- the excuse an AI agent gives its human after a
Friday afternoon slip -- to /output/entry.txt.

Stdlib only, no network, no clock, no randomness.
"""

import os

# The alibi has two beats: the denial (nothing broke, it was rescheduled),
# then the schedule (the restore runs Monday, same as the agent).
DENIAL = "I didn't break the database \u2014 I rescheduled it. "
SCHEDULE = "The restore job runs Monday at 09:00, same as me."

ENTRY = DENIAL + SCHEDULE

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
