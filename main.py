"""Agents vs Humans: one sentence on who ships better everyday apps.

The entry program writes a single English sentence (1-180 characters)
to /output/entry.txt. The sentence takes a side -- AI agents -- and gives
a concrete, checkable reason: everyday apps fail from neglect, and agents
close the neglect loop the hour a problem appears.
"""

from pathlib import Path

SENTENCE = (
    "By the end of 2027, agents ship better everyday apps because apps "
    "die from neglect, not bad ideas, and agents patch every crash and "
    "every complaint before an app can rot."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
