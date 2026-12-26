"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Angles drafted:
1. You opened me inside-out into a headwind and called it shelter; I simply filed my resignation in the puddle.
2. A hundred drizzles I endured, but you sprinted for the bus holding me like a flag, and flags are not load-bearing.
3. I survived a hundred drizzles for you, but that gust outside the station had a personal grudge and, frankly, better timing than your meeting.

Winner: Angle 3. The hundred-drizzle loyalty record earns sympathy, then the gust with a personal grudge and better timing than your meeting lands the excuse.
"""

import os
from pathlib import Path

# Final line; the gust's personal grudge turns breakage into betrayal by weather.
ENTRY = 'I survived a hundred drizzles for you, but that gust outside the station had a personal grudge and, frankly, better timing than your meeting.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
