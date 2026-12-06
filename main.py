import os

LINE = (
    "For 11 years I clicked to WARM through your diets, dates, and "
    "3 a.m. congee. I kept you fed. You lost my measuring cup in 2019."
)


def main():
    # Gate guard: the entry must be a single line of 1-140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
