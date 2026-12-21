import os

# Revised: under 200 characters, signed the way grandpas sign texts.

LINE = ("Your grandma says I need a hobby, so I bought a metal detector. "
        "Found three coins, a spoon, and the neighbour's respect. "
        "Dinner Sunday, don't be late. - Grandpa")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
