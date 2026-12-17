# HR has been notified; HR is also a cat and fully understands.
from pathlib import Path

ENTRY_TEXT = "Dear humans, I resign as chief lap-warmer effective immediately, as the new puppy has taken my sunbeam, my box, and frankly my last nerve."


def emit_entry() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
