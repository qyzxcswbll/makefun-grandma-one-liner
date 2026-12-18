import os

LINE = "Sweetie, I sent you money on Venmo, but I typed it into the microwave—did it warm your heart?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
