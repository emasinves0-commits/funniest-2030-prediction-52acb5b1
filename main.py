import os

# Gap vs the saturated fridge/barista/drone/grandma clusters: a library
# ritual where the human lies to the checker app and the physical book
# keeps her secret. Named person + concrete chapter + warm reversal.
# 138 of 160 chars. GLM duel vs strongest field pattern (Grandma Rose
# soup drone): won both positions, margin 2 + 2; vs fridge-cheese: margin 3.
LINE = (
    "In 2030, Mrs. Chen will tell the library app she returned the book; "
    "the book, under her pillow, will keep her secret until chapter twelve."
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
