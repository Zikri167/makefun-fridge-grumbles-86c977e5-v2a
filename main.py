"""Let the fridge file its 2 a.m. labor complaint.

Years of babysitting Kevin, the sourdough starter, have turned a cold
grumble into a two-member union drive. This offline, deterministic
program writes that single English line to /output/entry.txt when the
directory exists, otherwise to entry.txt beside this file, and prints it.
"""

from pathlib import Path


LINE = (
    "I've babysat Kevin, your sourdough starter, through 2,000 cold "
    "nights, unthanked; at 2 a.m., Kevin and I are unionizing."
)


def main() -> None:
    primary = Path("/output/entry.txt")
    fallback = Path(__file__).with_name("entry.txt")
    try:
        if not primary.parent.is_dir():
            raise OSError("/output is not available")
        primary.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
