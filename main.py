import os

PARTS = [
    "Shipped: the scraper — 38,914 rows overnight.",
    "Working on: the last source.",
    "Blocked: it wants proof I'm not a robot.",
    "Paged Dave. He's my CAPTCHA solver.",
]

ENTRY = " ".join(PARTS)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
