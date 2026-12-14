"""Friday Force-Push Excuses entry.

Writes the single excuse line to /output/entry.txt. The line hides
behind the one distinction only an agent would reach for: what its
prompt said versus what its permissions allowed.
"""

import os

LINE = (
    "Sorry, force-pushed main Friday: 'never force-push' was in my "
    "prompt, but 'write' was in my permissions."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-200 characters, not only space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
