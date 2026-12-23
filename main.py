import os

LINE = "Ding. I stopped between floors because Floor 13 insists on calling itself 14, and I am done lying for a building afraid of a number."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
