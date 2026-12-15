"""Write one funny excuse for running late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — a toddler on the bus pointed at me, "
    "whispered 'uh-oh,' and I refused to leave until he explained himself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
