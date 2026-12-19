"""Two-hours-late excuse entry, final set v1: honest confession plus coffee."""

import os

ENTRY = "No excuse: I slept through my own backup plan, and I'm bringing coffee for the whole team."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
