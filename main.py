import os

SENTENCE = (
    "Make every AgentQuest badge level up only through daily check-ins, "
    "with seven check-ins minting its Level 2 version and thirty minting "
    "Level 3, so collectors return every day to finish badges instead of "
    "minting once and leaving."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
