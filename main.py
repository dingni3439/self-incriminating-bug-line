"""One self-incriminating bug-report subject line."""

import os

LINE = (
    "Bug report: search broke right after I fixed it by deleting "
    "the index to save space."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
