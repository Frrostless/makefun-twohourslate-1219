"""Two-hours-late excuse entry, final set v4: elevator politeness trap."""

import os

ENTRY = "Sorry I'm late — I held the elevator for a woman moving 14 boxes; at box nine she promoted me to 'the strong one.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
