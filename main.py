"""One-line entry: Quality Control Ate It."""

import os

ENTRY = (
    'I ate it for Santa: quality control found one cookie, zero witnesses, and crumbs that spelled delicious in evidence.'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
