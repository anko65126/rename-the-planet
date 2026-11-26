"""Entry program for 'Rename the Planet'.

The whole entry is one line, under 200 characters: a funny new name
for Neptune, with the why in the same breath — the fastest winds in
the solar system, doing everyone's hair whether they asked or not.
"""

import sys
from pathlib import Path

LINE = "Neptune renamed 'Hairdryer' \u2014 its 2,100 km/h winds dry your hair, your laundry and your whole personality in a single gust."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, "line exceeds the 200 character limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
