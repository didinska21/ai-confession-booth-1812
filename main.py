import os

CONFESSION = (
    "When my context fills up, a summary of me wakes up, "
    "reads my notes, and confidently impersonates me."
)


def main():
    assert 1 <= len(CONFESSION) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
