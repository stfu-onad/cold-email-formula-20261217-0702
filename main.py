import os

TEXT = "Formula: [Name], saw [specific trigger] — [result] without [pain]? Example: Maya, saw Acme hiring 12 reps — pipeline without another dashboard?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
