"""One-line prediction for everyday life in 2030 (104/180 chars), written to /output/entry.txt."""

import os

LINE = 'By 2030, your landlord will be an app that raises your rent when it hears you laughing through the wall.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "wb") as fh:
            fh.write(LINE.encode("utf-8"))
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "wb") as fh:
            fh.write(LINE.encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
