"""Write the one-line fridge-at-midnight entry to the output file."""

import os

LINE = (
    "I don't open the fridge at midnight because I'm hungry — I open it "
    "to check whether anything in my life has improved since dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
