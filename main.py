import os

LINE = (
    "I saw you wave and panicked: the last wave I stopped for was a man "
    "hailing a taxi, and I still think about him at red lights."
)


def main():
    assert 105 <= len(LINE.encode("utf-8")) <= 175
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
