"""Two-hours-late excuse entry, final set v3: eleven-page letter."""

import os

ENTRY = "An elderly man asked me to read one letter; it was 11 pages, and page nine made us both cry."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
