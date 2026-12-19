"""Two-hours-late excuse entry, final set v5 champion: wrong Dan thumbs-up."""

import os

ENTRY = "Sorry I'm late — I texted 'omw' to the wrong Dan, got a thumbs-up, and took it as legally binding permission."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
