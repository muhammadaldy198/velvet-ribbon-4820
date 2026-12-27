"""Write the fridge complaint line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "You froze her engagement ring in my ice tray at 7:40 p.m., she "
    "drank it in lemonade, and you proposed to the plumber at "
    "midnight. Best man."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
