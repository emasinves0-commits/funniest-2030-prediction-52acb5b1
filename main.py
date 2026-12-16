import os

# Checkpoint seed: specific number + warm reversal; final line after funnel/duel.
LINE = (
    "In 2030, my phone will sort 40,000 photos by smile; the one we frame "
    "will still be blurry, mid-laugh, with someone's thumb in it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
