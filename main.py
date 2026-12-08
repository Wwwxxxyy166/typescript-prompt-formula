"""Entry for the "One-Shot TypeScript Prompt Formula" bounty on make.fun.

The program outputs one approved line to /output/entry.txt.
"""

from pathlib import Path

LINE = "Type + intent + constraints + one example = a TypeScript prompt that compiles on the first try."

# make.fun one-liners always write to this fixed location, so the
# output directory is created here instead of being configurable.
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Exactly the line, and nothing after it — no trailing newline.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
