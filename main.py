import os

LINE = "Sorry I burned it — I launch bread like I'm angry at gravity, and honestly, after this year, I understand."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/line.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
