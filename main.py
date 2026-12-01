"""Write the deterministic program/v1 entry using only the standard library."""

from pathlib import Path


# Keep the entry within the 1-200 character gate.
ENTRY = "fix(prod): restore production after Monday morning's cleanup job deleted everyone who took the weekend off."


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


def main():
    write_entry(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
