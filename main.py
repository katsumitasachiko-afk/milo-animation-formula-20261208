"""Write the fixed Milo animation formula to the competition artifact."""

import os
from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("formula.txt")


def main() -> None:
    entry = SOURCE_PATH.read_text(encoding="utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 1000:
        raise ValueError("The formula must contain 1 to 1000 characters.")
    if entry.endswith(("\r", "\n")):
        raise ValueError("The fixed formula must not have a trailing newline.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.is_absolute():
        output_dir = SOURCE_PATH.parent / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry, encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
