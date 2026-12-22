"""Write the one-line pajama excuse entry."""

import os

ENTRY = (
    "These aren't pajamas, they're the flannel two-piece my 7-year-old "
    "niece Sari made me wear after promoting me to CEO of the Couch, "
    "salary paid in instant noodles."
)


def main() -> None:
    # Gate check: exactly one line of 1-200 characters.
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError(f"entry must be one line of 1-200 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Fix the mode even if the file already existed with a stricter one.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
