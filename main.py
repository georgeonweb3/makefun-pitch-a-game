import os

ENTRY_TEXT = "JANUARY: Pick one family photo to burn each night for heat — wedding, baby, dog; survive 31 nights, then fail to name your mother's face."


def main() -> None:
    text = ENTRY_TEXT

    # Gate self-check: 1-140 characters and not only whitespace.
    if not (1 <= len(text) <= 140) or not text.strip():
        raise ValueError(
            f"Entry text failed gate check: length={len(text)}, "
            "must be 1-140 characters and not only whitespace."
        )

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read-back verification: confirm what landed on disk matches exactly.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        read_back = f.read()
    assert read_back == text, "Read-back verification failed: file content does not match entry text."

    print(f"Wrote entry.txt ({len(text)} characters) to {output_path}")


if __name__ == "__main__":
    main()
