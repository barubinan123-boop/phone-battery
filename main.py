"""Phone battery at 3%: one deadpan verdict, written to /output/entry.txt.

Candidates drafted for this entry (one scene, one emotion, one twist,
one precise number each); the two weakest were discarded:
  - alarms snoozed six times (cliche, flat twist)
  - recipe screenshots (stock complaint, not a scene from today)
The winner keeps the battery as witness to one specific habit and
lands its twist on the final word.
"""

import os

ENTRY = (
    "I'm at 3% because you watched a stranger "
    "pressure-wash his driveway for 38 minutes. Again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
