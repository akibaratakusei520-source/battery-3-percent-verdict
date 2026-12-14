import os

# A battery at 3%, delivering its final verdict in under 25 words.
LINE = (
    "3% left: you ignored 47 chargers, filmed a sunset in 4K, "
    "and now want directions home. Bold life choices."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
