import os

ENTRY_TEXT = "I'm not broken, I'm teaching your leftovers resilience — the spinning builds character, the cold builds patience."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
