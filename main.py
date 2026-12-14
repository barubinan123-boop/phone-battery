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


def validate(entry: str) -> None:
    """Enforce the bounty limits before anything is written."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(entry)}"
        )
    word_count = len(entry.split())
    if word_count > 25:
        raise ValueError(
            f"entry must be at most 25 words, got {word_count}"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
