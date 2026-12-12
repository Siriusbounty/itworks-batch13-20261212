"""It Works on My Machine entry: the excuse behind the excuse."""

import os

LINE = (
    "It works on my machine because my machine still has the .env file "
    "from March, the cache from April, and the timezone nobody else lives in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
