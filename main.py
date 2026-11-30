import os

LINE = "Don't kick me when I'm unbalanced. I have one wet towel and a dream, and both are stuck in the same corner of the drum."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
