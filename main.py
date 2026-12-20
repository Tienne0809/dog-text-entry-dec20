#!/usr/bin/env python3
"""Write the funniest text a dog would send, as one line."""

from pathlib import Path

LINE = (
    "update: barked at my own fart, scared myself, then bravely "
    "protected you from me. you're welcome. chicken tax is now due."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    try:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
