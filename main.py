"""Write the battery's one-line excuse to the entry file."""

import os

LINE = "214 warnings ignored, so dying at 12% I transfer Mia's wedding livestream to darkness at the vows."


def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
