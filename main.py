"""Write the deterministic program/v1 entry using only the standard library."""

from pathlib import Path


ENTRY = "fix(prod): restore production after Monday morning's cleanup job deleted everyone who took the weekend off."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
