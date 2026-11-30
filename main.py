import os

ROAST = "My AI assistant apologized for the error, then repeated it with greater confidence."


def validate_roast(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("Roast line must not be empty or whitespace-only.")
    if "\n" in line or "\r" in line:
        raise ValueError("Roast line must be a single line without newline characters.")
    if not (1 <= len(line) <= 160):
        raise ValueError(
            f"Roast line length ({len(line)}) must be between 1 and 160 characters."
        )


def main() -> None:
    validate_roast(ROAST)

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ROAST)

    print(f"Wrote {len(ROAST)} characters to {output_path}")


if __name__ == "__main__":
    main()
