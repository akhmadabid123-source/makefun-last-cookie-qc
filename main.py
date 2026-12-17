"""Quality Control Ate It — one-line cookie excuse entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 120
TEXT = (
    "I ate it for Santa: quality control found one cookie, zero witnesses, "
    "and crumbs that spelled delicious in evidence."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
