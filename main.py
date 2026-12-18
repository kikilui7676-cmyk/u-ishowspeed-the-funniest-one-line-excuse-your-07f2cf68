import os
from pathlib import Path


ENTRY = "Your ex got custody of me in the breakup — my visitation is every other rainy weekend, and today wasn't my weekend."


def resolve_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path.cwd()


def write_entry(output_dir):
    if "\n" in ENTRY or len(ENTRY) > 280:
        raise ValueError("entry must be a single line of at most 280 characters")
    target = output_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    return target


def main():
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    write_entry(output_dir)


if __name__ == "__main__":
    main()
