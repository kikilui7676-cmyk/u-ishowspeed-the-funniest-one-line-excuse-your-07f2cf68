import os

ENTRY = "I didn't vanish — the wind flipped me inside-out in front of your coworkers last Tuesday, and I will not be doing an encore.\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
