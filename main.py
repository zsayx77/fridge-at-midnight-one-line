"""One Line: The Fridge at Midnight - writes the entry line to /output/entry.txt."""
from pathlib import Path

LINE = (
    "At midnight I open the fridge and eat a cold slice of cheese "
    "standing up, like a raccoon who somehow got approved for a mortgage."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
