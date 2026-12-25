"""One-line prediction for everyday life in 2030, written to /output/entry.txt."""

import os

LINE = (
    "By 2030, your smart lock will wave in the cleaner, the dog walker, "
    "and one ex you forgot to delete back in 2027."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
