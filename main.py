import os

LINE = "3% left. You ignored me at 20%, filmed your lunch at 9%, and now need directions. I'm not dying — I'm leaving."


def main() -> None:
    assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
