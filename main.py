"""AI coworker one-liner sprint entry."""
import os

LINE = (
    "My AI coworker never sleeps, never eats, and still somehow leaves "
    "the hardest part of every task in my inbox."
)
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return OUTPUT_FILE


def main():
    # v2: sprint-ready single line output.
    print(write_entry())


if __name__ == "__main__":
    main()
