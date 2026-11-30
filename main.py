import os

ROAST = "My AI assistant apologized for the error, then repeated it with greater confidence."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ROAST)

    print(f"Wrote {len(ROAST)} characters to {output_path}")


if __name__ == "__main__":
    main()
