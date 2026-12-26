"""Write the alarm-clock bargaining line to /output/entry.txt."""

from pathlib import Path

LINE = "Take Saturday. Take Sunday too. Just leave me this one minute under the blanket."
OUTPUT = Path("/output/entry.txt")


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
