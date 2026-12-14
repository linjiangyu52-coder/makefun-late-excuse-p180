"""Write the one-line excuse for being late to /output/entry.txt.

The gate accepts 1-140 characters of UTF-8 text, so the line is checked
before it is written.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I caught the right bus going the wrong way, "
    "waved at my stop as we passed, and rode my mistake to the terminus."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
