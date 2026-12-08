import os

SENTENCE = (
    "Make every AgentQuest badge level up only through daily check-ins, "
    "with seven check-ins minting its Level 2 version and thirty minting "
    "Level 3, so collectors return every day to finish badges instead of "
    "minting once and leaving."
)

# Tying each upgrade to repeated daily visits turns a one-off mint into a habit loop, so unfinished badges keep pulling holders back and the active base compounds instead of churning after day one.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
