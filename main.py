from pathlib import Path

LINE = "Error 410: Gone — the leftovers you were saving have been eaten by a previous version of yourself, and there is no undo."

OUTPUT = Path("/output/entry.txt")

def validate(line: str) -> None:
    """Enforce the bounty contract: exactly one sentence, at most 25 words,
    1-180 UTF-8 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line.encode("utf-8")) <= 180:
        raise ValueError("entry must be 1-180 UTF-8 characters")
    if len(line.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("entry must be exactly one sentence")

def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
