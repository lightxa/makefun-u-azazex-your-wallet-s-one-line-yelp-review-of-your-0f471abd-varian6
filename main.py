"""A tired wallet leaves its owner a one-line Yelp review."""

from pathlib import Path

LINE = (
    "★★☆☆☆ Permanent resident: one lucky quarter, here since March. "
    "Rent bounced twice, gift card holds $0.37, yet every payday he "
    "whispers, 'Are we rich yet?' Sir, I am the savings."
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} chars, limit is 199")
    line.encode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(line, encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
