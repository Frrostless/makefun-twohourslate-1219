"""Two-hours-late excuse entry, final set v2: rest-my-eyes sabotage."""

import os

ENTRY = "I was ready at 7, then sat down to 'rest my eyes' in my work clothes like a man defusing himself."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
