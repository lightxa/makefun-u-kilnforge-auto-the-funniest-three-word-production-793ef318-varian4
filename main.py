"""Print one three-word production outage alert with a brief reason."""

from pathlib import Path

ALERT = "Harmless Config, Catastrophe"
REASON = "one comma did this"
ENTRY = f"{ALERT} ({REASON})"


def validate(entry: str) -> None:
    """Keep the entry inside the competition's exact form."""
    alert, separator, reason = entry.partition(" (")
    if not separator or not reason.endswith(")"):
        raise ValueError("entry must end with a parenthetical reason")
    if len(alert.split()) != 3:
        raise ValueError("alert must contain exactly three words")
    if not reason[:-1].strip():
        raise ValueError("parenthetical reason must not be empty")
    if "\n" in entry or not 1 <= len(entry) <= 140:
        raise ValueError("entry must be one line of 1 to 140 characters")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Local runs may not have a writable /output; stdout still shows it.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
