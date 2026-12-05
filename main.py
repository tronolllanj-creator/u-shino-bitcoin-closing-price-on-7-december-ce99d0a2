"""Write a validated financial market summary to a designated output file.
Ensures the output directory exists and validates content constraints."""

import os
from pathlib import Path


def main() -> None:
    text = "Bitcoin closes at $47,518 as buyers reclaim Friday's breakdown level, where the $4.34 billion liquidation cascade began, with the flushed leverage clearing the way for a relief bounce.\n"

    # Validation
    content_to_check = text.rstrip("\n")
    char_count = len(content_to_check)

    if not (1 <= char_count <= 240):
        raise ValueError(f"Character count {char_count} out of range (1-240).")

    if not content_to_check.strip():
        raise ValueError("Content cannot be only whitespace.")

    import re

    prices = re.findall(r"\$[0-9]{2},[0-9]{3}", content_to_check)
    if len(prices) != 1:
        raise ValueError(f"Expected exactly one price matching $NN,NNN, found {len(prices)}.")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_env)
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")

    print(entry_path)
    print(char_count)


if __name__ == "__main__":
    main()
