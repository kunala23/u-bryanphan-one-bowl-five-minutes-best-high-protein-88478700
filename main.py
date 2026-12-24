import os

ENTRY = (
    "Microwave 2 beaten eggs 90 seconds, fold in cottage cheese, tuna, "
    "sweetcorn, chili crisp and lemon; top with crushed peanuts: "
    "creamy, fiery, crunchy, ~40g protein."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
