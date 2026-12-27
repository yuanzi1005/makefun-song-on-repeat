"""The song that never left the headphones, in one line.

The angle is a headphone-only arrangement detail instead of a
quoted chorus: in "Fade Into You" the slide guitar sighs just
before the first vocal, and that small exhale is the moment
that kept getting rewound for three winters. Naming the second
and the season makes the loop feel lived-in rather than
reported, and the closing image — the song exhaling before it
trusts the listener — explains why replay never wore it out.
That avoids the crowded famous-title-plus-sad-lyric entries.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "'Fade Into You' by Mazzy Star — three winters of rewinding "
    "the 0:09 slide-guitar sigh before the first vocal, like "
    "the song exhales before it decides to trust me."
)


def main() -> None:
    # One line, 1 to 200 characters, per the bounty gate.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # stdout mirrors entry.txt exactly, one line only.
    # Song title first, then the second that owns the loop.
    print(ENTRY)


if __name__ == "__main__":
    main()
