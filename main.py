import os
from pathlib import Path

LINE = "I die at every finale because you buried me behind the TV next to a fish tank and still call me weak."


def validate_line(line: str) -> str:
    """Return the confession only if it is exactly one non-empty line."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or len(line.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    return line


def main() -> None:
    line = validate_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
