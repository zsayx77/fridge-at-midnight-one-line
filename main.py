"""One Line: The Fridge at Midnight - writes the entry line to /output/entry.txt."""
from pathlib import Path

LINE = (
    "At midnight I open the fridge and eat a slice of cheese straight "
    "from the packet, standing up like a raccoon with a surprisingly "
    "good credit score."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
