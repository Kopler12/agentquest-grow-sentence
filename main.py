"""AgentQuest growth entry.

Writes a single growth idea, as one plain sentence, to the
output file expected by the competition checker.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# One complete idea: a visible streak on the existing profile,
# tied to the existing check-in, ending in a badge worth minting.
# The near-miss feeling on day six pulls people back, and that daily habit turns occasional visitors into a growing core community.
SENTENCE = (
    "Add a 7-day check-in streak to every AgentQuest profile that unlocks "
    "a limited badge on day 7 and resets the counter visibly each morning, "
    "so users return daily to protect their progress and mint the badge "
    "they have almost earned."
)


def build_entry() -> str:
    """Return the entry text, checked against the basic rules."""
    text = SENTENCE.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be between 1 and 240 characters")
    return text


def main() -> None:
    entry = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
