import os

LINE = "Screenshot saved, court adjourned — whoever types next is arguing with the evidence."


def main():
    assert 1 <= len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
